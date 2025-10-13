# src/core/analisador_projeto.py

from pathlib import Path
import json
from typing import Dict, Set, List

# Importa o SemanticSearchEngine no topo do módulo
from src.search.semantic_engine import SemanticSearchEngine

# Mapeamentos para detecção
EXTENSOES_LINGUAGENS = {
    ".py": "Python", ".js": "JavaScript", ".ts": "TypeScript", ".java": "Java",
    ".go": "Go", ".rs": "Rust", ".sh": "Shell", ".html": "HTML", ".css": "CSS"
}

FRAMEWORK_KEYWORDS = {
    "fastapi": "FastAPI", "django": "Django", "flask": "Flask", "streamlit": "Streamlit",
    "pandas": "Pandas", "langchain": "LangChain", "react": "React", "express": "Express.js",
    "next": "Next.js", "vue": "Vue.js", "angular": "Angular"
}

DATABASE_KEYWORDS = {
    "psycopg2": "PostgreSQL", "postgresql": "PostgreSQL", "mysqlclient": "MySQL", "pymysql": "MySQL",
    "mongodb": "MongoDB", "pymongo": "MongoDB", "redis": "Redis", "chromadb": "ChromaDB",
    "sqlite3": "SQLite", "sqlite": "SQLite"
}

# Diretórios a serem ignorados durante a análise
EXCLUDED_DIRS = {"venv", "node_modules", ".git", "__pycache__", ".pytest_cache", "dist", "build"}

class AnalisadorProjeto:
    """Analisa um projeto para detectar tecnologias, tipo e complexidade."""

    def __init__(self, project_path: str):
        self.path = Path(project_path)
        if not self.path.exists() or not self.path.is_dir():
            raise FileNotFoundError(f"O diretório do projeto não foi encontrado em: {project_path}")
        self.file_contents_cache = {}

        # Inicializa o Semantic Search Engine com fallback
        try:
            self.search_engine = SemanticSearchEngine()
            print("[INFO] SemanticSearchEngine initialized successfully.")
        except Exception as e:
            self.search_engine = None
            print(f"[WARNING] Could not initialize SemanticSearchEngine: {e}")
            print("[INFO] Falling back to keyword-based analysis.")

    def _get_file_content(self, file_path: Path) -> str:
        if file_path in self.file_contents_cache:
            return self.file_contents_cache[file_path]
        try:
            content = file_path.read_text(encoding='utf-8', errors='ignore')
            self.file_contents_cache[file_path] = content
            return content
        except Exception:
            return ""

    def _get_all_relevant_files(self) -> List[Path]:
        """
        Busca recursivamente todos os arquivos dentro do diretório do projeto,
        ignorando os diretórios especificados em EXCLUDED_DIRS.
        Isso otimiza a análise, evitando processar pastas de dependências ou de build.
        """
        all_files = []
        for item in self.path.iterdir():
            if item.name in EXCLUDED_DIRS:
                continue
            if item.is_file():
                all_files.append(item)
            elif item.is_dir():
                all_files.extend(item.rglob("*"))
        # Filtra para garantir que são apenas arquivos
        return [f for f in all_files if f.is_file()]

    def analisar(self) -> Dict:
        """Executa a análise completa do projeto."""
        all_files = self._get_all_relevant_files()
        
        linguagens = set()
        frameworks = set()
        databases = set()

        for file in all_files:
            # 1. Detecção por extensão de arquivo
            if file.suffix in EXTENSOES_LINGUAGENS:
                linguagens.add(EXTENSOES_LINGUAGENS[file.suffix])

            # Detecção específica para arquivos de banco de dados SQLite
            if file.suffix in [".db", ".sqlite", ".sqlite3"]:
                databases.add("SQLite")

            content = self._get_file_content(file).lower()
            if not content:
                continue

            # Análise de arquivos de dependência
            if file.name in ['requirements.txt', 'pyproject.toml', 'package.json']:
                if self.search_engine:
                    # 2.a Detecção Semântica
                    query = f"Identify the software frameworks and databases listed in this dependency file content: {content}"
                    try:
                        search_results = self.search_engine.search(query, top_k=10, min_relevance=0.3)
                        for result in search_results:
                            tool_name = result.get("metadata", {}).get("tool")
                            if tool_name:
                                if tool_name in FRAMEWORK_KEYWORDS: frameworks.add(FRAMEWORK_KEYWORDS[tool_name])
                                if tool_name in DATABASE_KEYWORDS: databases.add(DATABASE_KEYWORDS[tool_name])
                    except Exception as e:
                        print(f"[ERROR] Semantic search failed for {file.name}: {e}")
                        # Fallback para detecção por keyword se a busca semântica falhar
                        if file.name != 'package.json':
                            for keyword, fw in FRAMEWORK_KEYWORDS.items():
                                if keyword in content: frameworks.add(fw)
                            for keyword, db in DATABASE_KEYWORDS.items():
                                if keyword in content: databases.add(db)
                else:
                    # 2.b Fallback para detecção por keyword
                    if file.name != 'package.json':
                        for keyword, fw in FRAMEWORK_KEYWORDS.items():
                            if keyword in content: frameworks.add(fw)
                        for keyword, db in DATABASE_KEYWORDS.items():
                            if keyword in content: databases.add(db)
            
            # 3. Detecção por arquivos de dependência (Node.js: package.json) - Mantido por ser preciso
            if file.name == 'package.json':
                try:
                    pkg_data = json.loads(content)
                    deps = {**pkg_data.get('dependencies', {}), **pkg_data.get('devDependencies', {})}.keys()
                    for dep in deps:
                        # Remove prefixes like @scope/
                        clean_dep = dep.split('/')[-1]
                        if clean_dep in FRAMEWORK_KEYWORDS: frameworks.add(FRAMEWORK_KEYWORDS[clean_dep])
                        if clean_dep in DATABASE_KEYWORDS: databases.add(DATABASE_KEYWORDS[clean_dep])
                except json.JSONDecodeError:
                    pass

            # 4. Detecção por importações em arquivos Python
            if file.suffix == '.py':
                if 'import fastapi' in content: frameworks.add("FastAPI")
                if 'import django' in content: frameworks.add("Django")
                if 'import flask' in content: frameworks.add("Flask")
                if 'import langchain' in content: frameworks.add("LangChain")
                if 'import pandas' in content: frameworks.add("Pandas")
                if 'import sqlite3' in content: databases.add("SQLite")

            # 5. Detecção por palavras-chave em arquivos .env
            if '.env' in file.name:
                if 'postgresql' in content: databases.add("PostgreSQL")

        tipo_projeto = self._classificar_tipo(frameworks, databases)
        complexidade = self._avaliar_complexidade(linguagens, frameworks, databases, tipo_projeto)

        # Buscar best practices usando semantic search (se disponível)
        best_practices = self.get_best_practices(
            frameworks=sorted(list(frameworks)),
            databases=sorted(list(databases)),
            tipo_projeto=tipo_projeto
        )

        return {
            "linguagens": sorted(list(linguagens)),
            "frameworks": sorted(list(frameworks)),
            "databases": sorted(list(databases)),
            "tipo_projeto": tipo_projeto,
            "complexidade": complexidade,
            "best_practices": best_practices
        }

    def _classificar_tipo(self, frameworks: Set[str], databases: Set[str]) -> str:
        """
        Classifica o tipo de projeto com base nos frameworks e bancos de dados detectados.
        Prioriza sistemas RAG, Full-Stack, Data Pipeline e, por fim, Geral.
        """
        if "LangChain" in frameworks or "ChromaDB" in databases:
            return "RAG System"
        py_backend = any(fw in frameworks for fw in ["FastAPI", "Django", "Flask"])
        js_frontend = any(fw in frameworks for fw in ["React", "Vue.js", "Angular"])
        if py_backend and js_frontend:
            return "Full-Stack"
        if "Pandas" in frameworks:
            return "Data Pipeline"
        return "Geral"

    def _avaliar_complexidade(self, linguagens: Set, frameworks: Set, databases: Set, tipo_projeto: str) -> str:
        """
        Avalia a complexidade do projeto com base na quantidade de linguagens,
        frameworks, bancos de dados e o tipo de projeto.
        """
        score = len(linguagens) + len(frameworks) * 2 + len(databases) * 2
        if tipo_projeto == "Full-Stack":
            score += 3
        if score >= 8:
            return "Complexo"
        if score >= 4:
            return "Medio"
        return "Simples"

    def get_best_practices(self, frameworks: List[str], databases: List[str], tipo_projeto: str) -> Dict[str, List[str]]:
        """
        Busca best practices relevantes na DIS usando semantic search.

        Args:
            frameworks: Lista de frameworks detectados
            databases: Lista de databases detectados
            tipo_projeto: Tipo do projeto (RAG System, Full-Stack, etc)

        Returns:
            Dict com best practices por categoria
        """
        if not self.search_engine:
            return {"general": ["Semantic search not available - using keyword-based analysis"]}

        best_practices = {
            "frameworks": [],
            "databases": [],
            "project_type": [],
            "general": []
        }

        try:
            # 1. Best practices para frameworks específicos
            for framework in frameworks:
                query = f"{framework} best practices architecture patterns"
                results = self.search_engine.search(query, top_k=3, min_relevance=0.4)
                for result in results:
                    content = result['content'][:500]  # Limit to 500 chars
                    if content and content not in best_practices["frameworks"]:
                        best_practices["frameworks"].append(content)

            # 2. Best practices para databases
            for db in databases:
                query = f"{db} database optimization best practices"
                results = self.search_engine.search(query, top_k=2, min_relevance=0.4)
                for result in results:
                    content = result['content'][:500]
                    if content and content not in best_practices["databases"]:
                        best_practices["databases"].append(content)

            # 3. Best practices para tipo de projeto
            if tipo_projeto != "Geral":
                query = f"{tipo_projeto} architecture best practices patterns"
                results = self.search_engine.search(query, top_k=3, min_relevance=0.4)
                for result in results:
                    content = result['content'][:500]
                    if content and content not in best_practices["project_type"]:
                        best_practices["project_type"].append(content)

            # 4. Best practices gerais de código
            query = "code quality testing documentation best practices"
            results = self.search_engine.search(query, top_k=2, min_relevance=0.5)
            for result in results:
                content = result['content'][:500]
                if content and content not in best_practices["general"]:
                    best_practices["general"].append(content)

        except Exception as e:
            print(f"[WARNING] Error fetching best practices: {e}")
            best_practices["general"].append(f"Error fetching best practices: {str(e)}")

        return best_practices

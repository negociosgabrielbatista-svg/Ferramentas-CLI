"""
[MODULO]: Analisador de Projetos
[OBJETIVO]: Detecta stack tecnologico automaticamente
[INPUT]: Path do projeto
[OUTPUT]: Dict com linguagens, frameworks, databases, tipo, complexidade
"""

# 1. IMPORTS
from pathlib import Path
from typing import Dict, List, Set
import json

# 2. CONSTANTES
EXTENSOES_LINGUAGENS = {
    ".py": "Python",
    ".js": "JavaScript",
    ".ts": "TypeScript",
    ".go": "Go",
    ".rs": "Rust",
    ".java": "Java",
    ".cpp": "C++",
    ".cs": "C#",
    ".rb": "Ruby",
    ".php": "PHP",
    ".swift": "Swift",
    ".kt": "Kotlin",
    ".scala": "Scala",
}

FRAMEWORKS_CONHECIDOS = {
    "python": {
        "fastapi": "FastAPI",
        "django": "Django",
        "flask": "Flask",
        "langchain": "LangChain",
        "langgraph": "LangGraph",
        "pydantic": "Pydantic",
        "streamlit": "Streamlit",
        "pandas": "Pandas",
    },
    "javascript": {
        "react": "React",
        "next": "Next.js",
        "vue": "Vue.js",
        "express": "Express.js",
        "angular": "Angular",
    }
}

DATABASES_CONHECIDOS = {
    "postgresql": "PostgreSQL",
    "postgres": "PostgreSQL",
    "psycopg2": "PostgreSQL",
    "mysql": "MySQL",
    "mongodb": "MongoDB",
    "pymongo": "MongoDB",
    "redis": "Redis",
    "sqlite": "SQLite",
    "chromadb": "ChromaDB",
}

# 3. CLASSE PRINCIPAL
class AnalisadorProjeto:
    """[VERIFICADO] Analisa projeto e detecta tecnologias"""

    def __init__(self, projeto_path: str):
        """Inicializa analisador com path do projeto"""
        self.path = Path(projeto_path).resolve()
        if not self.path.exists():
            raise FileNotFoundError(f"Projeto nao encontrado: {projeto_path}")

        self.stack_detectado = {
            "linguagens": [],
            "frameworks": [],
            "databases": [],
            "tipo_projeto": None,
            "complexidade": None
        }

    # 4. METODOS PUBLICOS
    def analisar(self) -> Dict:
        """[VERIFICADO] Executa analise completa"""
        self._detectar_linguagens()
        self._detectar_frameworks()
        self._detectar_databases()
        self._classificar_tipo()
        self._avaliar_complexidade()
        return self.stack_detectado

    # 5. METODOS PRIVADOS
    def _detectar_linguagens(self):
        """[VERIFICADO] Detecta linguagens por extensao"""
        linguagens = set()
        count = 0
        for arquivo in self.path.rglob("*"):
            if count > 1000:
                break
            if arquivo.is_file():
                if arquivo.suffix in EXTENSOES_LINGUAGENS:
                    linguagens.add(EXTENSOES_LINGUAGENS[arquivo.suffix])
            count += 1
        self.stack_detectado["linguagens"] = sorted(list(linguagens))

    def _detectar_frameworks(self):
        """Detecta frameworks em arquivos de dependencia"""
        frameworks = set()
        
        # Python
        req_file = self.path / "requirements.txt"
        if req_file.exists():
            content = req_file.read_text().lower()
            for fw_key, fw_name in FRAMEWORKS_CONHECIDOS["python"].items():
                if fw_key in content:
                    frameworks.add(fw_name)

        # JavaScript
        package_file = self.path / "package.json"
        if package_file.exists():
            try:
                with open(package_file, "r") as f:
                    data = json.load(f)
                    dependencies = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
                    for dep in dependencies:
                        for fw_key, fw_name in FRAMEWORKS_CONHECIDOS["javascript"].items():
                            if fw_key in dep:
                                frameworks.add(fw_name)
            except (json.JSONDecodeError, IOError):
                pass # Ignora erros de parsing ou leitura

        self.stack_detectado["frameworks"] = sorted(list(frameworks))

    def analisar(self) -> Dict:
        """[VERIFICADO] Executa analise completa"""
        self._detectar_linguagens()
        self._detectar_frameworks()
        self._detectar_databases()
        self._classificar_tipo()
        self._avaliar_complexidade()
        return self.stack_detectado

    # 5. METODOS PRIVADOS
    def _detectar_linguagens(self):
        """[VERIFICADO] Detecta linguagens por extensao"""
        linguagens = set()
        count = 0
        for arquivo in self.path.rglob("*"):
            if count > 1000:
                break
            if arquivo.is_file():
                if arquivo.suffix in EXTENSOES_LINGUAGENS:
                    linguagens.add(EXTENSOES_LINGUAGENS[arquivo.suffix])
            count += 1
        self.stack_detectado["linguagens"] = sorted(list(linguagens))

    def _detectar_frameworks(self):
        """Detecta frameworks em arquivos de dependencia e imports de codigo."""
        frameworks = set()
        
        # Python - via requirements.txt
        for req_file in self.path.rglob("requirements.txt"):
            if req_file.exists():
                content = req_file.read_text().lower()
                for fw_key, fw_name in FRAMEWORKS_CONHECIDOS["python"].items():
                    if fw_key in content:
                        frameworks.add(fw_name)

        # Python - via imports em arquivos .py
        for py_file in self.path.rglob("*.py"):
            if py_file.is_file():
                try:
                    content = py_file.read_text().lower()
                    for fw_key, fw_name in FRAMEWORKS_CONHECIDOS["python"].items():
                        if f"import {fw_key}" in content or f"from {fw_key}" in content:
                            frameworks.add(fw_name)
                except (IOError, UnicodeDecodeError):
                    pass

        # JavaScript - via package.json
        for package_file in self.path.rglob("package.json"):
            if package_file.exists():
                try:
                    with open(package_file, "r") as f:
                        data = json.load(f)
                        dependencies = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
                        for dep in dependencies:
                            for fw_key, fw_name in FRAMEWORKS_CONHECIDOS["javascript"].items():
                                if fw_key in dep:
                                    frameworks.add(fw_name)
                except (json.JSONDecodeError, IOError):
                    pass # Ignora erros de parsing ou leitura

        self.stack_detectado["frameworks"] = sorted(list(frameworks))

    def _detectar_databases(self):
        """Detecta databases em arquivos de configuracao e imports de codigo."""
        databases = set()
        config_file_names = [".env", "docker-compose.yml", "docker-compose.yaml", "settings.py", "config.py", "database.py"]

        # Verifica arquivos de configuração
        for file_name in config_file_names:
            for file_path in self.path.rglob(file_name):
                if file_path.exists():
                    try:
                        content = file_path.read_text().lower()
                        for db_key, db_name in DATABASES_CONHECIDOS.items():
                            if db_key in content:
                                databases.add(db_name)
                    except (IOError, UnicodeDecodeError):
                        continue # Ignora arquivos que não podem ser lidos
        
        # Verifica requirements.txt para bancos de dados Python
        for req_file in self.path.rglob("requirements.txt"):
            if req_file.exists():
                content = req_file.read_text().lower()
                for db_key, db_name in DATABASES_CONHECIDOS.items():
                    if db_key in content:
                        databases.add(db_name)

        # Verifica imports em arquivos .py para bancos de dados Python
        for py_file in self.path.rglob("*.py"):
            if py_file.is_file():
                try:
                    content = py_file.read_text().lower()
                    for db_key, db_name in DATABASES_CONHECIDOS.items():
                        if f"import {db_key}" in content or f"from {db_key}" in content:
                            databases.add(db_name)
                except (IOError, UnicodeDecodeError):
                    pass

        # Adiciona SQLite se um arquivo .db for encontrado
        if any(self.path.rglob("*.db")) or any(self.path.rglob("*.sqlite")) or any(self.path.rglob("*.sqlite3")):
            databases.add("SQLite")

        self.stack_detectado["databases"] = sorted(list(databases))

    def _classificar_tipo(self):
        """Classifica o tipo de projeto com base no stack"""
        frameworks = self.stack_detectado["frameworks"]
        databases = self.stack_detectado["databases"]
        linguagens = self.stack_detectado["linguagens"]

        # Regras de classificação
        is_rag = any(f in frameworks for f in ["LangChain", "LangGraph"]) and any(d in databases for d in ["ChromaDB"])
        is_full_stack_js = any(f in frameworks for f in ["React", "Next.js", "Vue.js", "Angular"]) and any(f in frameworks for f in ["Express.js"])
        is_full_stack_py = any(f in frameworks for f in ["Django", "FastAPI", "Flask"]) and any(f in frameworks for f in FRAMEWORKS_CONHECIDOS["javascript"].values())
        is_data_pipeline = any(f in frameworks for f in ["Pandas", "Airflow", "Spark"])
        is_dashboard = any(f in frameworks for f in ["Streamlit", "Dash"])

        tipo = "Geral"
        if is_rag:
            tipo = "RAG System"
        elif is_full_stack_js or is_full_stack_py:
            tipo = "Full-Stack"
        elif is_data_pipeline:
            tipo = "Data Pipeline"
        elif is_dashboard:
            tipo = "Dashboard"
        
        self.stack_detectado["tipo_projeto"] = tipo

    def _avaliar_complexidade(self):
        """Avalia a complexidade do projeto com base em um sistema de pontuação."""
        score = 0
        
        # Pontua por número de arquivos
        num_arquivos = sum(1 for f in self.path.rglob('*') if f.is_file())
        if num_arquivos > 10:
            score += 1
        if num_arquivos > 50:
            score += 1
        if num_arquivos > 200:
            score += 1

        # Pontua por número de linguagens
        num_linguagens = len(self.stack_detectado["linguagens"])
        if num_linguagens > 0:
            score += 2 # Mais agressivo
        if num_linguagens > 1:
            score += 2 # Mais agressivo
        if num_linguagens > 3:
            score += 2 # Mais agressivo

        # Pontua por número de frameworks
        num_frameworks = len(self.stack_detectado["frameworks"])
        if num_frameworks > 0:
            score += 2 # Mais agressivo
        if num_frameworks > 1:
            score += 2 # Mais agressivo
        if num_frameworks > 3:
            score += 2 # Mais agressivo

        # Pontua por número de databases
        num_databases = len(self.stack_detectado["databases"])
        if num_databases > 0:
            score += 1
        if num_databases > 1:
            score += 1

        # Classifica com base na pontuação
        if score <= 3:
            complexidade = "Simples"
        elif score <= 7:
            complexidade = "Medio"
        elif score <= 10:
            complexidade = "Complexo"
        else:
            complexidade = "Enterprise"
            
        self.stack_detectado["complexidade"] = complexidade

# 6. FUNCOES AUXILIARES (se necessario)
def validar_path(path: str) -> bool:
    """Valida se path existe e e um diretorio"""
    return Path(path).is_dir()

# src/core/classificador_projeto.py

from typing import Dict

class ClassificadorProjeto:
    """Classifica o tipo de projeto (Development, Planning, Hybrid) com base na anÃ¡lise."""

    def __init__(self, analise_estrutura: Dict, analise_stack: Dict):
        self.analise_estrutura = analise_estrutura
        self.analise_stack = analise_stack
        self.scores = {
            "DEVELOPMENT": 0,
            "PLANNING": 0,
            "HYBRID": 0, # Usado como fallback
        }

    def classificar(self) -> str:
        """Executa a classificaÃ§Ã£o e retorna o tipo de projeto com maior pontuaÃ§Ã£o."""
        self._calcular_scores()

        # Se nenhum score foi gerado, retorna HÃ­brido
        if not any(self.scores.values()):
            return "HYBRID"

        # LÃ³gica de classificaÃ§Ã£o
        dev_score = self.scores.get("DEVELOPMENT", 0)
        plan_score = self.scores.get("PLANNING", 0)

        # Se ambos tÃªm pontuaÃ§Ã£o significativa, Ã© hÃ­brido
        if dev_score > 4 and plan_score > 4:
            return "HYBRID"

        # Se ambos tÃªm pontuaÃ§Ã£o baixa, Ã© hÃ­brido (fallback)
        if dev_score < 2 and plan_score < 2:
            return "HYBRID"
        
        # Retorna o que tiver maior pontuaÃ§Ã£o
        if dev_score > plan_score:
            return "DEVELOPMENT"
        
        if plan_score > dev_score:
            return "PLANNING"

        # Fallback para projetos equilibrados ou de baixa pontuaÃ§Ã£o
        return "HYBRID"

    def _calcular_scores(self):
        """Calcula as pontuaÃ§Ãµes para cada tipo de projeto com base em heurÃ­sticas."""
        
        # --- PontuaÃ§Ã£o para DEVELOPMENT ---
        if self.analise_stack.get("linguagens"):
            self.scores["DEVELOPMENT"] += len(self.analise_stack["linguagens"]) * 2
        
        if self.analise_stack.get("frameworks"):
            self.scores["DEVELOPMENT"] += len(self.analise_stack["frameworks"])

        # PresenÃ§a de pastas tÃ­picas de desenvolvimento
        dev_folders = ["src", "tests", "app", "server"]
        for folder in self.analise_estrutura.get("diretorios_principais", []):
            if folder in dev_folders:
                self.scores["DEVELOPMENT"] += 5

        # PresenÃ§a de arquivos de dependÃªncia
        dep_files = ["requirements.txt", "package.json", "pom.xml", "build.gradle"]
        for file in self.analise_estrutura.get("arquivos_raiz", []):
            if file in dep_files:
                self.scores["DEVELOPMENT"] += 3

        # --- PontuaÃ§Ã£o para PLANNING ---
        plan_folders = ["00-PLANEJAMENTO", "01-EXECUCAO", "02-RECURSOS", "docs"]
        for folder in self.analise_estrutura.get("diretorios_principais", []):
            if folder in plan_folders:
                self.scores["PLANNING"] += 5

        # Grande quantidade de arquivos de markdown
        if ".md" in self.analise_estrutura.get("tipos_arquivo", {}):
            # Adiciona atÃ© 10 pontos com base no nÃºmero de arquivos .md
            num_md_files = self.analise_estrutura["tipos_arquivo"][".md"]
            self.scores["PLANNING"] += min(num_md_files, 10)

        # PresenÃ§a de arquivos de roadmap ou PRD
        plan_files = ["ROADMAP.md", "PRD.md"]
        for file in self.analise_estrutura.get("arquivos_raiz", []):
            if file.upper() in plan_files:
                self.scores["PLANNING"] += 5
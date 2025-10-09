# src/core/gerador_gemini.py

from pathlib import Path
from typing import Dict

class GeradorGemini:
    """Gera o arquivo GEMINI.md personalizado com base na anÃ¡lise do projeto."""

    def __init__(self, projeto_path: str, analise_projeto: Dict, tipo_projeto: str):
        self.path = Path(projeto_path)
        self.analise_projeto = analise_projeto
        self.tipo_projeto = tipo_projeto
        self.template_dir = Path(__file__).parent.parent.parent / "templates" / "gemini"

    def gerar(self) -> str:
        """Gera o conteÃºdo final do GEMINI.md."""
        template_name = self._selecionar_template()
        template_content = self._carregar_template(template_name)
        conteudo_final = self._preencher_template(template_content)
        return conteudo_final

    def _selecionar_template(self) -> str:
        """Seleciona o template .md apropriado com base no tipo de projeto."""
        tipo_normalizado = self.tipo_projeto.lower().replace(" ", "-")
        
        template_path = self.template_dir / f"{tipo_normalizado}.md"
        if template_path.exists():
            return f"{tipo_normalizado}.md"

        if "rag" in tipo_normalizado:
            return "rag-system.md"
        if "full-stack" in tipo_normalizado:
            return "full-stack.md"
        if "data-pipeline" in tipo_normalizado:
            return "data-pipeline.md"
        
        return "geral.md" # Template padrÃ£o

    def _carregar_template(self, template_name: str) -> str:
        """Carrega o conteÃºdo de um arquivo de template."""
        template_path = self.template_dir / template_name
        if not template_path.exists():
            template_path = self.template_dir / "geral.md"
        return template_path.read_text(encoding="utf-8")

    def _preencher_template(self, template_content: str) -> str:
        """Preenche os placeholders do template com dados da anÃ¡lise do projeto."""
        conteudo_final = template_content

        conteudo_final = conteudo_final.replace(
            "{LINGUAGENS}", ", ".join(self.analise_projeto.get("linguagens", ["N/A"]))
        )
        conteudo_final = conteudo_final.replace(
            "{FRAMEWORKS}", ", ".join(self.analise_projeto.get("frameworks", ["N/A"]))
        )
        conteudo_final = conteudo_final.replace(
            "{DATABASES}", ", ".join(self.analise_projeto.get("databases", ["N/A"]))
        )
        conteudo_final = conteudo_final.replace(
            "{TIPO_PROJETO}", self.tipo_projeto
        )
        conteudo_final = conteudo_final.replace(
            "{COMPLEXIDADE}", self.analise_projeto.get("complexidade", "N/A")
        )

        return conteudo_final
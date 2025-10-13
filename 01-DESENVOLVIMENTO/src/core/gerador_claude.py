# src/core/gerador_claude.py

from pathlib import Path
from typing import Dict

class GeradorClaude:
    """Gera o arquivo CLAUDE.md personalizado com base na anÃ¡lise do projeto."""

    def __init__(self, projeto_path: str, analise_projeto: Dict, tipo_projeto: str):
        self.path = Path(projeto_path)
        self.analise_projeto = analise_projeto
        self.tipo_projeto = tipo_projeto
        self.template_dir = Path(__file__).parent.parent.parent / "templates" / "claude"

    def gerar(self) -> str:
        """Gera o conteÃºdo final do CLAUDE.md."""
        template_name = self._selecionar_template()
        template_content = self._carregar_template(template_name)
        conteudo_final = self._preencher_template(template_content)
        return conteudo_final

    def _selecionar_template(self) -> str:
        """Seleciona o template .md apropriado com base no tipo de projeto."""
        # Normaliza o tipo de projeto para corresponder aos nomes dos templates
        tipo_normalizado = self.tipo_projeto.lower().replace(" ", "-")
        
        # Tenta encontrar um template especÃ­fico
        template_path = self.template_dir / f"{tipo_normalizado}.md"
        if template_path.exists():
            return f"{tipo_normalizado}.md"

        # Fallback para templates mais genÃ©ricos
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
            # Se o template especÃ­fico nÃ£o for encontrado, usa o geral
            template_path = self.template_dir / "geral.md"
        return template_path.read_text(encoding="utf-8")

    def _preencher_template(self, template_content: str) -> str:
        """Preenche os placeholders do template com dados da anÃ¡lise do projeto."""
        conteudo_final = template_content

        # SubstituiÃ§Ãµes bÃ¡sicas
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

        # Substituição de Best Practices (Semantic Search Integration)
        best_practices = self.analise_projeto.get("best_practices", {})
        best_practices_text = self._formatar_best_practices(best_practices)
        conteudo_final = conteudo_final.replace(
            "{BEST_PRACTICES}", best_practices_text
        )

        # Adicionar mais substituiÃ§Ãµes conforme a necessidade dos templates

        return conteudo_final

    def _formatar_best_practices(self, best_practices: Dict) -> str:
        """
        Formata as best practices para inclusão no CLAUDE.md.

        Args:
            best_practices: Dict com best practices por categoria

        Returns:
            String formatada em markdown
        """
        if not best_practices or not any(best_practices.values()):
            return "N/A (Semantic search não disponível)"

        formatted = []

        # 1. Best Practices de Frameworks
        if best_practices.get("frameworks"):
            formatted.append("### Frameworks:")
            for i, practice in enumerate(best_practices["frameworks"][:3], 1):  # Limit to top 3
                formatted.append(f"{i}. {practice}")
            formatted.append("")

        # 2. Best Practices de Databases
        if best_practices.get("databases"):
            formatted.append("### Databases:")
            for i, practice in enumerate(best_practices["databases"][:2], 1):  # Limit to top 2
                formatted.append(f"{i}. {practice}")
            formatted.append("")

        # 3. Best Practices do Tipo de Projeto
        if best_practices.get("project_type"):
            formatted.append("### Arquitetura:")
            for i, practice in enumerate(best_practices["project_type"][:3], 1):
                formatted.append(f"{i}. {practice}")
            formatted.append("")

        # 4. Best Practices Gerais
        if best_practices.get("general"):
            formatted.append("### Gerais:")
            for i, practice in enumerate(best_practices["general"][:2], 1):
                formatted.append(f"{i}. {practice}")

        return "\n".join(formatted) if formatted else "N/A"
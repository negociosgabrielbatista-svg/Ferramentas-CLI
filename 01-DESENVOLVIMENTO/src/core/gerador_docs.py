# -*- coding: utf-8 -*-
"""
Módulo para geração automática de documentação do projeto.

Este módulo contém a lógica para criar documentos de planejamento, como
ROADMAP, MAPA-EXECUCAO, GIT-WORKFLOW, etc., com base em templates Jinja2
e informações coletadas do usuário ou do projeto.
"""

from pathlib import Path
from typing import Dict, Any
from jinja2 import Environment, FileSystemLoader

class GeradorDocs:
    """Gera documentos de projeto a partir de templates."""

    def __init__(self, config: Dict[str, Any], template_path: Path):
        """Inicializa o gerador de documentos.

        Args:
            config (Dict[str, Any]): Configurações coletadas do usuário.
            template_path (Path): Caminho para o diretório de templates.
        """
        self.config = config
        self.env = Environment(loader=FileSystemLoader(template_path, encoding='utf-8'), trim_blocks=True, lstrip_blocks=True)

    def _render_template(self, template_name: str) -> str:
        """Renderiza um template com a configuração fornecida."""
        template = self.env.get_template(template_name)
        return template.render(self.config)

    def gerar_roadmap(self) -> str:
        """Gera o arquivo ROADMAP.md."""
        return self._render_template("roadmap.md.jinja2")

    def gerar_mapa_execucao(self) -> str:
        """Gera o arquivo MAPA-EXECUCAO-V2.md."""
        return self._render_template("mapa-execucao.md.jinja2")

    def gerar_git_workflow(self) -> str:
        """Gera o arquivo GIT-WORKFLOW-V2.md."""
        return self._render_template("git-workflow-gitflow.md.jinja2")

    def gerar_pr_template(self) -> str:
        """Gera o template de Pull Request."""
        return self._render_template("pr-template.md.jinja2")

    def gerar_todos(self) -> Dict[str, str]:
        """Gera todos os documentos de uma vez."""
        documentos = {
            "ROADMAP-V2-PROFESSIONAL.md": self.gerar_roadmap(),
            "MAPA-EXECUCAO-V2.md": self.gerar_mapa_execucao(),
            "GIT-WORKFLOW-V2.md": self.gerar_git_workflow(),
            ".github/PULL_REQUEST_TEMPLATE.md": self.gerar_pr_template(),
        }
        return documentos
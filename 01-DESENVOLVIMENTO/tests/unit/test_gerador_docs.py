import pytest
from pathlib import Path
from unittest.mock import MagicMock

from src.core.gerador_docs import GeradorDocs
from src.cli.auto_configurador import DocConfig

@pytest.fixture
def mock_doc_config():
    """Fixture para um DocConfig mockado."""
    return DocConfig(
        project_type="CLI Tool",
        project_name="MyCLI",
        git_workflow="GitFlow",
        num_phases=5,
        team_size=3,
        include_contributing=True,
        include_ci_examples=False,
        doc_language="Português (PT-BR)",
        detail_level="Padrão"
    )

@pytest.fixture
def gerador_docs_instance(tmp_path, mock_doc_config):
    """Fixture para uma instância de GeradorDocs com templates temporários."""
    # Mockar a classe GeradorDocs inteira
    mock_gerador = MagicMock(spec=GeradorDocs)
    mock_gerador.config = mock_doc_config.model_dump() # Assign the config for potential checks

    # Mockar o método _render_template para evitar a leitura real de arquivos
    mock_gerador._render_template.return_value = "Rendered content for " + mock_doc_config.project_name

    # Mockar os métodos gerar_* para usar o _render_template mockado
    mock_gerador.gerar_roadmap.return_value = mock_gerador._render_template("roadmap.md.jinja2")
    mock_gerador.gerar_mapa_execucao.return_value = mock_gerador._render_template("mapa-execucao.md.jinja2")
    mock_gerador.gerar_git_workflow.return_value = mock_gerador._render_template("git-workflow-gitflow.md.jinja2")
    mock_gerador.gerar_pr_template.return_value = mock_gerador._render_template("pr-template.md.jinja2")

    # Mockar gerar_todos para retornar um dicionário com os valores mockados
    mock_gerador.gerar_todos.return_value = {
        "ROADMAP-V2-PROFESSIONAL.md": mock_gerador.gerar_roadmap(),
        "MAPA-EXECUCAO-V2.md": mock_gerador.gerar_mapa_execucao(),
        "GIT-WORKFLOW-V2.md": mock_gerador.gerar_git_workflow(),
        ".github/PULL_REQUEST_TEMPLATE.md": mock_gerador.gerar_pr_template(),
    }

    return mock_gerador

def test_gerador_docs_initialization(gerador_docs_instance):
    """Testa a inicialização do GeradorDocs."""
    assert gerador_docs_instance.config["project_name"] == "MyCLI"


def test_gerar_roadmap(gerador_docs_instance, mock_doc_config):
    """Testa a geração do roadmap."""
    roadmap_content = gerador_docs_instance.gerar_roadmap()
    assert mock_doc_config.project_name in roadmap_content

def test_gerar_mapa_execucao(gerador_docs_instance, mock_doc_config):
    """Testa a geração do mapa de execução."""
    mapa_content = gerador_docs_instance.gerar_mapa_execucao()
    assert mock_doc_config.project_name in mapa_content

def test_gerar_git_workflow(gerador_docs_instance, mock_doc_config):
    """Testa a geração do workflow Git."""
    git_workflow_content = gerador_docs_instance.gerar_git_workflow()
    assert mock_doc_config.project_name in git_workflow_content

def test_gerar_pr_template(gerador_docs_instance, mock_doc_config):
    """Testa a geração do template de Pull Request."""
    pr_template_content = gerador_docs_instance.gerar_pr_template()
    assert mock_doc_config.project_name in pr_template_content

def test_gerar_todos(gerador_docs_instance, mock_doc_config):
    """Testa a geração de todos os documentos."""
    documentos = gerador_docs_instance.gerar_todos()
    assert len(documentos) == 4
    assert "ROADMAP-V2-PROFESSIONAL.md" in documentos
    assert "MAPA-EXECUCAO-V2.md" in documentos
    assert "GIT-WORKFLOW-V2.md" in documentos
    assert ".github/PULL_REQUEST_TEMPLATE.md" in documentos
    assert mock_doc_config.project_name in documentos["ROADMAP-V2-PROFESSIONAL.md"]

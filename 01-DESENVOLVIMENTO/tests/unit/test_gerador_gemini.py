# tests/unit/test_gerador_gemini.py

import pytest
from pathlib import Path
from unittest.mock import patch

from core.gerador_gemini import GeradorGemini

@pytest.fixture
def mock_templates_dir(tmp_path):
    """Cria um diretÃ³rio temporÃ¡rio com templates mock para Gemini."""
    gemini_templates = tmp_path / "templates" / "gemini"
    gemini_templates.mkdir(parents=True)
    
    (gemini_templates / "geral.md").write_text("Geral Gemini: {LINGUAGENS}, {FRAMEWORKS}, {TIPO_PROJETO}")
    (gemini_templates / "rag-system.md").write_text("RAG Gemini: {LINGUAGENS}, {DATABASES}")
    (gemini_templates / "full-stack.md").write_text("FullStack Gemini: {LINGUAGENS}, {FRAMEWORKS}")
    
    return gemini_templates

@pytest.fixture
def mock_analise_projeto():
    """Fornece dados de anÃ¡lise de projeto mock."""
    return {
        "linguagens": ["Python", "Java"],
        "frameworks": ["Django", "Spring"],
        "databases": ["MySQL", "PostgreSQL"],
        "tipo_projeto": "Full-Stack",
        "complexidade": "Medio"
    }

def test_selecionar_template_especifico(mock_templates_dir, mock_analise_projeto):
    """Testa se o template especÃ­fico Ã© selecionado corretamente."""
    with patch('pathlib.Path', return_value=mock_templates_dir.parent.parent):
        gerador = GeradorGemini("./projeto", mock_analise_projeto, "RAG System")
        gerador.template_dir = mock_templates_dir # Mock the template_dir attribute
        template_name = gerador._selecionar_template()
        assert template_name == "rag-system.md"

def test_selecionar_template_geral(mock_templates_dir, mock_analise_projeto):
    """Testa se o template geral Ã© selecionado para tipo desconhecido."""
    with patch('pathlib.Path', return_value=mock_templates_dir.parent.parent):
        gerador = GeradorGemini("./projeto", mock_analise_projeto, "TipoInexistente")
        gerador.template_dir = mock_templates_dir # Mock the template_dir attribute
        template_name = gerador._selecionar_template()
        assert template_name == "geral.md"

def test_preencher_template(mock_templates_dir, mock_analise_projeto):
    """Testa se os placeholders sÃ£o preenchidos corretamente."""
    with patch('pathlib.Path', return_value=mock_templates_dir.parent.parent):
        gerador = GeradorGemini("./projeto", mock_analise_projeto, "Full-Stack")
        gerador.template_dir = mock_templates_dir # Mock the template_dir attribute
        
        # ForÃ§a o template a ser o full-stack.md para este teste
        gerador._selecionar_template = lambda: "full-stack.md"
        template_content = gerador._carregar_template("full-stack.md")
        conteudo_final = gerador._preencher_template(template_content)

        assert "FullStack Gemini: Python, Java, Django, Spring" in conteudo_final

def test_gerar_conteudo_completo(mock_templates_dir, mock_analise_projeto):
    """Testa o fluxo completo de geraÃ§Ã£o do GEMINI.md."""
    with patch('pathlib.Path', return_value=mock_templates_dir.parent.parent):
        gerador = GeradorGemini("./projeto", mock_analise_projeto, "RAG System")
        gerador.template_dir = mock_templates_dir # Mock the template_dir attribute
        conteudo = gerador.gerar()

        assert "RAG Gemini: Python, Java, MySQL, PostgreSQL" in conteudo
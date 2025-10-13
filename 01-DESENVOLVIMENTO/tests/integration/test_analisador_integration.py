import pytest
from click.testing import CliRunner
from unittest.mock import patch, MagicMock
from pathlib import Path
import sys

# Adicionar o caminho do src ao sys.path
sys.path.insert(0, str(Path(__file__).parent.parent.parent / 'src'))

from cli.auto_configurador import main

@pytest.fixture
def runner():
    return CliRunner()

@pytest.fixture
def mock_project(tmp_path):
    """Cria uma estrutura de projeto RAG mÃ­nima para teste."""
    project_dir = tmp_path / "rag_project"
    project_dir.mkdir()
    (project_dir / "requirements.txt").write_text("langchain==0.1.0\nchromadb==0.4.0\nfastapi==0.100.0")
    (project_dir / "main.py").write_text("import langchain\nimport chromadb\nprint('hello rag')")
    return project_dir


@patch('core.analisador_projeto.SemanticSearchEngine')
def test_full_analysis_and_generation(mock_search_engine_class, runner, mock_project):
    """
    Testa o fluxo completo: anÃ¡lise semÃ¢ntica, reorganizaÃ§Ã£o (mockada) e geraÃ§Ã£o de docs.
    """
    # Configurar o mock do SemanticSearchEngine
    mock_search_instance = MagicMock()
    mock_search_instance.search.return_value = [
        {'metadata': {'tool': 'langchain'}, 'relevance_score': 0.95},
        {'metadata': {'tool': 'chromadb'}, 'relevance_score': 0.92},
        {'metadata': {'tool': 'fastapi'}, 'relevance_score': 0.88},
    ]
    mock_search_engine_class.return_value = mock_search_instance

    # Mockar o apresentador para nÃ£o pedir input interativo
    with patch('cli.auto_configurador.ApresentadorProposta.apresentar_e_confirmar', return_value=True) as mock_apresentar, \
         patch('core.executor_reorganizacao.ExecutorReorganizacao.executar', return_value=True) as mock_executar:

        # Executar o comando principal no projeto mock
        result = runner.invoke(main, [str(mock_project), '--yes'])

        # 1. Verificar se o comando foi bem-sucedido
        assert result.exit_code == 0, f"CLI command failed: {result.output}"

        # 2. Verificar se a anÃ¡lise semÃ¢ntica foi chamada
        mock_search_instance.search.assert_called()

        # 3. Verificar se os arquivos CLAUDE.md e GEMINI.md foram gerados
        claude_md_path = mock_project / "CLAUDE.md"
        gemini_md_path = mock_project / "GEMINI.md"
        assert claude_md_path.exists(), "CLAUDE.md nÃ£o foi gerado"
        assert gemini_md_path.exists(), "GEMINI.md nÃ£o foi gerado"

        # 4. Verificar o conteÃºdo dos arquivos gerados
        claude_content = claude_md_path.read_text(encoding="utf-8")
        gemini_content = gemini_md_path.read_text(encoding="utf-8")

        # Verificar se o template de RAG System foi usado e preenchido
        assert "Projeto: Sistema RAG" in claude_content
        assert "Arquitetura Proposta" in claude_content
        assert "LangChain" in claude_content
        assert "ChromaDB" in claude_content
        assert "FastAPI" in claude_content

        assert "para Gemini" in gemini_content
        assert "Script de Ingestao" in gemini_content

import pytest
from click.testing import CliRunner
from pathlib import Path
import os
import shutil

# Adicionar o caminho do src ao sys.path para importar o auto_configurador
import sys
sys.path.insert(0, str(Path(__file__).parent.parent.parent / 'src'))

from cli.auto_configurador import main
from tests.e2e.fixtures.project_factory import (
    create_fake_rag_project,
    create_fake_fullstack_project,
    create_fake_data_pipeline_project
)

@pytest.fixture
def runner():
    return CliRunner()

@pytest.fixture
def temp_project_dir(tmp_path):
    # Cria um diretório temporário para cada teste de projeto
    project_path = tmp_path / "test_project"
    yield project_path
    # Limpa o diretório após o teste
    if project_path.exists():
        shutil.rmtree(project_path)

def test_e2e_rag_project_with_yes_flag(runner, temp_project_dir):
    """Testa o fluxo E2E para um projeto RAG com a flag --yes."""
    create_fake_rag_project(temp_project_dir)
    
    result = runner.invoke(main, [str(temp_project_dir), '--yes'])
    
    # Ler analise_result do arquivo temporário
    import json
    analise_result_file = temp_project_dir / ".analise_result.json"
    assert analise_result_file.exists()
    analise_result_from_file = json.loads(analise_result_file.read_text(encoding="utf-8"))
    
    print(f"[DEBUG] analise_result_from_file: {analise_result_from_file}") # DEBUG PRINT
    assert result.exit_code == 0
    assert "CLAUDE.md" in os.listdir(temp_project_dir)
    assert "GEMINI.md" in os.listdir(temp_project_dir)
    
    # Nova asserção para verificar a detecção de LangChain
    assert "LangChain" in analise_result_from_file["frameworks"]
    
    claude_md_content = (temp_project_dir / "CLAUDE.md").read_text()
    gemini_md_content = (temp_project_dir / "GEMINI.md").read_text()    
    assert "LangChain" in claude_md_content
    assert "RAG System" in claude_md_content
    assert "ChromaDB" in gemini_md_content
    
    # Medir tempo de execução (simulado, pois CliRunner não mede diretamente)
    # Para medição real, usar pytest-benchmark em um teste separado
    # assert result.duration < 15 # Isso não funciona diretamente com CliRunner

def test_e2e_fullstack_project(runner, temp_project_dir):
    """Testa o fluxo E2E para um projeto Full-Stack."""
    create_fake_fullstack_project(temp_project_dir)
    
    result = runner.invoke(main, [str(temp_project_dir), '--yes'])
    
    assert result.exit_code == 0
    assert "CLAUDE.md" in os.listdir(temp_project_dir)
    assert "GEMINI.md" in os.listdir(temp_project_dir)
    
    claude_md_content = (temp_project_dir / "CLAUDE.md").read_text()
    gemini_md_content = (temp_project_dir / "GEMINI.md").read_text()
    
    assert "FastAPI" in claude_md_content
    assert "React" in gemini_md_content
    assert "Full-Stack" in claude_md_content # Validar tipo_projeto
    # assert "Medio" in claude_md_content # Validar complexidade (requer análise mais profunda do output)

def test_e2e_data_pipeline_project(runner, temp_project_dir):
    """Testa o fluxo E2E para um projeto de Data Pipeline."""
    create_fake_data_pipeline_project(temp_project_dir)
    
    result = runner.invoke(main, [str(temp_project_dir), '--yes'])
    assert result.exit_code == 0
    assert "CLAUDE.md" in os.listdir(temp_project_dir)
    assert "GEMINI.md" in os.listdir(temp_project_dir)
    
    claude_md_content = (temp_project_dir / "CLAUDE.md").read_text()
    gemini_md_content = (temp_project_dir / "GEMINI.md").read_text()
    
    assert "Pandas" in claude_md_content
    assert "Data Pipeline" in claude_md_content # Validar tipo_projeto

def test_e2e_invalid_path_handling(runner):
    """Testa o tratamento de caminho inválido."""
    invalid_path = "/path/to/nonexistent/project"
    result = runner.invoke(main, [invalid_path, '--yes'])
    assert result.exit_code != 0 # Deve falhar
    assert "Directory '" in result.output and "' does not exist." in result.output

def test_e2e_user_cancellation(runner, temp_project_dir):
    """Simula o usuário recusando a proposta e valida que arquivos não são criados."""
    create_fake_rag_project(temp_project_dir)
    
    # Simula a entrada 'n' para a pergunta de confirmação
    result = runner.invoke(main, [str(temp_project_dir)], input='n\n')
    assert result.exit_code == 0 # O cancelamento é um fluxo esperado, não um erro
    assert "Operação cancelada pelo usuário." in result.output
    assert "CLAUDE.md" not in os.listdir(temp_project_dir)
    assert "GEMINI.md" not in os.listdir(temp_project_dir)
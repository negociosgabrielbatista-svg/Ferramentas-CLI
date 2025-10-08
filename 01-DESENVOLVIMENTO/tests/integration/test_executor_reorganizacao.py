# tests/integration/test_executor_reorganizacao.py

import pytest
from pathlib import Path
import shutil
from unittest.mock import patch

from core.executor_reorganizacao import ExecutorReorganizacao

@pytest.fixture
def mock_projeto_baguncado(tmp_path):
    """Cria um projeto simulado e desorganizado para testes."""
    # Estrutura inicial
    (tmp_path / "main.py").write_text("print('hello')")
    (tmp_path / "utils.py").write_text("def func(): pass")
    (tmp_path / "config.ini").write_text("[settings]\nkey=value")
    (tmp_path / "docs/old_doc.md").mkdir(parents=True)
    (tmp_path / "docs/old_doc.md/README.md").write_text("# Old Doc")
    (tmp_path / "README.md").write_text("# Project")
    (tmp_path / "requirements.txt").write_text("pytest")

    # Arquivos na raiz que seriam movidos
    (tmp_path / "temp_script.py").write_text("import os")
    (tmp_path / "temp_notes.md").write_text("Notas")

    return tmp_path

@pytest.fixture
def mock_proposta():
    """Cria uma proposta de reorganizaÃ§Ã£o simulada."""
    return {
        "tipo_template": "DEVELOPMENT",
        "estrutura_sugerida": {
            "src/": "CÃ³digo-fonte principal",
            "tests/": "Testes automatizados",
            "docs/": "DocumentaÃ§Ã£o tÃ©cnica",
        },
        "movimentacoes": [
            {"de": "./*.py", "para": "src/", "descricao": "Mover arquivos Python"},
            {"de": "./*.md (exceto README.md)", "para": "docs/", "descricao": "Mover arquivos Markdown"},
        ],
        "justificativa": ["Justificativa de teste"],
        "arquivos_raiz_sugeridos": ["LICENSE.md", ".gitignore"]
    }

def test_executar_reorganizacao_sucesso(mock_projeto_baguncado, mock_proposta):
    """Testa a execuÃ§Ã£o completa da reorganizaÃ§Ã£o com sucesso."""
    executor = ExecutorReorganizacao(str(mock_projeto_baguncado), mock_proposta)
    
    # Mock shutil.move para nÃ£o mover arquivos de verdade, apenas simular
    with patch('shutil.move') as mock_move:
        resultado = executor.executar()

        assert resultado is True
        assert (mock_projeto_baguncado / "_backup_antes_organizacao").is_dir()
        assert (mock_projeto_baguncado / "src").is_dir()
        assert (mock_projeto_baguncado / "tests").is_dir()
        assert (mock_projeto_baguncado / "docs").is_dir()
        assert (mock_projeto_baguncado / "LICENSE.md").is_file()
        assert (mock_projeto_baguncado / ".gitignore").is_file()
        assert any("Backup criado" in log for log in executor.log_mudancas)
        assert any("Criado diretorio: src/" in log for log in executor.log_mudancas)
        assert any("Simulando movimentacao" in log for log in executor.log_mudancas)
        assert any("Criado arquivo raiz: LICENSE.md" in log for log in executor.log_mudancas)
        assert any("Reorganizacao concluida com sucesso." in log for log in executor.log_mudancas)

        # Verifica se o backup contÃ©m os arquivos originais
        assert (executor.backup_path / "main.py").is_file()
        assert (executor.backup_path / "README.md").is_file()

def test_executar_reorganizacao_com_erro_rollback(mock_projeto_baguncado, mock_proposta):
    """Testa se o rollback Ã© executado em caso de erro durante a reorganizaÃ§Ã£o."""
    executor = ExecutorReorganizacao(str(mock_projeto_baguncado), mock_proposta)

    # Simula um erro durante a criaÃ§Ã£o da estrutura
    with patch.object(executor, '_criar_estrutura', side_effect=Exception("Erro simulado")):
        resultado = executor.executar()

        assert resultado is False
        assert any("Erro durante a reorganizacao" in log for log in executor.log_mudancas)
        assert any("Rollback executado." in log for log in executor.log_mudancas)
        
        # Verifica se os arquivos originais foram restaurados (apenas alguns exemplos)
        assert (mock_projeto_baguncado / "main.py").is_file()
        assert (mock_projeto_baguncado / "README.md").is_file()
        assert not (mock_projeto_baguncado / "src").is_dir() # src nÃ£o deve existir apÃ³s rollback

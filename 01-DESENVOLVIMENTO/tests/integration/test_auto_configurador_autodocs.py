import pytest
from click.testing import CliRunner
from unittest.mock import patch, MagicMock
from pathlib import Path

from src.cli.auto_configurador import main

@pytest.fixture
def runner():
    return CliRunner()

@pytest.fixture
def mock_questionary_answers():
    """Mocks questionary answers for a predictable test flow."""
    return [
        "CLI Tool",  # Tipo de projeto
        "TestProject",  # Nome do projeto
        "GitFlow (branches: main, develop, feature/*, release/*)",  # Git workflow
        "5",  # Número de fases
        "3",  # Tamanho da equipe
        True,  # Gerar CONTRIBUTING.md
        False,  # Incluir exemplos de CI/CD
        "English (EN)",  # Idioma da documentação
        "Padrão"  # Nível de detalhe
    ]

def test_init_command_generates_docs(runner, tmp_path, mock_questionary_answers):
    """Testa se o comando --init gera os documentos esperados."""
    # Criar mocks que simulam o comportamento do questionary corretamente
    # questionary.select() retorna um objeto que tem o método .ask()
    mock_select = MagicMock()
    mock_text = MagicMock()
    mock_confirm = MagicMock()

    # Configurar os mocks para retornarem os valores esperados quando .ask() for chamado
    # Usamos side_effect para simular múltiplas chamadas sequenciais
    mock_select_calls = [
        mock_questionary_answers[0],  # Tipo de projeto
        mock_questionary_answers[2],  # Git workflow
        mock_questionary_answers[7],  # Idioma da documentação
        mock_questionary_answers[8]   # Nível de detalhe
    ]
    mock_text_calls = [
        mock_questionary_answers[1],  # Nome do projeto
        mock_questionary_answers[3],  # Número de fases
        mock_questionary_answers[4]   # Tamanho da equipe
    ]
    mock_confirm_calls = [
        mock_questionary_answers[5],  # Gerar CONTRIBUTING.md
        mock_questionary_answers[6]   # Incluir exemplos de CI/CD
    ]

    # Mockar de forma que retorne um objeto que tem .ask()
    mock_select.return_value.ask.side_effect = mock_select_calls
    mock_text.return_value.ask.side_effect = mock_text_calls
    mock_confirm.return_value.ask.side_effect = mock_confirm_calls

    # Criar mock do Console para evitar problemas com emojis no Windows
    mock_console = MagicMock()

    # Aplicar os patches no módulo correto
    with patch('src.cli.auto_configurador.questionary.select', mock_select), \
         patch('src.cli.auto_configurador.questionary.text', mock_text), \
         patch('src.cli.auto_configurador.questionary.confirm', mock_confirm), \
         patch('src.cli.auto_configurador.Path.cwd', return_value=tmp_path), \
         patch('src.cli.auto_configurador.Console', return_value=mock_console):

        # Executar o comando --init
        result = runner.invoke(main, ['--init'])

        # Verificar que o comando foi executado com sucesso
        assert result.exit_code == 0, f"Exit code: {result.exit_code}, Output: {result.output}"

        # Verificar que os arquivos esperados foram criados
        expected_files = [
            "ROADMAP-V2-PROFESSIONAL.md",
            "MAPA-EXECUCAO-V2.md",
            "GIT-WORKFLOW-V2.md",
            ".github/PULL_REQUEST_TEMPLATE.md"
        ]

        for file_name in expected_files:
            file_path = tmp_path / file_name
            assert file_path.exists(), f"Arquivo esperado não foi criado: {file_name}"

            # Verificar que o arquivo não está vazio
            content = file_path.read_text(encoding='utf-8')
            assert len(content) > 0, f"Arquivo {file_name} está vazio"

            # Verificar que o nome do projeto foi interpolado corretamente
            assert "TestProject" in content, f"Nome do projeto não encontrado em {file_name}"

        # Verificar que o Console.print foi chamado (mockado)
        # Não podemos verificar o output diretamente porque o Console está mockado
        assert mock_console.print.called, "Console.print deveria ter sido chamado"
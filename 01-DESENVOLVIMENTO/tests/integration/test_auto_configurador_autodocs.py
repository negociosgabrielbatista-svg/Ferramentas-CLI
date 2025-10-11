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
    # Mockar questionary.select, questionary.text e questionary.confirm
    with patch('src.cli.auto_configurador.questionary.select') as mock_select_func:
        mock_select_func.return_value.ask.side_effect = [
            mock_questionary_answers[0], # Tipo de projeto
            mock_questionary_answers[2], # Git workflow
            mock_questionary_answers[7], # Idioma da documentação
            mock_questionary_answers[8]  # Nível de detalhe
        ]
        with patch('src.cli.auto_configurador.questionary.text') as mock_text_func:
            mock_text_func.return_value.ask.side_effect = [
                mock_questionary_answers[1], # Nome do projeto
                mock_questionary_answers[3], # Número de fases
                mock_questionary_answers[4]  # Tamanho da equipe
            ]
            with patch('src.cli.auto_configurador.questionary.confirm') as mock_confirm_func:
                mock_confirm_func.return_value.ask.side_effect = [
                    mock_questionary_answers[5], # Gerar CONTRIBUTING.md
                    mock_questionary_answers[6]  # Incluir exemplos de CI/CD
                ]

import pytest
import io
import sys
from unittest.mock import patch, MagicMock
from rich.console import Console

from cli.apresentador_proposta import ApresentadorProposta

@pytest.fixture
def sample_proposta():
    """Provides a sample proposal dictionary for testing the presenter."""
    return {
        "tipo_template": "DEVELOPMENT",
        "estrutura_sugerida": {
            "src/": "Codigo-fonte principal",
            "tests/": "Testes automatizados",
        },
        "movimentacoes": [
            {
                "de": "./*.py",
                "para": "src/",
                "descricao": "Mover arquivos de codigo Python"
            }
        ],
        "justificativa": [
            "A estrutura sugerida e baseada no template 'DEVELOPMENT'.",
            "A reorganizacao ira limpar o diretorio raiz."
        ]
    }

def test_apresentacao_completa(sample_proposta):
    """Testa se todos os elementos da proposta sao exibidos na saida."""
    apresentador = ApresentadorProposta(sample_proposta)

    # Mock a confirmacao do usuario para nao bloquear o teste
    with patch('rich.prompt.Confirm.ask', return_value=True) as mock_ask:
        captured_output = io.StringIO()
        apresentador.console.file = captured_output # Patch the instance's file attribute

        resultado = apresentador.apresentar_e_confirmar()
        output = captured_output.getvalue()

        # Verifica se o resultado da confirmacao foi repassado
        assert resultado is True
        mock_ask.assert_called_once()

        # Verifica se os elementos chave estao na saida capturada
        assert "AI DevTools - Organizador de Projeto" in output
        assert "DEVELOPMENT" in output
        assert "Por que organizar?" in output
        assert "limpar o diretorio raiz" in output
        assert "Nova Estrutura de Pastas Sugerida" in output
        assert "src/" in output
        assert "Plano de A\xe7\xe3o" in output
        assert "Mover arquivos de codigo Python" in output
        
def test_apresentacao_sem_movimentacoes(sample_proposta):
    """Testa se a tabela de movimentacoes nao e exibida se nao houver movimentacoes."""
    proposta_sem_mov = sample_proposta.copy()
    proposta_sem_mov["movimentacoes"] = []

    apresentador = ApresentadorProposta(proposta_sem_mov)

    with patch('rich.prompt.Confirm.ask', return_value=False):
        captured_output = io.StringIO()
        apresentador.console.file = captured_output # Patch the instance's file attribute

        apresentador.apresentar_e_confirmar()
        output = captured_output.getvalue()

        assert "Plano de Acao" not in output

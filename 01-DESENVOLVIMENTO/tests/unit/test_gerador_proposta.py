# tests/unit/test_gerador_proposta.py

import pytest
from core.gerador_proposta import GeradorProposta

@pytest.fixture
def mock_analise_estrutura():
    """Provides a sample analysis result for testing."""
    return {
        "total_arquivos": 50,
        "total_diretorios": 10,
        "profundidade_maxima": 6,
        "tipos_arquivo": {".py": 30, ".md": 5},
        "diretorios_principais": ["app", "docs"],
        "problemas": [
            {
                "tipo": "PROFUNDIDADE_EXCESSIVA",
                "gravidade": "ALTA",
                "descricao": "6 nÃ­veis (ideal: d 3)"
            },
            {
                "tipo": "RAIZ_DESORGANIZADA",
                "gravidade": "MEDIA",
                "descricao": "12 arquivos na raiz (ideal: d 5)"
            }
        ]
    }

def test_gerar_proposta_development(mock_analise_estrutura):
    """Testa a geraÃ§Ã£o de uma proposta para um projeto de Desenvolvimento."""
    gerador = GeradorProposta("DEVELOPMENT", mock_analise_estrutura)
    proposta = gerador.gerar()

    assert proposta["tipo_template"] == "DEVELOPMENT"
    assert "src/" in proposta["estrutura_sugerida"]
    assert len(proposta["justificativa"]) > 1
    assert any("template 'DEVELOPMENT'" in s for s in proposta["justificativa"])

def test_fallback_para_template_hybrid():
    """Testa se um tipo de projeto desconhecido resulta no template HYBRID."""
    analise_vazia = {"problemas": []}
    gerador = GeradorProposta("TIPO_DESCONHECIDO", analise_vazia)
    proposta = gerador.gerar()

    assert proposta["tipo_template"] == "HYBRID"
    assert "01-DESENVOLVIMENTO/" in proposta["estrutura_sugerida"]

def test_geracao_de_justificativas(mock_analise_estrutura):
    """Verifica se as justificativas sÃ£o geradas com base nos problemas encontrados."""
    gerador = GeradorProposta("DEVELOPMENT", mock_analise_estrutura)
    proposta = gerador.gerar()

    justificativas = " ".join(proposta["justificativa"])
    assert "reduzir a profundidade" in justificativas
    assert "limpar o diretÃ³rio raiz" in justificativas

def test_geracao_de_movimentacoes(mock_analise_estrutura):
    """Verifica se o mapeamento de arquivos gera propostas de movimentaÃ§Ã£o."""
    gerador = GeradorProposta("DEVELOPMENT", mock_analise_estrutura)
    proposta = gerador.gerar()

    assert len(proposta["movimentacoes"]) > 0
    assert any("Mover arquivos de cÃ³digo Python" in m["descricao"] for m in proposta["movimentacoes"])

def test_sem_problemas_gera_justificativa_padrao():
    """Testa se uma justificativa padrÃ£o Ã© gerada quando nenhum problema Ã© encontrado."""
    analise_sem_problemas = {"problemas": []}
    gerador = GeradorProposta("DEVELOPMENT", analise_sem_problemas)
    proposta = gerador.gerar()

    assert any("melhora a manutenibilidade" in s for s in proposta["justificativa"])

# tests/unit/test_classificador_projeto.py

import pytest
from core.classificador_projeto import ClassificadorProjeto

@pytest.fixture
def mock_analises():
    """Provides a factory for creating mock analysis dictionaries."""
    def _create_mocks(estrutura, stack):
        return {
            "estrutura": {
                "diretorios_principais": estrutura.get("dirs", []),
                "tipos_arquivo": estrutura.get("tipos", {}),
                "arquivos_raiz": estrutura.get("raiz", [])
            },
            "stack": {
                "linguagens": stack.get("langs", []),
                "frameworks": stack.get("frameworks", [])
            }
        }
    return _create_mocks

def test_classificar_como_development(mock_analises):
    """Testa a classificaÃ§Ã£o de um projeto claramente de desenvolvimento."""
    analises = mock_analises(
        estrutura={"dirs": ["src", "tests"], "raiz": ["requirements.txt"]},
        stack={"langs": ["Python", "TypeScript"], "frameworks": ["FastAPI", "React"]}
    )
    classificador = ClassificadorProjeto(analises["estrutura"], analises["stack"])
    assert classificador.classificar() == "DEVELOPMENT"

def test_classificar_como_planning(mock_analises):
    """Testa a classificaÃ§Ã£o de um projeto claramente de planejamento."""
    analises = mock_analises(
        estrutura={"dirs": ["00-PLANEJAMENTO", "docs"], "tipos": {".md": 25}},
        stack={"langs": [], "frameworks": []}
    )
    classificador = ClassificadorProjeto(analises["estrutura"], analises["stack"])
    assert classificador.classificar() == "PLANNING"

def test_classificar_como_hybrid(mock_analises):
    """Testa a classificaÃ§Ã£o de um projeto hÃ­brido."""
    analises = mock_analises(
        estrutura={"dirs": ["00-PLANEJAMENTO", "src"], "tipos": {".md": 15}},
        stack={"langs": ["Python"], "frameworks": ["Django"]}
    )
    classificador = ClassificadorProjeto(analises["estrutura"], analises["stack"])
    assert classificador.classificar() == "HYBRID"

def test_classificar_projeto_pequeno_ou_vazio(mock_analises):
    """Testa a classificaÃ§Ã£o de um projeto com poucos sinais."""
    analises = mock_analises(
        estrutura={"dirs": [], "tipos": {".md": 1}},
        stack={"langs": [], "frameworks": []}
    )
    classificador = ClassificadorProjeto(analises["estrutura"], analises["stack"])
    # Deve dar HYBRID como fallback, pois as pontuaÃ§Ãµes serÃ£o baixas
    assert classificador.classificar() == "HYBRID"

def test_scores_calculation(mock_analises):
    """Testa o cÃ¡lculo de scores intermediÃ¡rios."""
    analises = mock_analises(
        estrutura={"dirs": ["src", "00-PLANEJAMENTO"], "tipos": {".md": 5}},
        stack={"langs": ["Python"], "frameworks": []}
    )
    classificador = ClassificadorProjeto(analises["estrutura"], analises["stack"])
    classificador._calcular_scores()
    
    assert classificador.scores["DEVELOPMENT"] > 0
    assert classificador.scores["PLANNING"] > 0
    # DEVELOPMENT score should be 2 (langs) + 5 (src) = 7
    # PLANNING score should be 5 (dir) + 5 (md files) = 10
    assert classificador.scores["DEVELOPMENT"] == 7
    assert classificador.scores["PLANNING"] == 10

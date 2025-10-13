import pytest
from pathlib import Path
import sys
from unittest.mock import patch, MagicMock

# Adicionar o caminho do src ao sys.path para importar o módulo
sys.path.insert(0, str(Path(__file__).parent.parent.parent / 'src'))

from core.analisador_projeto import AnalisadorProjeto

@pytest.fixture
def mock_search_engine():
    """Fixture para mockar o SemanticSearchEngine."""
    with patch('core.analisador_projeto.SemanticSearchEngine') as mock_engine:
        # Simula o caso em que o search engine não está disponível
        # A maioria dos testes existentes testará o fallback para keyword matching
        instance = mock_engine.return_value
        instance.search.return_value = [] # Retorna nenhum resultado por padrão
        yield mock_engine

def test_projeto_nao_encontrado(tmp_path):
    """Testa se FileNotFoundError é levantado para um caminho inválido."""
    with pytest.raises(FileNotFoundError):
        AnalisadorProjeto(str(tmp_path / "caminho_inexistente"))

def test_detectar_linguagens(tmp_path, mock_search_engine):
    """Testa a detecção de múltiplas linguagens."""
    (tmp_path / "main.py").write_text("print('hello')")
    (tmp_path / "app.js").write_text("console.log('hello');")
    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "component.ts").write_text("const x: number = 1;")

    analisador = AnalisadorProjeto(str(tmp_path))
    # Força o analisador a usar o fallback para este teste
    analisador.search_engine = None
    resultado = analisador.analisar()
    assert "Python" in resultado["linguagens"]
    assert "JavaScript" in resultado["linguagens"]
    assert "TypeScript" in resultado["linguagens"]

def test_detectar_frameworks_fallback(tmp_path, mock_search_engine):
    """Testa a detecção de frameworks (fallback para keyword)."""
    # Python project (FastAPI)
    (tmp_path / "python_project").mkdir()
    (tmp_path / "python_project" / "main.py").write_text("from fastapi import FastAPI\napp = FastAPI()")
    (tmp_path / "python_project" / "requirements.txt").write_text("fastapi>=0.100.0\npsycopg2-binary")
    analisador_py = AnalisadorProjeto(str(tmp_path / "python_project"))
    analisador_py.search_engine = None # Força o fallback
    resultado_py = analisador_py.analisar()
    assert "FastAPI" in resultado_py["frameworks"]

    # JavaScript project (React + Express)
    (tmp_path / "js_project").mkdir()
    (tmp_path / "js_project" / "package.json").write_text('{"dependencies": {"react": "^18.0.0", "express": "^4.18.0"}}')
    analisador_js = AnalisadorProjeto(str(tmp_path / "js_project"))
    analisador_js.search_engine = None # Força o fallback
    resultado_js = analisador_js.analisar()
    assert "React" in resultado_js["frameworks"]
    assert "Express.js" in resultado_js["frameworks"]

def test_analise_semantica(tmp_path, mock_search_engine):
    """Testa a detecção de tecnologias via busca semântica."""
    # Configura o mock para retornar resultados semânticos
    mock_instance = mock_search_engine.return_value
    mock_instance.search.return_value = [
        {'metadata': {'tool': 'langchain'}, 'relevance_score': 0.9},
        {'metadata': {'tool': 'chromadb'}, 'relevance_score': 0.85}
    ]

    (tmp_path / "requirements.txt").write_text("some-rag-package==1.0")
    analisador = AnalisadorProjeto(str(tmp_path))
    
    resultado = analisador.analisar()

    # Verifica se a busca semântica foi chamada
    mock_instance.search.assert_called()
    assert "LangChain" in resultado["frameworks"]
    assert "ChromaDB" in resultado["databases"]


def test_classificar_tipo(tmp_path, mock_search_engine):
    """Testa a classificação do tipo de projeto."""
    # RAG System
    (tmp_path / "rag_project").mkdir()
    (tmp_path / "rag_project" / "requirements.txt").write_text("langchain==0.1.0\nchromadb==0.4.0")
    analisador_rag = AnalisadorProjeto(str(tmp_path / "rag_project"))
    analisador_rag.search_engine = None # Força o fallback
    resultado_rag = analisador_rag.analisar()
    assert resultado_rag["tipo_projeto"] == "RAG System"


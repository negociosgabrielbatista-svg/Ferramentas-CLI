# tests/unit/test_dis_integration.py

import pytest
import sqlite3
from pathlib import Path

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "src" / "doc_intelligence"))

from dis_integration import DocIntelligenceLayer

@pytest.fixture
def intel_layer(tmp_path):
    """
    Cria uma instância de DocIntelligenceLayer com teardown automático.

    Este fixture garante que todas as conexões SQLite sejam fechadas corretamente,
    eliminando ResourceWarnings.
    """
    # Setup: criar DB
    db_path = tmp_path / "test_documentation.db"
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Criar tabelas
    cursor.execute("""
        CREATE TABLE documentation_sources (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tool_name TEXT NOT NULL
        );
    """)
    cursor.execute("""
        CREATE TABLE documentation_content (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source_id INTEGER,
            title TEXT,
            content_type TEXT,
            cleaned_content TEXT,
            importance_score INTEGER,
            FOREIGN KEY (source_id) REFERENCES documentation_sources(id)
        );
    """)

    # Inserir dados de exemplo
    cursor.execute("INSERT INTO documentation_sources (tool_name) VALUES (?)", ("langchain",))
    cursor.execute("INSERT INTO documentation_sources (tool_name) VALUES (?)", ("chromadb",))
    cursor.execute("INSERT INTO documentation_sources (tool_name) VALUES (?)", ("pandas",))
    conn.commit()

    langchain_id = cursor.execute("SELECT id FROM documentation_sources WHERE tool_name = 'langchain'").fetchone()[0]
    chromadb_id = cursor.execute("SELECT id FROM documentation_sources WHERE tool_name = 'chromadb'").fetchone()[0]
    pandas_id = cursor.execute("SELECT id FROM documentation_sources WHERE tool_name = 'pandas'").fetchone()[0]

    cursor.execute("""
        INSERT INTO documentation_content (source_id, title, content_type, cleaned_content, importance_score) VALUES
        (?, 'LangChain Concepts', 'concept', 'Conteudo sobre chains e agents', 10),
        (?, 'LangChain How-To', 'howto', 'Como usar LangChain', 8),
        (?, 'ChromaDB Overview', 'concept', 'Introducao ao ChromaDB', 9),
        (?, 'ChromaDB API', 'api_reference', 'Referencia da API do ChromaDB', 7),
        (?, 'Pandas DataFrames', 'concept', 'Manipulacao de dados com Pandas', 6),
        (?, 'LangChain Advanced', 'concept', 'Topico avancado de LangChain', 11)
    """, (langchain_id, langchain_id, chromadb_id, chromadb_id, pandas_id, langchain_id))
    conn.commit()
    conn.close()  # Fechar conexão de setup

    # Criar instância de DocIntelligenceLayer
    intel = DocIntelligenceLayer(str(db_path))

    yield intel

    # Teardown: fechar todas as conexões abertas
    if hasattr(intel, 'conn') and intel.conn:
        try:
            intel.conn.close()
        except Exception:
            pass  # Ignorar erros de cleanup

@pytest.fixture
def mock_dis_db(tmp_path):
    """Cria um banco de dados SQLite temporÃ¡rio para testes do DIS."""
    db_path = tmp_path / "test_documentation.db"
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Criar tabelas
    cursor.execute("""
        CREATE TABLE documentation_sources (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tool_name TEXT NOT NULL
        );
    """)
    cursor.execute("""
        CREATE TABLE documentation_content (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source_id INTEGER,
            title TEXT,
            content_type TEXT,
            cleaned_content TEXT,
            importance_score INTEGER,
            FOREIGN KEY (source_id) REFERENCES documentation_sources(id)
        );
    """)

    # Inserir dados de exemplo
    cursor.execute("INSERT INTO documentation_sources (tool_name) VALUES (?)", ("langchain",))
    cursor.execute("INSERT INTO documentation_sources (tool_name) VALUES (?)", ("chromadb",))
    cursor.execute("INSERT INTO documentation_sources (tool_name) VALUES (?)", ("pandas",))
    conn.commit()

    langchain_id = cursor.execute("SELECT id FROM documentation_sources WHERE tool_name = 'langchain'").fetchone()[0]
    chromadb_id = cursor.execute("SELECT id FROM documentation_sources WHERE tool_name = 'chromadb'").fetchone()[0]
    pandas_id = cursor.execute("SELECT id FROM documentation_sources WHERE tool_name = 'pandas'").fetchone()[0]

    cursor.execute("""
        INSERT INTO documentation_content (source_id, title, content_type, cleaned_content, importance_score) VALUES
        (?, 'LangChain Concepts', 'concept', 'Conteudo sobre chains e agents', 10),
        (?, 'LangChain How-To', 'howto', 'Como usar LangChain', 8),
        (?, 'ChromaDB Overview', 'concept', 'Introducao ao ChromaDB', 9),
        (?, 'ChromaDB API', 'api_reference', 'Referencia da API do ChromaDB', 7),
        (?, 'Pandas DataFrames', 'concept', 'Manipulacao de dados com Pandas', 6),
        (?, 'LangChain Advanced', 'concept', 'Topico avancado de LangChain', 11)
    """, (langchain_id, langchain_id, chromadb_id, chromadb_id, pandas_id, langchain_id))
    conn.commit()
    # conn.close() # This line was removed from the original, but it should be in a yield/finally
    yield db_path # Yield the db_path
    conn.close() # Close the connection after tests are done

def test_init_valid_path(mock_dis_db):
    """Testa a inicializaÃ§Ã£o com um caminho de DB vÃ¡lido."""
    intel = DocIntelligenceLayer(str(mock_dis_db))
    assert intel.db_path == mock_dis_db

def test_init_invalid_path():
    """Testa a inicializaÃ§Ã£o com um caminho de DB invÃ¡lido."""
    with pytest.raises(FileNotFoundError):
        DocIntelligenceLayer("non_existent_db.db")

def test_connect_and_close(mock_dis_db):
    """Testa a conexÃ£o e o fechamento do DB."""
    intel = DocIntelligenceLayer(str(mock_dis_db))
    intel.connect()
    assert intel.conn is not None
    intel.close()
    assert intel.conn is None

def test_get_phase_context_all_defaults(intel_layer):
    """Testa a recuperaÃ§Ã£o de contexto com parÃ¢metros padrÃ£o."""
    context = intel_layer.get_phase_context("general_dev")
    assert len(context["content"]) == 5 # Limite padrÃ£o
    assert context["content"][0]["title"] == "LangChain Advanced" # Ordenado por score

def test_get_phase_context_filter_tools(intel_layer):
    """Testa a recuperaÃ§Ã£o de contexto filtrando por ferramentas."""
    context = intel_layer.get_phase_context("langchain_dev", tools=["langchain"])
    assert len(context["content"]) == 3
    for item in context["content"]:
        assert item["tool_name"] == "langchain"

def test_get_phase_context_filter_types(intel_layer):
    """Testa a recuperaÃ§Ã£o de contexto filtrando por tipos de conteÃºdo."""
    context = intel_layer.get_phase_context("concept_review", include_types=["concept"])
    assert len(context["content"]) == 4
    for item in context["content"]:
        assert item["content_type"] == "concept"

def test_get_phase_context_filter_tools_and_types(intel_layer):
    """Testa a recuperaÃ§Ã£o de contexto filtrando por ferramentas e tipos."""
    context = intel_layer.get_phase_context("langchain_concepts", tools=["langchain"], include_types=["concept"], max_results=1)
    assert len(context["content"]) == 1
    assert context["content"][0]["tool_name"] == "langchain"
    assert context["content"][0]["content_type"] == "concept"
    assert context["content"][0]["title"] == "LangChain Advanced"

def test_get_stats(intel_layer):
    """Testa a recuperaÃ§Ã£o de estatÃ­sticas do DB."""
    stats = intel_layer.get_stats()
    assert stats["total_sources"] == 3
    assert stats["total_documents"] == 6
    assert stats["documents_per_tool"]["langchain"] == 3
    assert stats["documents_per_tool"]["chromadb"] == 2
    assert stats["documents_per_tool"]["pandas"] == 1

def test_list_tools(intel_layer):
    """Testa a listagem de ferramentas."""
    tools = intel_layer.list_tools()
    assert sorted(tools) == sorted(["langchain", "chromadb", "pandas"])

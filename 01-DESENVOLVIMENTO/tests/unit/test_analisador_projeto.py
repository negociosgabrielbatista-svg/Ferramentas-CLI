import pytest
from pathlib import Path
import sys

# Adicionar o caminho do src ao sys.path para importar o módulo
sys.path.insert(0, str(Path(__file__).parent.parent.parent / 'src'))

from core.analisador_projeto import AnalisadorProjeto

def test_projeto_nao_encontrado(tmp_path):
    """Testa se FileNotFoundError é levantado para um caminho inválido."""
    with pytest.raises(FileNotFoundError):
        AnalisadorProjeto(str(tmp_path / "caminho_inexistente"))

def test_detectar_linguagens(tmp_path):
    """Testa a detecção de múltiplas linguagens."""
    (tmp_path / "main.py").write_text("print('hello')")
    (tmp_path / "app.js").write_text("console.log('hello');")
    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "component.ts").write_text("const x: number = 1;")

    analisador = AnalisadorProjeto(str(tmp_path))
    resultado = analisador.analisar()
    assert "Python" in resultado["linguagens"]
    assert "JavaScript" in resultado["linguagens"]
    assert "TypeScript" in resultado["linguagens"]

def test_detectar_frameworks(tmp_path):
    """Testa a detecção de frameworks Python e JS."""
    # Python project (FastAPI)
    (tmp_path / "python_project").mkdir()
    (tmp_path / "python_project" / "main.py").write_text("from fastapi import FastAPI\napp = FastAPI()")
    (tmp_path / "python_project" / "requirements.txt").write_text("fastapi>=0.100.0\npsycopg2-binary")
    analisador_py = AnalisadorProjeto(str(tmp_path / "python_project"))
    resultado_py = analisador_py.analisar()
    assert "FastAPI" in resultado_py["frameworks"]

    # JavaScript project (React + Express)
    (tmp_path / "js_project").mkdir()
    (tmp_path / "js_project" / "package.json").write_text('{"dependencies": {"react": "^18.0.0", "express": "^4.18.0"}}')
    analisador_js = AnalisadorProjeto(str(tmp_path / "js_project"))
    resultado_js = analisador_js.analisar()
    assert "React" in resultado_js["frameworks"]
    assert "Express.js" in resultado_js["frameworks"]

def test_detectar_databases(tmp_path):
    """Testa a detecção de bancos de dados."""
    # Python project (PostgreSQL + SQLite)
    (tmp_path / "python_db_project").mkdir()
    (tmp_path / "python_db_project" / "requirements.txt").write_text("psycopg2-binary")
    (tmp_path / "python_db_project" / ".env").write_text("DATABASE_URL=postgresql://user:pass@host/db")
    (tmp_path / "python_db_project" / "data.db").touch()
    analisador_py = AnalisadorProjeto(str(tmp_path / "python_db_project"))
    resultado_py = analisador_py.analisar()
    assert "PostgreSQL" in resultado_py["databases"]
    assert "SQLite" in resultado_py["databases"]

    # RAG project (ChromaDB)
    (tmp_path / "rag_db_project").mkdir()
    (tmp_path / "rag_db_project" / "requirements.txt").write_text("chromadb==0.4.0")
    analisador_rag = AnalisadorProjeto(str(tmp_path / "rag_db_project"))
    resultado_rag = analisador_rag.analisar()
    assert "ChromaDB" in resultado_rag["databases"]

def test_classificar_tipo(tmp_path):
    """Testa a classificação do tipo de projeto."""
    # RAG System
    (tmp_path / "rag_project").mkdir()
    (tmp_path / "rag_project" / "app.py").write_text("import langchain, chromadb")
    (tmp_path / "rag_project" / "requirements.txt").write_text("langchain==0.1.0\nchromadb==0.4.0")
    (tmp_path / "rag_project" / "data").mkdir() # Adicionado: cria o diretório 'data'
    (tmp_path / "rag_project" / "data" / "docs.db").touch()
    analisador_rag = AnalisadorProjeto(str(tmp_path / "rag_project"))
    resultado_rag = analisador_rag.analisar()
    assert resultado_rag["tipo_projeto"] == "RAG System"

    # Full-Stack (Python + JS)
    (tmp_path / "fullstack_project").mkdir()
    (tmp_path / "fullstack_project" / "backend").mkdir()
    (tmp_path / "fullstack_project" / "backend" / "main.py").write_text("from fastapi import FastAPI")
    (tmp_path / "fullstack_project" / "backend" / "requirements.txt").write_text("fastapi")
    (tmp_path / "fullstack_project" / "frontend").mkdir()
    (tmp_path / "fullstack_project" / "frontend" / "package.json").write_text('{"dependencies": {"react": "^18.0.0"}}')
    analisador_fs = AnalisadorProjeto(str(tmp_path / "fullstack_project"))
    resultado_fs = analisador_fs.analisar()
    assert resultado_fs["tipo_projeto"] == "Full-Stack"

    # Data Pipeline
    (tmp_path / "data_pipeline_project").mkdir()
    (tmp_path / "data_pipeline_project" / "pipeline.py").write_text("import pandas")
    (tmp_path / "data_pipeline_project" / "requirements.txt").write_text("pandas")
    analisador_dp = AnalisadorProjeto(str(tmp_path / "data_pipeline_project"))
    resultado_dp = analisador_dp.analisar()
    assert resultado_dp["tipo_projeto"] == "Data Pipeline"

    # Geral
    (tmp_path / "general_project").mkdir()
    (tmp_path / "general_project" / "script.sh").write_text("echo hello")
    analisador_general = AnalisadorProjeto(str(tmp_path / "general_project"))
    resultado_general = analisador_general.analisar()
    assert resultado_general["tipo_projeto"] == "Geral"

def test_avaliar_complexidade(tmp_path):
    """Testa a avaliação de complexidade."""
    # Simples
    (tmp_path / "simple_project").mkdir()
    (tmp_path / "simple_project" / "main.py").write_text("print(1)")
    analisador_simples = AnalisadorProjeto(str(tmp_path / "simple_project"))
    resultado_simples = analisador_simples.analisar()
    assert resultado_simples["complexidade"] == "Simples"

    # Medio
    (tmp_path / "medium_project").mkdir()
    (tmp_path / "medium_project" / "requirements.txt").write_text("fastapi\npandas")
    (tmp_path / "medium_project" / "db.py").write_text("import sqlite3")
    analisador_medio = AnalisadorProjeto(str(tmp_path / "medium_project"))
    resultado_medio = analisador_medio.analisar()
    assert resultado_medio["complexidade"] == "Medio"

    # Complexo
    (tmp_path / "complex_project").mkdir()
    (tmp_path / "complex_project" / "package.json").write_text('{"dependencies": {"react": "^18.0.0"}}')
    (tmp_path / "complex_project" / "main.ts").touch()
    (tmp_path / "complex_project" / "backend").mkdir()
    (tmp_path / "complex_project" / "backend" / "api.py").write_text("from flask import Flask")
    analisador_complexo = AnalisadorProjeto(str(tmp_path / "complex_project"))
    resultado_complexo = analisador_complexo.analisar()
    assert resultado_complexo["complexidade"] == "Complexo"


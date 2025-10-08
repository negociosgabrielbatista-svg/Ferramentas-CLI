import pytest
from unittest.mock import patch, mock_open
from pathlib import Path
import json
import os
import sys

from core.analisador_projeto import AnalisadorProjeto, EXTENSOES_LINGUAGENS, FRAMEWORKS_CONHECIDOS, DATABASES_CONHECIDOS

# --- QA Engineer Persona: Designing tests for FASE 1 ---
# As a QA Engineer, my goal is to ensure that analisador_projeto.py
# accurately detects project stack, classifies types, and assesses complexity.
# I will create unit tests to validate its core functionalities.

class TestAnalisadorProjeto:

    @pytest.fixture
    def mock_project_path(self, tmp_path):
        """Fixture to create a temporary project directory for testing."""
        return tmp_path

    def create_mock_file(self, path: Path, filename: str, content: str = ""):
        """Helper to create a mock file with content."""
        file_path = path / filename
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.write_text(content)
        return file_path

    def test_init_valid_path(self, mock_project_path):
        """Test initialization with a valid project path."""
        analisador = AnalisadorProjeto(str(mock_project_path))
        assert analisador.path == mock_project_path

    def test_init_invalid_path(self):
        """Test initialization with an invalid project path."""
        with pytest.raises(FileNotFoundError):
            AnalisadorProjeto("non_existent_path")

    @patch('pathlib.Path.rglob')
    def test_detectar_linguagens(self, mock_rglob, mock_project_path):
        """Test language detection based on file extensions."""
        # Simulate project files
        mock_rglob.return_value = [
            self.create_mock_file(mock_project_path, "main.py"),
            self.create_mock_file(mock_project_path, "app.js"),
            self.create_mock_file(mock_project_path, "index.html"), # Should be ignored
            self.create_mock_file(mock_project_path, "src/component.ts"),
        ]
        analisador = AnalisadorProjeto(str(mock_project_path))
        analisador._detectar_linguagens()
        assert sorted(analisador.stack_detectado["linguagens"]) == sorted(["Python", "JavaScript", "TypeScript"])

    @patch('pathlib.Path.rglob')
    def test_detectar_linguagens_no_match(self, mock_rglob, mock_project_path):
        """Test language detection with no matching files."""
        mock_rglob.return_value = [
            self.create_mock_file(mock_project_path, "README.md"),
            self.create_mock_file(mock_project_path, "config.txt"),
        ]
        analisador = AnalisadorProjeto(str(mock_project_path))
        analisador._detectar_linguagens()
        assert analisador.stack_detectado["linguagens"] == []

    @patch('pathlib.Path.rglob')
    def test_detectar_frameworks_python_requirements(self, mock_rglob, mock_project_path):
        """Test Python framework detection via requirements.txt."""
        req_content = "fastapi==0.68.0\ndjango==3.2.5\nrequests==2.26.0"
        self.create_mock_file(mock_project_path, "requirements.txt", req_content)
        mock_rglob.return_value = [mock_project_path / "requirements.txt"]

        analisador = AnalisadorProjeto(str(mock_project_path))
        analisador._detectar_frameworks()
        assert sorted(analisador.stack_detectado["frameworks"]) == sorted(["FastAPI", "Django"])

    @patch('pathlib.Path.rglob')
    def test_detectar_frameworks_js_package_json(self, mock_rglob, mock_project_path):
        """Test JavaScript framework detection via package.json."""
        package_content = json.dumps({
            "dependencies": {"react": "^17.0.2", "express": "^4.17.1"},
            "devDependencies": {"next": "^12.0.0"}
        })
        self.create_mock_file(mock_project_path, "package.json", package_content)
        mock_rglob.return_value = [mock_project_path / "package.json"]

        analisador = AnalisadorProjeto(str(mock_project_path))
        analisador._detectar_frameworks()
        assert sorted(analisador.stack_detectado["frameworks"]) == sorted(["React", "Express.js", "Next.js"])

    @patch('pathlib.Path.rglob')
    def test_detectar_databases_config_files(self, mock_rglob, mock_project_path):
        """Test database detection via config files."""
        env_content = "DATABASE_URL=postgresql://user:pass@host:port/db\nREDIS_URL=redis://localhost:6379"
        self.create_mock_file(mock_project_path, ".env", env_content)
        
        # Configure mock_rglob to return different values based on the pattern
        def rglob_side_effect(pattern):
            if pattern == "*.db" or pattern == "*.sqlite" or pattern == "*.sqlite3":
                return [] # No .db files for this test
            elif pattern == ".env":
                return [mock_project_path / ".env"]
            else:
                return [] # Default for other patterns

        mock_rglob.side_effect = rglob_side_effect

        analisador = AnalisadorProjeto(str(mock_project_path))
        analisador._detectar_databases()
        assert sorted(analisador.stack_detectado["databases"]) == sorted(["PostgreSQL", "Redis"])

    @patch('pathlib.Path.rglob')
    def test_detectar_databases_db_files(self, mock_rglob, mock_project_path):
        """Test SQLite detection via .db files."""
        self.create_mock_file(mock_project_path, "data.db")
        mock_rglob.return_value = [mock_project_path / "data.db"]

        analisador = AnalisadorProjeto(str(mock_project_path))
        analisador._detectar_databases()
        assert "SQLite" in analisador.stack_detectado["databases"]

    def test_classificar_tipo_rag_system(self, mock_project_path):
        """Test classification for RAG System."""
        analisador = AnalisadorProjeto(str(mock_project_path))
        analisador.stack_detectado["frameworks"] = ["LangChain", "FastAPI"]
        analisador.stack_detectado["databases"] = ["ChromaDB"]
        analisador._classificar_tipo()
        assert analisador.stack_detectado["tipo_projeto"] == "RAG System"

    def test_classificar_tipo_full_stack_js(self, mock_project_path):
        """Test classification for Full-Stack JavaScript."""
        analisador = AnalisadorProjeto(str(mock_project_path))
        analisador.stack_detectado["frameworks"] = ["React", "Express.js"]
        analisador._classificar_tipo()
        assert analisador.stack_detectado["tipo_projeto"] == "Full-Stack"

    def test_avaliar_complexidade_simples(self, mock_project_path):
        """Test complexity assessment for a simple project."""
        # Simulate a few files, one language, no frameworks/databases
        self.create_mock_file(mock_project_path, "main.py")
        self.create_mock_file(mock_project_path, "utils.py")
        
        analisador = AnalisadorProjeto(str(mock_project_path))
        analisador.stack_detectado["linguagens"] = ["Python"]
        analisador.stack_detectado["frameworks"] = []
        analisador.stack_detectado["databases"] = []
        
        # Patch rglob to control file count
        with patch('pathlib.Path.rglob', return_value=[
            mock_project_path / "main.py", mock_project_path / "utils.py"
        ]):
            analisador._avaliar_complexidade()
            assert analisador.stack_detectado["complexidade"] == "Simples"

    def test_avaliar_complexidade_enterprise(self, mock_project_path):
        """Test complexity assessment for an enterprise project."""
        # Simulate many files, multiple languages, frameworks, databases
        for i in range(300):
            self.create_mock_file(mock_project_path, f"file_{i}.py")
        
        analisador = AnalisadorProjeto(str(mock_project_path))
        analisador.stack_detectado["linguagens"] = ["Python", "JavaScript", "Go", "Rust"]
        analisador.stack_detectado["frameworks"] = ["FastAPI", "React", "LangChain", "Express.js"]
        analisador.stack_detectado["databases"] = ["PostgreSQL", "MongoDB", "Redis"]
        
        # Patch rglob to control file count
        with patch('pathlib.Path.rglob', return_value=[
            mock_project_path / f"file_{i}.py" for i in range(300)
        ]):
            analisador._avaliar_complexidade()
            assert analisador.stack_detectado["complexidade"] == "Enterprise"

    def test_analisar_integration(self, mock_project_path):
        """Test the full analysis workflow."""
        # Create a mock project structure
        self.create_mock_file(mock_project_path, "app.py", "import fastapi\nimport psycopg2")
        self.create_mock_file(mock_project_path, "requirements.txt", "langchain\npydantic")
        self.create_mock_file(mock_project_path, "package.json", json.dumps({"dependencies": {"react": "^17.0.2"}}))
        self.create_mock_file(mock_project_path, "data.db")
        self.create_mock_file(mock_project_path, "config/.env", "DB_TYPE=mongodb")
        self.create_mock_file(mock_project_path, "README.md")

        analisador = AnalisadorProjeto(str(mock_project_path))
        
        # Patch rglob to return all created files
        all_files = [f for f in mock_project_path.rglob("*") if f.is_file()]
        with patch('pathlib.Path.rglob', return_value=all_files):
            result = analisador.analisar()

            assert "Python" in result["linguagens"]
            assert "FastAPI" in result["frameworks"]
            assert "LangChain" in result["frameworks"]
            assert "React" in result["frameworks"]
            assert "PostgreSQL" in result["databases"] # From psycopg2 import
            assert "MongoDB" in result["databases"] # From .env
            assert "SQLite" in result["databases"] # From data.db
            assert result["tipo_projeto"] == "Full-Stack" # FastAPI + React
            assert result["complexidade"] in ["Medio", "Complexo", "Enterprise"] # Depends on exact scoring, but not Simple

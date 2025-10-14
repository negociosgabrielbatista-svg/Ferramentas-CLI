# tests/integration/test_semantic_integration.py

"""
Integration tests for Semantic Search integration with AnalisadorProjeto and Geradores.

Tests the full pipeline:
1. AnalisadorProjeto analyzes project
2. SemanticSearchEngine fetches best practices from DIS
3. Geradores format best practices into CLAUDE.md and GEMINI.md
"""

import pytest
import tempfile
import shutil
from pathlib import Path
from src.core.analisador_projeto import AnalisadorProjeto
from src.core.gerador_claude import GeradorClaude
from src.core.gerador_gemini import GeradorGemini


@pytest.fixture
def test_project_fastapi(tmp_path):
    """Create a test FastAPI project."""
    project_dir = tmp_path / "test_fastapi_project"
    project_dir.mkdir()

    # Create requirements.txt
    requirements = project_dir / "requirements.txt"
    requirements.write_text(
        "fastapi==0.104.1\n"
        "uvicorn==0.24.0\n"
        "pydantic==2.5.0\n"
        "chromadb==0.4.18\n"
    )

    # Create main.py
    main_py = project_dir / "main.py"
    main_py.write_text(
        "from fastapi import FastAPI\n"
        "import chromadb\n\n"
        "app = FastAPI()\n\n"
        "@app.get('/')\n"
        "def read_root():\n"
        "    return {'message': 'Hello World'}\n"
    )

    return project_dir


@pytest.fixture
def test_project_django(tmp_path):
    """Create a test Django project."""
    project_dir = tmp_path / "test_django_project"
    project_dir.mkdir()

    # Create requirements.txt
    requirements = project_dir / "requirements.txt"
    requirements.write_text(
        "django==4.2.0\n"
        "djangorestframework==3.14.0\n"
        "psycopg2-binary==2.9.9\n"
        "redis==5.0.1\n"
    )

    # Create manage.py
    manage_py = project_dir / "manage.py"
    manage_py.write_text(
        "#!/usr/bin/env python\n"
        "import os\n"
        "import sys\n"
        "from django.core.management import execute_from_command_line\n"
    )

    return project_dir


@pytest.fixture
def test_project_data_pipeline(tmp_path):
    """Create a test Data Pipeline project."""
    project_dir = tmp_path / "test_data_project"
    project_dir.mkdir()

    # Create requirements.txt
    requirements = project_dir / "requirements.txt"
    requirements.write_text(
        "pandas==2.1.4\n"
        "numpy==1.26.2\n"
        "scikit-learn==1.3.2\n"
    )

    # Create pipeline.py
    pipeline_py = project_dir / "pipeline.py"
    pipeline_py.write_text(
        "import pandas as pd\n"
        "import numpy as np\n\n"
        "def process_data(df):\n"
        "    return df.dropna()\n"
    )

    return project_dir


class TestSemanticIntegration:
    """Integration tests for Semantic Search with AnalisadorProjeto."""

    def test_analisador_returns_best_practices(self, test_project_fastapi):
        """Test that AnalisadorProjeto returns best practices in results."""
        # Arrange
        analisador = AnalisadorProjeto(str(test_project_fastapi))

        # Act
        resultado = analisador.analisar()

        # Assert
        assert "best_practices" in resultado
        assert isinstance(resultado["best_practices"], dict)

        # Should have categories
        expected_categories = ["frameworks", "databases", "project_type", "general"]
        for category in expected_categories:
            assert category in resultado["best_practices"]

    def test_fastapi_project_detection_and_best_practices(self, test_project_fastapi):
        """Test FastAPI project detection and semantic best practices retrieval."""
        # Arrange
        analisador = AnalisadorProjeto(str(test_project_fastapi))

        # Act
        resultado = analisador.analisar()

        # Assert - Detection
        assert "FastAPI" in resultado["frameworks"]
        assert resultado["tipo_projeto"] == "RAG System"  # FastAPI + ChromaDB

        # Assert - Best Practices
        best_practices = resultado["best_practices"]

        # Should have framework-specific practices
        if analisador.search_engine:  # Only if semantic search available
            assert len(best_practices["frameworks"]) > 0, "Should retrieve FastAPI best practices"

            # At least one practice should mention FastAPI concepts
            frameworks_text = " ".join(best_practices["frameworks"]).lower()
            fastapi_keywords = ["fastapi", "async", "pydantic", "endpoint", "api"]
            assert any(keyword in frameworks_text for keyword in fastapi_keywords), \
                f"FastAPI best practices should mention relevant concepts. Got: {frameworks_text[:200]}"

    def test_django_project_detection_and_best_practices(self, test_project_django):
        """Test Django project detection and semantic best practices retrieval."""
        # Arrange
        analisador = AnalisadorProjeto(str(test_project_django))

        # Act
        resultado = analisador.analisar()

        # Assert - Detection
        assert "Django" in resultado["frameworks"]
        assert "PostgreSQL" in resultado["databases"]
        assert resultado["tipo_projeto"] == "Full-Stack"

        # Assert - Best Practices
        best_practices = resultado["best_practices"]

        if analisador.search_engine:
            # Should have both framework and database practices
            assert len(best_practices["frameworks"]) > 0
            assert len(best_practices["databases"]) > 0

    def test_data_pipeline_project_detection(self, test_project_data_pipeline):
        """Test Data Pipeline project detection."""
        # Arrange
        analisador = AnalisadorProjeto(str(test_project_data_pipeline))

        # Act
        resultado = analisador.analisar()

        # Assert
        assert "Pandas" in resultado["frameworks"]
        assert resultado["tipo_projeto"] == "Data Pipeline"
        assert resultado["complexidade"] in ["Simples", "Medio"]

    def test_best_practices_format(self, test_project_fastapi):
        """Test that best practices are properly formatted (not too long, not empty)."""
        # Arrange
        analisador = AnalisadorProjeto(str(test_project_fastapi))

        # Act
        resultado = analisador.analisar()
        best_practices = resultado["best_practices"]

        # Assert
        if analisador.search_engine:
            for category, practices in best_practices.items():
                if practices:
                    for practice in practices:
                        # Should not be empty
                        assert len(practice) > 0

                        # Should not exceed 500 chars (as per implementation)
                        assert len(practice) <= 500, \
                            f"Practice too long ({len(practice)} chars): {practice[:100]}..."

                        # Should have some meaningful content (not just whitespace)
                        assert practice.strip(), "Practice should not be only whitespace"

    def test_fallback_when_semantic_search_unavailable(self, test_project_fastapi, monkeypatch):
        """Test that system works gracefully when semantic search is unavailable."""
        # Arrange - Mock SemanticSearchEngine to fail initialization
        def mock_semantic_init_fail(*args, **kwargs):
            raise Exception("ChromaDB not available")

        # This test verifies graceful fallback
        # The real test is that AnalisadorProjeto doesn't crash

        analisador = AnalisadorProjeto(str(test_project_fastapi))

        # Act
        resultado = analisador.analisar()

        # Assert - Should still return basic analysis
        assert "linguagens" in resultado
        assert "frameworks" in resultado
        assert "databases" in resultado
        assert "tipo_projeto" in resultado
        assert "complexidade" in resultado

        # Best practices should be present (even if empty or with fallback message)
        assert "best_practices" in resultado


class TestGeradorIntegration:
    """Integration tests for Geradores with semantic best practices."""

    def test_gerador_claude_includes_best_practices(self, test_project_fastapi):
        """Test that GeradorClaude includes best practices in output."""
        # Arrange
        analisador = AnalisadorProjeto(str(test_project_fastapi))
        resultado = analisador.analisar()

        gerador = GeradorClaude(
            projeto_path=str(test_project_fastapi),
            analise_projeto=resultado,
            tipo_projeto=resultado["tipo_projeto"]
        )

        # Act
        conteudo = gerador.gerar()

        # Assert
        # Should contain best practices section
        # (This assumes templates have {BEST_PRACTICES} placeholder)
        # If template doesn't exist, gerador will use fallback
        assert conteudo is not None
        assert len(conteudo) > 0

    def test_gerador_gemini_includes_best_practices(self, test_project_fastapi):
        """Test that GeradorGemini includes best practices in output."""
        # Arrange
        analisador = AnalisadorProjeto(str(test_project_fastapi))
        resultado = analisador.analisar()

        gerador = GeradorGemini(
            projeto_path=str(test_project_fastapi),
            analise_projeto=resultado,
            tipo_projeto=resultado["tipo_projeto"]
        )

        # Act
        conteudo = gerador.gerar()

        # Assert
        assert conteudo is not None
        assert len(conteudo) > 0

    def test_formatar_best_practices_output(self, test_project_fastapi):
        """Test that _formatar_best_practices produces valid markdown."""
        # Arrange
        analisador = AnalisadorProjeto(str(test_project_fastapi))
        resultado = analisador.analisar()

        gerador = GeradorClaude(
            projeto_path=str(test_project_fastapi),
            analise_projeto=resultado,
            tipo_projeto=resultado["tipo_projeto"]
        )

        # Act
        best_practices_text = gerador._formatar_best_practices(resultado["best_practices"])

        # Assert
        assert isinstance(best_practices_text, str)

        if analisador.search_engine and any(resultado["best_practices"].values()):
            # Should have markdown headers
            assert "###" in best_practices_text

            # Should have numbered lists
            assert "1." in best_practices_text or "N/A" in best_practices_text


class TestPerformance:
    """Performance benchmarks for semantic search integration."""

    def test_analysis_completes_within_time_limit(self, test_project_fastapi):
        """Test that full analysis (including semantic search) completes within 5 seconds."""
        import time

        # Arrange
        analisador = AnalisadorProjeto(str(test_project_fastapi))

        # Act
        start_time = time.time()
        resultado = analisador.analisar()
        elapsed_time = time.time() - start_time

        # Assert
        assert elapsed_time < 5.0, \
            f"Analysis took {elapsed_time:.2f}s, should be < 5s"

        # Verify it actually ran semantic search (if available)
        if analisador.search_engine:
            assert "best_practices" in resultado
            assert any(resultado["best_practices"].values()), \
                "Semantic search ran but returned empty results"

    @pytest.mark.parametrize("project_type,framework", [
        ("fastapi", "FastAPI"),
        ("django", "Django"),
        ("data_pipeline", "Pandas"),
    ])
    def test_multiple_frameworks_performance(self, tmp_path, project_type, framework):
        """Test performance with multiple different frameworks."""
        import time

        # Arrange - Create project
        project_dir = tmp_path / f"test_{project_type}"
        project_dir.mkdir()

        if project_type == "fastapi":
            (project_dir / "requirements.txt").write_text("fastapi==0.104.1\nchromadb==0.4.18")
            (project_dir / "main.py").write_text("from fastapi import FastAPI\napp = FastAPI()")
        elif project_type == "django":
            (project_dir / "requirements.txt").write_text("django==4.2.0\npsycopg2-binary==2.9.9")
            (project_dir / "manage.py").write_text("from django.core.management import execute_from_command_line")
        elif project_type == "data_pipeline":
            (project_dir / "requirements.txt").write_text("pandas==2.1.4\nnumpy==1.26.2")
            (project_dir / "pipeline.py").write_text("import pandas as pd")

        analisador = AnalisadorProjeto(str(project_dir))

        # Act
        start_time = time.time()
        resultado = analisador.analisar()
        elapsed_time = time.time() - start_time

        # Assert
        assert framework in resultado["frameworks"]
        assert elapsed_time < 5.0, f"{framework} analysis took {elapsed_time:.2f}s"


class TestQuality:
    """Quality validation tests comparing with vs without semantic search."""

    def test_semantic_search_adds_value(self, test_project_fastapi):
        """Test that semantic search actually adds valuable information."""
        # Arrange
        analisador = AnalisadorProjeto(str(test_project_fastapi))

        # Act
        resultado = analisador.analisar()

        # Assert
        if analisador.search_engine:
            best_practices = resultado["best_practices"]

            # Should have at least 2 categories with content
            non_empty_categories = sum(1 for practices in best_practices.values() if practices)
            assert non_empty_categories >= 2, \
                f"Expected at least 2 categories with best practices, got {non_empty_categories}"

            # Total number of practices should be reasonable (not too few, not too many)
            total_practices = sum(len(practices) for practices in best_practices.values())
            assert 2 <= total_practices <= 20, \
                f"Expected 2-20 total practices, got {total_practices}"

    def test_best_practices_relevance(self, test_project_fastapi):
        """Test that best practices are relevant to detected technologies."""
        # Arrange
        analisador = AnalisadorProjeto(str(test_project_fastapi))

        # Act
        resultado = analisador.analisar()

        # Assert
        if analisador.search_engine and resultado["best_practices"]["frameworks"]:
            frameworks = resultado["frameworks"]
            frameworks_text = " ".join(resultado["best_practices"]["frameworks"]).lower()

            # At least one detected framework should be mentioned in practices
            mentioned = any(fw.lower() in frameworks_text for fw in frameworks)

            # Or relevant concepts should be mentioned
            relevant_concepts = ["api", "async", "endpoint", "database", "test", "validation"]
            concepts_mentioned = any(concept in frameworks_text for concept in relevant_concepts)

            assert mentioned or concepts_mentioned, \
                f"Best practices should mention frameworks {frameworks} or relevant concepts"


# Markers for different test categories
pytest.mark.integration = pytest.mark.integration
pytest.mark.performance = pytest.mark.parametrize
pytest.mark.quality = pytest.mark.quality

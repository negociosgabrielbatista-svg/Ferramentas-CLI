# tests/unit/test_analisador_estrutura.py

import pytest
from pathlib import Path
from unittest.mock import patch

from core.analisador_estrutura import AnalisadorEstrutura

@pytest.fixture
def mock_project_factory(tmp_path):
    """Factory to create mock project structures for testing."""
    def _create_project(file_structure):
        for file_path, content in file_structure.items():
            path = tmp_path / file_path
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)
        return tmp_path
    return _create_project

def test_analise_projeto_vazio(mock_project_factory):
    """Testa anÃ¡lise de projeto vazio."""
    project_path = mock_project_factory({})
    analisador = AnalisadorEstrutura(str(project_path))
    resultado = analisador.executar_analise()

    assert resultado["total_arquivos"] == 0
    assert resultado["total_diretorios"] == 0
    assert "SEM_README" in [p["tipo"] for p in resultado["problemas"]]

def test_detectar_profundidade_excessiva(mock_project_factory):
    """Testa detecÃ§Ã£o de profundidade > 5."""
    project_path = mock_project_factory({
        "level1/level2/level3/level4/level5/level6/file.txt": ""
    })
    analisador = AnalisadorEstrutura(str(project_path))
    resultado = analisador.executar_analise()

    assert resultado["profundidade_maxima"] == 6
    assert any(p["tipo"] == "PROFUNDIDADE_EXCESSIVA" for p in resultado["problemas"])

def test_detectar_raiz_desorganizada(mock_project_factory):
    """Testa detecÃ§Ã£o de muitos arquivos na raiz."""
    files = {f"file_{i}.txt": "" for i in range(15)}
    files["README.md"] = ""
    project_path = mock_project_factory(files)
    analisador = AnalisadorEstrutura(str(project_path))
    resultado = analisador.executar_analise()

    assert len([f for f in project_path.iterdir() if f.is_file()]) == 16
    assert any(p["tipo"] == "RAIZ_DESORGANIZADA" for p in resultado["problemas"])

def test_sem_problemas(mock_project_factory):
    """Testa um projeto bem estruturado sem problemas."""
    project_path = mock_project_factory({
        "src/main.py": "",
        "tests/test_main.py": "",
        "README.md": "# My Project"
    })
    analisador = AnalisadorEstrutura(str(project_path))
    resultado = analisador.executar_analise()

    assert resultado["problemas"] == []
    assert resultado["total_arquivos"] == 3
    assert resultado["total_diretorios"] == 2
    assert resultado["profundidade_maxima"] == 1

def test_contar_arquivos_e_tipos(mock_project_factory):
    """Testa a contagem de arquivos e a detecÃ§Ã£o de tipos."""
    project_path = mock_project_factory({
        "src/app.py": "",
        "src/utils.py": "",
        "static/style.css": "",
        "README.md": ""
    })
    analisador = AnalisadorEstrutura(str(project_path))
    resultado = analisador.executar_analise()

    assert resultado["total_arquivos"] == 4
    assert resultado["tipos_arquivo"][".py"] == 2
    assert resultado["tipos_arquivo"][".css"] == 1
    assert resultado["tipos_arquivo"][".md"] == 1

"""
[MODULO]: Templates de Estrutura de Projetos
[OBJETIVO]: Fornece templates pré-definidos para a organização de projetos, que podem ser adaptados e aplicados.
[INPUT]: N/A
[OUTPUT]: Dicionário de templates de estrutura.
"""

from typing import Dict, List

# Dicionário de templates de estrutura de projetos
# Cada template define uma estrutura de pastas e arquivos a serem criados ou movidos.
ESTRUTURAS_TEMPLATES: Dict[str, Dict[str, List[str]]] = {
    "default_python": {
        "description": "Estrutura padrão para projetos Python com backend e testes.",
        "folders": [
            "src/core",
            "src/cli",
            "src/dis",
            "tests/unit",
            "tests/integration",
            "docs",
            "data",
        ],
        "files": [
            "README.md",
            "requirements.txt",
            "setup.py",
            "src/__init__.py",
            "tests/__init__.py",
        ]
    },
    "rag_system": {
        "description": "Estrutura para sistemas RAG (Retrieval Augmented Generation) com Python.",
        "folders": [
            "src/rag_core",
            "src/data_ingestion",
            "src/evaluation",
            "data/docs",
            "models",
            "tests/rag",
        ],
        "files": [
            "README.md",
            "requirements.txt",
            "config.py",
            "src/rag_core/__init__.py",
        ]
    },
    "full_stack_js_py": {
        "description": "Estrutura para projetos Full-Stack com backend Python e frontend JavaScript.",
        "folders": [
            "backend/src",
            "backend/tests",
            "frontend/src",
            "frontend/public",
            "docs",
        ],
        "files": [
            "README.md",
            "backend/requirements.txt",
            "backend/main.py",
            "frontend/package.json",
            "frontend/src/App.js",
        ]
    },
    "data_pipeline": {
        "description": "Estrutura para projetos de pipeline de dados.",
        "folders": [
            "src/ingestion",
            "src/processing",
            "src/storage",
            "data/raw",
            "data/processed",
            "notebooks",
            "tests/pipeline",
        ],
        "files": [
            "README.md",
            "requirements.txt",
            "config.py",
            "src/ingestion/__init__.py",
        ]
    },
}

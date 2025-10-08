# src/core/templates_estrutura.py

ESTRUTURAS_TEMPLATES = {
    "DEVELOPMENT": {
        "descricao": "Projeto de desenvolvimento de software",
        "estrutura": {
            "src/": "CÃ³digo-fonte principal",
            "tests/": "Testes automatizados",
            "docs/": "DocumentaÃ§Ã£o tÃ©cnica",
            "data/": "Dados e databases",
            "scripts/": "Scripts utilitÃ¡rios"
        },
        "arquivos_raiz": ["README.md", "requirements.txt", ".gitignore"]
    },

    "PLANNING": {
        "descricao": "Projeto de planejamento e documentaÃ§Ã£o",
        "estrutura": {
            "00-PLANEJAMENTO/": "Planos, roadmaps, PRDs",
            "01-EXECUCAO/": "Acompanhamento",
            "02-RECURSOS/": "Recursos e referÃªncias",
            "docs/": "DocumentaÃ§Ã£o geral"
        },
        "arquivos_raiz": ["README.md", "ROADMAP.md"]
    },

    "HYBRID": {
        "descricao": "Projeto hÃ­brido (mÃºltiplos aspectos)",
        "estrutura": {
            "00-PLANEJAMENTO/": "Planos e roadmaps",
            "01-DESENVOLVIMENTO/": "CÃ³digo e implementaÃ§Ã£o",
            "02-RECURSOS/": "Recursos e referÃªncias",
            "docs/": "DocumentaÃ§Ã£o geral"
        },
        "arquivos_raiz": ["README.md", "ROADMAP.md", ".gitignore"]
    }
}
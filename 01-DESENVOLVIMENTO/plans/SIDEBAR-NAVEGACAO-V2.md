# SIDEBAR DE NAVEGAÇÃO - V2.0 PROFESSIONAL

**Versão:** 2.0.0
**Data:** 2025-10-09
**Escopo:** Planejamento V2.0 Professional Edition
**Status:** PLANEJAMENTO

---

## 🎯 QUICK START V2.0

| Preciso de... | Ir para... |
|---------------|------------|
| **Visão geral V2** | [ROADMAP-V2-PROFESSIONAL.md](../../00-PLANEJAMENTO/v2/ROADMAP-V2-PROFESSIONAL.md) |
| **Executar próxima tarefa** | [MAPA-EXECUCAO-V2.md](../../00-PLANEJAMENTO/v2/MAPA-EXECUCAO-V2.md) |
| **Workflow Git** | [GIT-WORKFLOW-V2.md](../../00-PLANEJAMENTO/v2/GIT-WORKFLOW-V2.md) |
| **Template de PR** | [PULL_REQUEST_TEMPLATE.md](../../.github/PULL_REQUEST_TEMPLATE.md) |
| **Backup V1.0** | [releases/v1.0/](../../00-PLANEJAMENTO/releases/v1.0/) |

---

## 📁 ESTRUTURA COMPLETA DO PROJETO V2

```
AI_DevTools_CLI_V2/
│
├── 📂 00-PLANEJAMENTO/                         # Planejamento e Releases
│   ├── 📂 v2/                                  # ⭐ NOVO - Planejamento V2.0
│   │   ├── ROADMAP-V2-PROFESSIONAL.md          # Roadmap completo V2
│   │   ├── MAPA-EXECUCAO-V2.md                 # Checklist executável V2
│   │   └── GIT-WORKFLOW-V2.md                  # Workflow Git para V2
│   ├── 📂 releases/                            # ⭐ NOVO - Releases versionadas
│   │   └── 📂 v1.0/                            # Backup completo V1.0
│   │       ├── RELEASE-NOTES-V1.0.0.md         # Release notes V1
│   │       ├── README.md                       # README V1 (backup)
│   │       ├── CLAUDE.md                       # CLAUDE.md V1 (backup)
│   │       ├── GEMINI.md                       # GEMINI.md V1 (backup)
│   │       ├── 📂 docs/                        # Docs V1 (backup)
│   │       ├── 📂 plans/                       # Plans V1 (backup)
│   │       └── 📂 agents/                      # Agents V1 (backup)
│   ├── PLANO-MVP-V1.0-INTEGRADO-FINAL.md       # Plano MVP V1 (completo)
│   ├── ROADMAP-COMPLETO-EVOLUCAO.md            # Roadmap V1→V3
│   ├── PRD-AI-DevTools-Configurador-V2.md      # Product Requirements
│   └── ANALISE-CRITICA-VIABILIDADE-PLANO.md    # Análise de viabilidade
│
├── 📂 01-DESENVOLVIMENTO/                      # Código e Desenvolvimento
│   ├── 📂 src/                                 # Código-fonte
│   │   ├── 📂 core/                            # ✅ V1.0 - Módulos principais
│   │   │   ├── analisador_projeto.py           # Análise de projetos
│   │   │   ├── analisador_estrutura.py         # Análise de estrutura
│   │   │   ├── classificador_projeto.py        # Classificação
│   │   │   ├── gerador_proposta.py             # Geração de propostas
│   │   │   ├── executor_reorganizacao.py       # Executor
│   │   │   ├── gerador_claude.py               # Gerador CLAUDE.md
│   │   │   └── gerador_gemini.py               # Gerador GEMINI.md
│   │   ├── 📂 cli/                             # ✅ V1.0 - Interface CLI
│   │   │   ├── auto_configurador.py            # Orquestrador principal
│   │   │   ├── apresentador_proposta.py        # Apresentação visual
│   │   │   └── resilience_wrapper.py           # Wrapper de resiliência
│   │   ├── 📂 doc_intelligence/                # ✅ V1.0 - DIS Integration
│   │   │   └── dis_integration.py              # Cliente DIS
│   │   ├── 📂 mcp/                             # 🚀 V2.0 - MCP Server
│   │   │   ├── server.py                       # MCP Server (FastAPI)
│   │   │   ├── protocol.py                     # JSON-RPC handlers
│   │   │   ├── claude_client.py                # Cliente Claude
│   │   │   └── gemini_client.py                # Cliente Gemini
│   │   ├── 📂 search/                          # 🚀 V2.0 - Semantic Search
│   │   │   ├── semantic_engine.py              # Engine de busca semântica
│   │   │   ├── embeddings.py                   # Geração de embeddings
│   │   │   └── ranking.py                      # Ranking algorithm
│   │   ├── 📂 analytics/                       # 🚀 V2.0 - Analytics
│   │   │   ├── api.py                          # FastAPI endpoints
│   │   │   ├── models.py                       # Database models
│   │   │   ├── tracking.py                     # Event tracking
│   │   │   └── queries.py                      # Aggregations
│   │   ├── 📂 learning/                        # 🚀 V2.0 - Learning Engine
│   │   │   ├── engine.py                       # Learning engine
│   │   │   ├── feedback.py                     # Feedback collection
│   │   │   └── patterns.py                     # Pattern recognition
│   │   └── 📂 memory/                          # 🚀 V2.0 - Memory System
│   │       ├── cache.py                        # Cache layer
│   │       ├── persistence.py                  # Persistent storage
│   │       └── diff.py                         # Smart diff algorithm
│   ├── 📂 tests/                               # Testes
│   │   ├── 📂 unit/                            # ✅ V1.0 - Testes unitários
│   │   ├── 📂 integration/                     # ✅ V1.0 - Testes integração
│   │   ├── 📂 e2e/                             # ✅ V1.0 - Testes E2E
│   │   ├── 📂 mcp/                             # 🚀 V2.0 - Testes MCP
│   │   ├── 📂 search/                          # 🚀 V2.0 - Testes Search
│   │   ├── 📂 analytics/                       # 🚀 V2.0 - Testes Analytics
│   │   ├── 📂 learning/                        # 🚀 V2.0 - Testes Learning
│   │   └── 📂 memory/                          # 🚀 V2.0 - Testes Memory
│   ├── 📂 dashboard/                           # 🚀 V2.0 - Analytics Dashboard
│   │   ├── 📂 src/                             # Frontend React
│   │   ├── 📂 public/                          # Static assets
│   │   └── package.json                        # Node dependencies
│   ├── 📂 docs/                                # Documentação V1
│   │   ├── GUIA-INICIO-RAPIDO.md               # Quick start
│   │   ├── ARQUITETURA.md                      # Arquitetura
│   │   ├── FLOWCHART.md                        # Flowcharts
│   │   ├── PADROES-CODIGO.md                   # Coding standards
│   │   ├── DIS-INTEGRATION.md                  # DIS docs
│   │   ├── TROUBLESHOOTING.md                  # Troubleshooting
│   │   ├── USO-AVANCADO.md                     # Advanced usage
│   │   └── 📂 v2/                              # 🚀 V2.0 - Docs V2
│   │       ├── MCP-PROTOCOL-STUDY.md           # MCP research
│   │       ├── SEMANTIC-SEARCH-GUIDE.md        # Semantic search docs
│   │       └── ANALYTICS-DASHBOARD.md          # Dashboard docs
│   ├── 📂 plans/                               # Sistema de Navegação
│   │   ├── README.md                           # Hub central
│   │   ├── SIDEBAR-NAVEGACAO-COMPLETA.md       # Sidebar V1 (original)
│   │   ├── SIDEBAR-NAVEGACAO-V2.md             # ⭐ Sidebar V2 (esta)
│   │   ├── MAPA-EXECUCAO-MVP.md                # Mapa MVP V1
│   │   └── DELEGACAO-AGENTES.md                # Delegação agentes
│   ├── 📂 agents/                              # Agentes especializados
│   │   ├── README.md                           # Índice de agentes
│   │   ├── agent-tech-lead.md                  # Tech Lead
│   │   ├── agent-backend-developer.md          # Backend Dev
│   │   ├── agent-frontend-developer.md         # Frontend Dev
│   │   ├── agent-devops-engineer.md            # DevOps
│   │   ├── agent-database-admin.md             # DBA
│   │   ├── agent-qa-engineer.md                # QA
│   │   └── agent-technical-writer.md           # Tech Writer
│   ├── 📂 templates/                           # Templates
│   ├── 📂 data/                                # Dados
│   │   ├── 📂 dis/                             # DIS database
│   │   └── 📂 chromadb/                        # 🚀 V2.0 - ChromaDB
│   ├── requirements-v1.txt                     # Dependencies V1
│   ├── requirements-v2.txt                     # 🚀 Dependencies V2
│   └── setup.py                                # Setup
│
├── 📂 02-RECURSOS/                             # Recursos externos
│   └── 📂 Contexto_Completo/                   # Contextos
│
├── 📂 .github/                                 # ⭐ NOVO - GitHub config
│   ├── 📂 workflows/                           # CI/CD
│   │   ├── ci-v2.yml                           # 🚀 CI pipeline V2
│   │   └── deploy.yml                          # 🚀 Deploy pipeline
│   └── PULL_REQUEST_TEMPLATE.md                # ⭐ Template de PR
│
├── 📂 .ai-workspace/                           # Workspace AI
│   ├── 📂 handoffs/                            # Handoffs Claude ↔ Gemini
│   │   └── 📂 completed/                       # Handoffs completados
│   ├── 📂 reports/                             # Relatórios
│   └── 📂 templates/                           # Templates
│
├── CLAUDE.md                                   # Config Claude (raiz)
├── GEMINI.md                                   # Config Gemini (raiz)
├── README.md                                   # README principal
└── .gitignore                                  # Git ignore

```

---

## 🗺️ NAVEGAÇÃO POR VERSÃO

### V1.0 - MVP (COMPLETO ✅)
| Documento | Propósito |
|-----------|-----------|
| [README V1](../../00-PLANEJAMENTO/releases/v1.0/README.md) | Visão geral V1 |
| [RELEASE-NOTES-V1.0.0](../../00-PLANEJAMENTO/releases/v1.0/RELEASE-NOTES-V1.0.0.md) | Release notes V1 |
| [MAPA-EXECUCAO-MVP](MAPA-EXECUCAO-MVP.md) | Execução MVP V1 |
| [Docs V1](../docs/) | Documentação técnica V1 |

### V2.0 - Professional (EM PLANEJAMENTO 🚀)
| Documento | Propósito |
|-----------|-----------|
| [ROADMAP-V2-PROFESSIONAL](../../00-PLANEJAMENTO/v2/ROADMAP-V2-PROFESSIONAL.md) | Visão geral V2 |
| [MAPA-EXECUCAO-V2](../../00-PLANEJAMENTO/v2/MAPA-EXECUCAO-V2.md) | Checklist executável V2 |
| [GIT-WORKFLOW-V2](../../00-PLANEJAMENTO/v2/GIT-WORKFLOW-V2.md) | Workflow Git V2 |
| [PULL_REQUEST_TEMPLATE](../../.github/PULL_REQUEST_TEMPLATE.md) | Template PR V2 |

---

## 📊 MÓDULOS V2.0 (5 Pilares)

### 1. 🤝 MCP Server
**Status:** 🚀 Planejado (Semana 1-2)
**Docs:** `docs/v2/MCP-PROTOCOL-STUDY.md`
**Código:** `src/mcp/`
**Testes:** `tests/mcp/`

| Arquivo | Descrição |
|---------|-----------|
| `src/mcp/server.py` | MCP Server (FastAPI + WebSocket) |
| `src/mcp/protocol.py` | JSON-RPC 2.0 handlers |
| `src/mcp/claude_client.py` | Cliente Claude Code |
| `src/mcp/gemini_client.py` | Cliente Gemini CLI |

---

### 2. 🔍 Semantic Search
**Status:** 🚀 Planejado (Semana 3-4)
**Docs:** `docs/v2/SEMANTIC-SEARCH-GUIDE.md`
**Código:** `src/search/`
**Testes:** `tests/search/`

| Arquivo | Descrição |
|---------|-----------|
| `src/search/semantic_engine.py` | Engine de busca semântica |
| `src/search/embeddings.py` | Geração embeddings |
| `src/search/ranking.py` | Ranking algorithm |
| `data/chromadb/` | Vector store (ChromaDB) |

---

### 3. 📈 Analytics Dashboard
**Status:** 🚀 Planejado (Semana 5-6)
**Docs:** `docs/v2/ANALYTICS-DASHBOARD.md`
**Código:** `src/analytics/` + `dashboard/`
**Testes:** `tests/analytics/`

| Arquivo | Descrição |
|---------|-----------|
| `src/analytics/api.py` | FastAPI endpoints |
| `src/analytics/models.py` | Database models |
| `dashboard/src/` | React frontend |
| `dashboard/build/` | Production build |

---

### 4. 🧠 Learning Engine
**Status:** 🚀 Planejado (Semana 7)
**Docs:** `docs/v2/LEARNING-ENGINE.md`
**Código:** `src/learning/`
**Testes:** `tests/learning/`

| Arquivo | Descrição |
|---------|-----------|
| `src/learning/engine.py` | Learning engine principal |
| `src/learning/feedback.py` | Sistema de feedback |
| `src/learning/patterns.py` | Pattern recognition |

---

### 5. 💾 Memory System
**Status:** 🚀 Planejado (Semana 7)
**Docs:** `docs/v2/MEMORY-SYSTEM.md`
**Código:** `src/memory/`
**Testes:** `tests/memory/`

| Arquivo | Descrição |
|---------|-----------|
| `src/memory/cache.py` | Cache layer |
| `src/memory/persistence.py` | Persistent storage |
| `src/memory/diff.py` | Smart diff algorithm |

---

## 🌳 BRANCHES GIT V2

### Branches Permanentes:
- **`main`** - Production-ready (v1.0.0 tag)
- **`develop`** - Integration branch V2

### Branches de Feature (Temporárias):
- `feature/v2-mcp-server` (Semana 1-2)
- `feature/v2-semantic-search` (Semana 3-4)
- `feature/v2-analytics-backend` (Semana 5)
- `feature/v2-analytics-frontend` (Semana 6)
- `feature/v2-learning-engine` (Semana 7)
- `feature/v2-memory-system` (Semana 7)
- `feature/v2-ci-cd` (Semana 8)

### Branches de Release:
- `release/v2.0.0-rc1`
- `release/v2.0.0`

---

## 📋 CHECKLISTS DE NAVEGAÇÃO

### Para Começar V2.0:
1. [ ] Ler [ROADMAP-V2-PROFESSIONAL.md](../../00-PLANEJAMENTO/v2/ROADMAP-V2-PROFESSIONAL.md)
2. [ ] Entender [GIT-WORKFLOW-V2.md](../../00-PLANEJAMENTO/v2/GIT-WORKFLOW-V2.md)
3. [ ] Executar Semana 0 em [MAPA-EXECUCAO-V2.md](../../00-PLANEJAMENTO/v2/MAPA-EXECUCAO-V2.md)
4. [ ] Criar branch `develop` a partir de `v1.0.0`
5. [ ] Seguir checklist da Semana 1 (MCP Server)

### Para Criar Feature:
1. [ ] Criar branch `feature/v2-nome` a partir de `develop`
2. [ ] Implementar seguindo MAPA-EXECUCAO-V2.md
3. [ ] Escrever testes (coverage > 95%)
4. [ ] Criar PR usando template `.github/PULL_REQUEST_TEMPLATE.md`
5. [ ] Aguardar review e merge para `develop`

### Para Release:
1. [ ] Criar branch `release/v2.0.0-rc1` a partir de `develop`
2. [ ] Validar todos os critérios de aceitação
3. [ ] Criar PR para `main`
4. [ ] Merge e criar tag `v2.0.0`
5. [ ] Publicar release notes

---

## 🎯 PRÓXIMOS PASSOS IMEDIATOS

### Agora (Preparação V2):
1. Executar Semana 0 em [MAPA-EXECUCAO-V2.md](../../00-PLANEJAMENTO/v2/MAPA-EXECUCAO-V2.md)
2. Criar branch `develop` a partir de `v1.0.0`
3. Setup estrutura de diretórios V2
4. Configurar CI/CD pipeline

### Depois (Desenvolvimento):
1. Implementar MCP Server (Semana 1-2)
2. Implementar Semantic Search (Semana 3-4)
3. Implementar Analytics (Semana 5-6)
4. Implementar Learning + Memory (Semana 7)
5. CI/CD + Docs (Semana 8)

---

**Criado por:** Claude Code (Elite System Architect)
**Data:** 2025-10-09
**Versão:** 2.0.0
**Status:** READY TO USE

**Links Rápidos:**
- [Roadmap V2](../../00-PLANEJAMENTO/v2/ROADMAP-V2-PROFESSIONAL.md)
- [Mapa Execução V2](../../00-PLANEJAMENTO/v2/MAPA-EXECUCAO-V2.md)
- [Git Workflow V2](../../00-PLANEJAMENTO/v2/GIT-WORKFLOW-V2.md)
- [Backup V1.0](../../00-PLANEJAMENTO/releases/v1.0/)

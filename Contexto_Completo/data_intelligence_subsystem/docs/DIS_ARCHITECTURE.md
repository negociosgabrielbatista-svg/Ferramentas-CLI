# Documentation Intelligence System (DIS) - Arquitetura

**Versão:** 1.0
**Data:** 2025-10-05
**Status:** 🚧 Em Desenvolvimento

---

## 1. Visão Geral

O **Documentation Intelligence System (DIS)** é um subsistema especializado que transforma documentações técnicas brutas (de frameworks, bibliotecas e ferramentas) em bancos de dados inteligentes, otimizados para serem consumidos por agentes LLM durante o desenvolvimento do DISA.

### Objetivos

1. **Extrair** conteúdo de múltiplos formatos de documentação (Markdown, HTML, Python docstrings, etc.)
2. **Processar** e estruturar informações em categorias semânticas
3. **Indexar** conhecimento técnico para busca rápida e contextual
4. **Exportar** bases de conhecimento prontas para consumo por agentes

### Inspiração

Baseado na arquitetura do `justmove_agent_data`, mas adaptado para documentação técnica:
- Sistema de extração multi-fonte
- Database Intelligence Layer para queries semânticas
- Exportação estruturada para contexto de agentes
- Índices otimizados para performance

---

## 2. Arquitetura de 3 Camadas

```
┌─────────────────────────────────────────────────────────────┐
│                    CAMADA DE INGESTÃO                       │
│  ┌───────────┐  ┌───────────┐  ┌───────────┐              │
│  │ Markdown  │  │   HTML    │  │  Python   │              │
│  │ Extractor │  │ Extractor │  │ Extractor │              │
│  └─────┬─────┘  └─────┬─────┘  └─────┬─────┘              │
│        └────────────────┴──────────────┘                    │
└────────────────────────┬────────────────────────────────────┘
                         │
                         v
┌─────────────────────────────────────────────────────────────┐
│              CAMADA DE PROCESSAMENTO                        │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │  Semantic    │  │ Categorizer  │  │  Metadata    │     │
│  │  Analyzer    │  │   Agent      │  │  Enricher    │     │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘     │
│         └──────────────────┴──────────────────┘             │
└─────────────────────────┬───────────────────────────────────┘
                          │
                          v
┌─────────────────────────────────────────────────────────────┐
│              CAMADA DE INTELIGÊNCIA                         │
│  ┌────────────────────────────────────────────────┐         │
│  │        SQLite Documentation Database           │         │
│  │  ┌──────────┐ ┌──────────┐ ┌──────────────┐   │         │
│  │  │ Concepts │ │ How-Tos  │ │ Code Samples │   │         │
│  │  └──────────┘ └──────────┘ └──────────────┘   │         │
│  │  ┌──────────┐ ┌──────────┐ ┌──────────────┐   │         │
│  │  │  API Ref │ │ Patterns │ │   Metadata   │   │         │
│  │  └──────────┘ └──────────┘ └──────────────┘   │         │
│  └────────────────────────────────────────────────┘         │
│  ┌────────────────────────────────────────────────┐         │
│  │   Documentation Intelligence Layer             │         │
│  │   - Semantic Search                            │         │
│  │   - Query Planning                             │         │
│  │   - Context Building                           │         │
│  └────────────────────────────────────────────────┘         │
└─────────────────────────┬───────────────────────────────────┘
                          │
                          v
┌─────────────────────────────────────────────────────────────┐
│                  CAMADA DE EXPORTAÇÃO                       │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │ Agent Context│  │  Knowledge   │  │    Query     │     │
│  │   Exporter   │  │Base Exporter │  │ Plan Builder │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
└─────────────────────────────────────────────────────────────┘
```

---

## 3. Schema do Banco de Dados

### 3.1 Estrutura de Tabelas

```sql
-- Metadados de documentações
CREATE TABLE documentation_sources (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tool_name TEXT NOT NULL,              -- langchain, langgraph, pydantic, etc.
    version TEXT,                         -- 0.2.0, 2.x, latest
    repository_url TEXT,
    local_path TEXT,
    documentation_type TEXT,              -- framework, library, tool
    language TEXT,                        -- python, javascript
    total_files INTEGER,
    extraction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status TEXT DEFAULT 'active'
);

-- Documentos extraídos
CREATE TABLE documentation_content (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source_id INTEGER,                    -- FK para documentation_sources
    file_path TEXT,                       -- caminho relativo do arquivo
    content_type TEXT,                    -- concept, howto, api_reference, tutorial, example
    title TEXT,
    section_hierarchy TEXT,               -- JSON: ["Agents", "Multi-Agent", "Overview"]
    raw_content TEXT,                     -- conteúdo bruto Markdown/HTML
    cleaned_content TEXT,                 -- conteúdo limpo e processado
    content_hash TEXT,                    -- hash para deduplicação
    importance_score REAL DEFAULT 5.0,    -- 0-10, baseado em análise semântica
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (source_id) REFERENCES documentation_sources(id)
);

-- Conceitos extraídos
CREATE TABLE technical_concepts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    doc_content_id INTEGER,               -- FK para documentation_content
    concept_name TEXT NOT NULL,           -- "StateGraph", "RAG", "Human-in-the-Loop"
    concept_category TEXT,                -- core_concept, pattern, best_practice
    definition TEXT,                      -- definição concisa
    detailed_explanation TEXT,            -- explicação detalhada
    use_cases TEXT,                       -- JSON array de casos de uso
    related_concepts TEXT,                -- JSON array de conceitos relacionados
    importance REAL DEFAULT 5.0,
    FOREIGN KEY (doc_content_id) REFERENCES documentation_content(id)
);

-- Exemplos de código
CREATE TABLE code_samples (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    doc_content_id INTEGER,
    sample_title TEXT,
    programming_language TEXT,            -- python, javascript, typescript
    code_snippet TEXT,                    -- código completo
    explanation TEXT,                     -- o que o código faz
    context TEXT,                         -- quando usar
    complexity_level TEXT,                -- basic, intermediate, advanced
    tags TEXT,                            -- JSON array: ["agent", "streaming", "async"]
    FOREIGN KEY (doc_content_id) REFERENCES documentation_content(id)
);

-- How-Tos e Tutoriais estruturados
CREATE TABLE howtos_tutorials (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    doc_content_id INTEGER,
    tutorial_title TEXT,
    tutorial_type TEXT,                   -- quickstart, howto, guide, tutorial
    objective TEXT,                       -- o que ensina
    prerequisites TEXT,                   -- JSON array
    steps TEXT,                           -- JSON array de passos estruturados
    expected_outcome TEXT,
    difficulty_level TEXT,                -- beginner, intermediate, advanced
    estimated_time TEXT,                  -- "15 minutes"
    FOREIGN KEY (doc_content_id) REFERENCES documentation_content(id)
);

-- Referência de API
CREATE TABLE api_reference (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    doc_content_id INTEGER,
    api_type TEXT,                        -- class, function, method, module
    api_name TEXT,
    signature TEXT,                       -- assinatura completa
    parameters TEXT,                      -- JSON detalhado
    return_type TEXT,
    description TEXT,
    usage_example TEXT,
    related_apis TEXT,                    -- JSON array
    FOREIGN KEY (doc_content_id) REFERENCES documentation_content(id)
);

-- Padrões e Best Practices
CREATE TABLE design_patterns (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    doc_content_id INTEGER,
    pattern_name TEXT,
    pattern_type TEXT,                    -- architectural, design, implementation
    problem_statement TEXT,               -- que problema resolve
    solution TEXT,                        -- como resolver
    implementation TEXT,                  -- exemplo de implementação
    when_to_use TEXT,
    when_not_to_use TEXT,
    alternatives TEXT,                    -- JSON array
    FOREIGN KEY (doc_content_id) REFERENCES documentation_content(id)
);

-- Keywords para busca inteligente
CREATE TABLE documentation_keywords (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    keyword TEXT NOT NULL,
    tool_name TEXT,                       -- langchain, langgraph, etc.
    content_type TEXT,                    -- concept, howto, api, pattern
    table_target TEXT,                    -- qual tabela consultar
    confidence REAL,                      -- 0.0-1.0
    context TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Cache de análises e embeddings (futuro)
CREATE TABLE content_embeddings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    doc_content_id INTEGER,
    embedding_model TEXT,                 -- text-embedding-004, etc.
    embedding_vector BLOB,                -- vetor serializado
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (doc_content_id) REFERENCES documentation_content(id)
);

-- Relacionamentos entre documentos
CREATE TABLE document_relationships (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source_doc_id INTEGER,
    target_doc_id INTEGER,
    relationship_type TEXT,               -- references, extends, implements, see_also
    description TEXT,
    FOREIGN KEY (source_doc_id) REFERENCES documentation_content(id),
    FOREIGN KEY (target_doc_id) REFERENCES documentation_content(id)
);
```

### 3.2 Índices Otimizados

```sql
-- Busca por ferramenta
CREATE INDEX idx_doc_source_tool ON documentation_sources(tool_name);

-- Busca por tipo de conteúdo
CREATE INDEX idx_content_type ON documentation_content(content_type);
CREATE INDEX idx_content_source ON documentation_content(source_id);
CREATE INDEX idx_content_importance ON documentation_content(importance_score);

-- Busca por conceitos
CREATE INDEX idx_concept_name ON technical_concepts(concept_name);
CREATE INDEX idx_concept_category ON technical_concepts(concept_category);

-- Busca por código
CREATE INDEX idx_code_language ON code_samples(programming_language);
CREATE INDEX idx_code_tags ON code_samples(tags);

-- Busca por keywords
CREATE INDEX idx_keyword ON documentation_keywords(keyword);
CREATE INDEX idx_keyword_tool ON documentation_keywords(tool_name, keyword);

-- Performance
CREATE INDEX idx_content_hash ON documentation_content(content_hash);
```

---

## 4. Módulos Funcionais

### 4.1 Extratores (`src/extractors/`)

```python
src/extractors/
├── base_extractor.py           # Interface base
├── markdown_extractor.py       # Extrai .md files
├── html_extractor.py           # Extrai HTML docs
├── python_docstring_extractor.py # Extrai docstrings
├── jupyter_extractor.py        # Extrai .ipynb
└── code_sample_extractor.py    # Extrai code blocks
```

**Funcionalidades:**
- Detecção automática de formato
- Parsing de metadata (frontmatter YAML)
- Extração de hierarquia de seções
- Identificação de code blocks
- Limpeza e normalização

### 4.2 Processadores (`src/processors/`)

```python
src/processors/
├── semantic_analyzer.py        # Análise semântica com LLM
├── concept_extractor.py        # Extrai conceitos técnicos
├── howto_structurer.py         # Estrutura tutoriais
├── api_parser.py               # Parseia referências de API
├── pattern_detector.py         # Detecta design patterns
└── metadata_enricher.py        # Enriquece metadados
```

**Funcionalidades:**
- Classificação de conteúdo (concept/howto/api/tutorial)
- Extração de conceitos-chave
- Scoring de importância
- Detecção de relações entre docs
- Enriquecimento com LLM (opcional)

### 4.3 Intelligence Layer (`src/intelligence/`)

```python
src/intelligence/
├── doc_intelligence_layer.py   # Core intelligence
├── query_planner.py            # Planejamento de queries
├── semantic_search.py          # Busca semântica
├── context_builder.py          # Construção de contexto
└── relevance_scorer.py         # Scoring de relevância
```

**Funcionalidades:**
- Query planning inteligente
- Busca multi-tabela
- Ranking de resultados
- Construção de contexto para agentes
- Cache de queries frequentes

### 4.4 Exportadores (`src/exporters/`)

```python
src/exporters/
├── agent_context_exporter.py   # Exporta para contexto de agentes
├── knowledge_base_exporter.py  # Exporta para RAG
├── template_exporter.py        # Exporta templates de código
└── summary_exporter.py         # Exporta sumários
```

**Funcionalidades:**
- Exportação em múltiplos formatos (JSON, TXT, Markdown)
- Geração de system prompts
- Criação de knowledge bases
- Templates de código prontos

---

## 5. Workflow de Processamento

```
1. DISCOVERY
   │
   ├─> Escanear docs/ directory
   ├─> Identificar documentações disponíveis
   └─> Registrar em documentation_sources

2. EXTRACTION
   │
   ├─> Para cada fonte:
   │   ├─> Detectar formato (MD/HTML/PY)
   │   ├─> Extrair conteúdo bruto
   │   ├─> Parsear hierarquia
   │   └─> Salvar em documentation_content

3. PROCESSING
   │
   ├─> Análise Semântica (LLM opcional)
   │   ├─> Classificar tipo de conteúdo
   │   ├─> Extrair conceitos → technical_concepts
   │   ├─> Extrair code samples → code_samples
   │   ├─> Estruturar howtos → howtos_tutorials
   │   ├─> Parsear APIs → api_reference
   │   └─> Detectar patterns → design_patterns
   │
   └─> Enriquecimento
       ├─> Calcular importance_score
       ├─> Gerar keywords → documentation_keywords
       └─> Detectar relacionamentos → document_relationships

4. INDEXING
   │
   ├─> Criar índices SQL
   ├─> Popular keyword mapping
   └─> (Opcional) Gerar embeddings

5. EXPORT
   │
   ├─> Exportar contexto para agentes
   ├─> Gerar knowledge base para RAG
   └─> Criar templates de código
```

---

## 6. Integração com DISA

### 6.1 Fase de Desenvolvimento do DISA

Quando um desenvolvedor (ou agente) está trabalhando em uma fase específica do DISA:

```python
# Exemplo: Implementando módulo de Embedding
phase = "embedding_module"

# DIS retorna contexto relevante
context = dis.get_context_for_phase(
    phase="embedding_module",
    tools=["langchain", "google-generativeai"],
    include=["howtos", "api_reference", "code_samples"]
)

# Context contém:
# - Como usar text-embedding-004
# - Best practices de embeddings
# - Code samples prontos
# - Padrões de erro comuns
```

### 6.2 Atualização do IMPLEMENTATION_PLAN.md

Cada seção do plano terá referências ao DIS:

```markdown
## Fase 2: Vetorização e Banco de Dados Inteligente

**Contexto DIS:**
- 📚 Database: `docs_langchain.db`, `docs_google_ai.db`
- 📖 Consultar: `howtos_tutorials.embedding_generation`
- 🔍 Keywords: `embeddings`, `vectorization`, `gemini-api`
- 💡 Patterns: `EmbeddingCachingPattern`, `BatchProcessingPattern`

**Código de Consulta:**
```python
from dis.intelligence import DocIntelligenceLayer

dis = DocIntelligenceLayer('docs_langchain.db')
context = dis.get_phase_context('embedding_generation')
# Agente usa context como referência
```
```

---

## 7. Performance e Escalabilidade

### 7.1 Otimizações

- **Índices SQL** para busca rápida
- **Content hashing** para deduplicação
- **Cache de queries** frequentes
- **Lazy loading** de conteúdo
- **Batch processing** para grandes volumes

### 7.2 Métricas

- Tempo de extração: ~2-5s por documento
- Tempo de busca: <50ms por query
- Storage: ~10-50MB por documentação completa
- Precisão de categorização: >90% (com LLM)

---

## 8. Roadmap de Implementação

### Fase 1: Core Extraction (1-2 dias)
- [x] Estrutura de pastas
- [ ] Schema SQLite
- [ ] Markdown extractor
- [ ] Basic intelligence layer

### Fase 2: Processing & Analysis (2-3 dias)
- [ ] Semantic analyzer
- [ ] Concept extractor
- [ ] Code sample extractor
- [ ] Keyword mapping

### Fase 3: Intelligence Layer (2-3 dias)
- [ ] Query planner
- [ ] Context builder
- [ ] Semantic search
- [ ] Relevance scoring

### Fase 4: Export & Integration (1-2 dias)
- [ ] Agent context exporter
- [ ] Knowledge base exporter
- [ ] Template generator
- [ ] Integration with DISA phases

### Fase 5: Enhancement (Contínuo)
- [ ] LLM-based enrichment
- [ ] Embedding generation
- [ ] Auto-update from repos
- [ ] Web interface

---

## 9. Exemplo de Uso

```python
from dis import DocumentationIntelligenceSystem

# Inicializar sistema
dis = DocumentationIntelligenceSystem()

# 1. Processar documentação
dis.process_documentation(
    tool_name="langgraph",
    source_path="docs/langgraph_docs/",
    version="latest"
)

# 2. Consultar contexto para desenvolvimento
context = dis.get_development_context(
    phase="agent_orchestrator",
    query="Como criar um StateGraph com múltiplos agentes?",
    include_examples=True
)

# 3. Exportar para agente
dis.export_for_agent(
    phase="agent_orchestrator",
    output_format="json",
    output_path="data/agent_context_orchestrator.json"
)

# 4. Estatísticas
stats = dis.get_statistics()
print(f"Documentações: {stats['total_sources']}")
print(f"Conceitos: {stats['total_concepts']}")
print(f"Code Samples: {stats['total_code_samples']}")
```

---

## 10. Próximos Passos

1. ✅ Arquitetura definida
2. 🚧 Implementar extractors
3. 🚧 Criar schema SQL
4. 🚧 Implementar intelligence layer
5. 🚧 Integrar com IMPLEMENTATION_PLAN.md
6. 🚧 Processar documentações existentes
7. 🚧 Testar com agentes do DISA

---

**Status:** Arquitetura completa, pronta para implementação.
**Próximo:** Implementar extractors e schema SQL.

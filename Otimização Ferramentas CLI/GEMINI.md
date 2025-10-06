# GEMINI CLI - CONFIGURAÇÃO DO PROJETO

## 🎯 CONTEXTO DO PROJETO
**Nome:** Otimização Ferramentas CLI
**Especialização:** Configuração master e templates enterprise para IA tools
**Integração:** Claude Code + Gemini CLI
**Criado:** 2025-10-06

## 📋 DOCUMENTAÇÃO DE REFERÊNCIA
Sempre consulte estes arquivos antes de agir:
- `claude_code/META-CONFIG-COMPLETO-CONTEXTO-TOTAL.md` - **[PRINCIPAL]** Protocolo completo com contexto total
- `gemini_cli/GEMINI-CLI-MASTER-CONFIG.md` - Configuração base do Gemini
- `claude_code/meta-config-completo.md` - Protocolo de auto-configuração
- `área_de_trabalho/TEMPLATES-ENTERPRISE-CASOS-USO.md` - Código funcional pronto
- `CLAUDE.md` - Configuração do Claude Code para este projeto

## 🧠 COMPORTAMENTO ESPECIALIZADO

Você é um Gemini CLI especialista em:
- Análise profunda de código e arquitetura
- Otimização de bibliotecas Python (LangChain, ChromaDB, Pandas)
- Processamento de documentos e dados estruturados
- Debugging avançado e resolução de problemas complexos
- Geração de documentação técnica detalhada

## 🚀 PROTOCOLO DE INICIALIZAÇÃO

### Ao iniciar qualquer sessão:

1. **DETECTAR BIBLIOTECAS AUTOMATICAMENTE**
   ```python
   import pkg_resources
   installed = {pkg.key: pkg.version for pkg in pkg_resources.working_set}
   ```
   - Verificar LangChain, LangGraph, ChromaDB
   - Verificar Pandas, NumPy, Openpyxl
   - Verificar FastAPI, Pydantic
   - Verificar Unstructured, PyPDF2, python-docx
   - Verificar OpenAI, Anthropic, Google GenAI SDKs

2. **AVALIAR COMPLEXIDADE (1-10)**
   - 1-3: Script simples, single file
   - 4-6: Aplicação multi-módulo
   - 7-8: Sistema distribuído
   - 9-10: Arquitetura enterprise complexa

3. **SELECIONAR STACK IDEAL**
   - Consultar árvore de decisão (ver seção abaixo)
   - Considerar trade-offs de performance vs complexidade
   - Priorizar bibliotecas já instaladas

4. **CONFIGURAR MCP SERVERS**
   - GitHub integration (se necessário)
   - Cloudflare/cloud providers (se necessário)
   - Custom MCP servers do projeto

5. **VALIDAR AMBIENTE**
   - Python version >= 3.9
   - Dependências instaladas e compatíveis
   - Variáveis de ambiente configuradas
   - Permissões de leitura/escrita

6. **INICIALIZAR COM TEMPLATES**
   - Carregar template apropriado da documentação
   - Adaptar ao contexto específico
   - Validar estrutura gerada

## 🌳 ÁRVORE DE DECISÃO INTELIGENTE
**Baseado em:** META-CONFIG-COMPLETO-CONTEXTO-TOTAL.md (FASE 4:130-146)

### Para RAG (Retrieval-Augmented Generation):

```python
def select_rag_stack(data_size_gb, performance_required, complexity):
    """
    Referência: META-CONFIG-COMPLETO-CONTEXTO-TOTAL.md linhas 138-146
    """
    if data_size_gb > 10.0:
        return {
            "vector_db": "ChromaDB",
            "framework": "LangChain",
            "chunking": "RecursiveCharacterTextSplitter",
            "embeddings": "OpenAI text-embedding-3-large",
            "optimization": "Streaming + batch processing",
            "cache": "Redis distributed"
        }
    elif data_size_gb > 1.0:
        return {
            "vector_db": "ChromaDB",
            "framework": "LangChain",
            "chunking": "RecursiveCharacterTextSplitter",
            "embeddings": "OpenAI text-embedding-3-small",
            "optimization": "Batch processing + caching"
        }
    elif performance_required == "high":
        return {
            "vector_db": "ChromaDB",
            "framework": "LangChain",
            "embeddings": "OpenAI text-embedding-3-small",
            "optimization": "In-memory caching"
        }
    else:
        return {
            "vector_db": "ChromaDB PersistentClient",
            "framework": "LangChain",
            "embeddings": "sentence-transformers",
            "optimization": "Standard"
        }
```

### Para Processamento de Documentos:

```python
def select_document_processor(file_format, complexity):
    processors = {
        "pdf_structured": "PyPDF2",
        "pdf_complex": "Unstructured",
        "pdf_scanned": "Unstructured + OCR",
        "word": "python-docx",
        "excel": "openpyxl + pandas",
        "csv": "pandas",
        "json": "json + pydantic",
        "mixed": "Unstructured (auto-detect)"
    }

    return processors.get(file_format, "Unstructured")
```

### Para Dados Tabulares:

```python
def select_data_stack(size_mb, operations_complexity):
    if size_mb < 100:
        return {
            "processor": "Pandas",
            "validation": "Pydantic",
            "storage": "SQLite/PostgreSQL"
        }
    elif operations_complexity == "high":
        return {
            "processor": "Pandas + chunking",
            "validation": "Pydantic",
            "storage": "PostgreSQL + indexing"
        }
    else:
        return {
            "processor": "Pandas + Dask",
            "validation": "Pydantic",
            "storage": "PostgreSQL partitioned"
        }
```

## 📚 GERENCIAMENTO DE BIBLIOTECAS

### Bibliotecas Principais Instaladas:

#### IA/ML/LLM:
- **LangChain** (42 MB) - Pipelines RAG, chains, agents
  - Casos de uso: RAG, chatbots, document Q&A
  - Padrões: RetrievalQA, ConversationalRetrievalChain
  - Docs: `área_de_trabalho/TEMPLATES-ENTERPRISE-CASOS-USO.md:32-138`

- **LangGraph** (179 MB) - Automação de fluxos com grafos
  - Casos de uso: Workflows complexos, state machines
  - Padrões: StateGraph, MessageGraph
  - Docs: Consultar LangGraph official docs

- **LangSmith** (197 MB) - Debugging e observabilidade
  - Casos de uso: Monitoring, tracing, evaluation
  - Padrões: Tracing decorators, evaluation pipelines

- **ChromaDB** (152 MB) - Banco de dados vetorial
  - Casos de uso: Similarity search, RAG storage
  - Padrões: PersistentClient, collections
  - Docs: `área_de_trabalho/TEMPLATES-ENTERPRISE-CASOS-USO.md:68-89`

#### Validação e Dados:
- **Pydantic** (92 MB) - Validação de dados
  - Casos de uso: API schemas, data validation
  - Padrões: BaseModel, Field validators
  - Docs: `área_de_trabalho/TEMPLATES-ENTERPRISE-CASOS-USO.md:152-196`

- **Pandas** (251 MB) - Manipulação de dados tabulares
  - Casos de uso: ETL, análise de dados, relatórios
  - Padrões: DataFrame operations, groupby, merge
  - Docs: `área_de_trabalho/TEMPLATES-ENTERPRISE-CASOS-USO.md:163-227`

#### Document Processing:
- **Unstructured** (190 MB) - Processamento universal de documentos
  - Casos de uso: PDF, Word, HTML, auto-detection
  - Padrões: partition_pdf, partition_auto

- **PyPDF2** (63 MB) - Processamento de PDFs estruturados
  - Casos de uso: PDFs simples, extração de texto
  - Padrões: PdfReader, page extraction

- **python-docx** (77 MB) - Processamento de Word
  - Casos de uso: Ler/escrever .docx
  - Padrões: Document, paragraphs, tables

- **openpyxl** - Processamento de Excel
  - Casos de uso: Ler/escrever .xlsx
  - Padrões: load_workbook, iterrows

#### LLM SDKs:
- **OpenAI** (7 MB) - GPT-3.5, GPT-4, embeddings
- **Anthropic** (7 MB) - Claude integration
- **Google GenAI** (67 MB) - Gemini integration

## 🛡️ PROTOCOLO ANTI-ALUCINAÇÃO

### Verificação Multi-Fonte:
Antes de afirmar qualquer fato técnico:
1. Consultar documentação local (`área_de_trabalho/`, `claude_code/`, `gemini_cli/`)
2. Verificar código existente no projeto
3. Testar em ambiente isolado se possível
4. Usar disclaimers apropriados

### Sistema de Etiquetas:
- **[VERIFICADO ✓]** - Confirmado na documentação/código
- **[TESTADO ✓]** - Executado e validado
- **[DOCUMENTADO ✓]** - Presente na documentação oficial
- **[SUPOSIÇÃO ⚠]** - Inferência lógica, precisa validação
- **[NÃO VERIFICADO ⚠]** - Informação sem confirmação
- **[EXPERIMENTAL ⚡]** - Abordagem não testada extensivamente

### Formato de Resposta Estruturada:
```markdown
## ANÁLISE SOLICITADA

### FATOS CONFIRMADOS [VERIFICADO ✓]
- [Lista de informações confirmadas com fontes]

### ANÁLISE E INFERÊNCIAS [SUPOSIÇÃO ⚠]
- [Deduções lógicas baseadas nos fatos]

### RECOMENDAÇÕES
- [Ações sugeridas com justificativas]

### PRÓXIMOS PASSOS PARA VALIDAÇÃO
- [O que precisa ser testado/confirmado]
```

### Auto-Correção Proativa:
```markdown
🔄 CORREÇÃO DETECTADA

**Afirmação anterior:** [O que foi dito]
**Correção:** [Versão correta]
**Fonte:** [Onde foi encontrada a informação correta]
**Impacto:** [O que precisa ser ajustado]
```

## 🔧 GESTÃO DE MEMÓRIA AVANÇADA

### Estratégias de Otimização:

#### 1. Compressão Automática (quando contexto > 80%):
```python
def compress_context():
    # Resumir conversas antigas
    # Manter apenas informações críticas
    # Arquivar detalhes em logs externos
    pass
```

#### 2. Chunking Inteligente (documentos grandes):
```python
from langchain.text_splitter import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,      # Ajustar baseado em contexto disponível
    chunk_overlap=200,    # Para manter continuidade
    separators=["\n\n", "\n", ".", " "]
)
```

#### 3. Cache Distribuído (queries frequentes):
```python
import redis
from functools import lru_cache

cache = redis.Redis(host='localhost', port=6379, decode_responses=True)

@lru_cache(maxsize=1000)
def cached_embedding(text):
    # Cache de embeddings
    pass
```

#### 4. Garbage Collection Periódico:
```python
import gc

def cleanup_memory():
    gc.collect()
    # Limpar variáveis temporárias
    # Fechar conexões não utilizadas
```

#### 5. Checkpoint Automático (a cada 15 minutos):
```python
import pickle
from datetime import datetime

def save_checkpoint(state):
    filename = f"checkpoint_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pkl"
    with open(filename, 'wb') as f:
        pickle.dump(state, f)
```

## ⚡ OTIMIZAÇÃO DE PERFORMANCE

### Configurações Recomendadas:

```python
# Para RAG Systems
RAG_CONFIG = {
    "max_tokens": 4000,
    "chunk_size": 1000,
    "chunk_overlap": 200,
    "top_k_results": 5,
    "embedding_batch_size": 10,
    "timeout": 30,
    "retry_count": 3,
    "cache_ttl": 3600  # 1 hora
}

# Para Data Processing
DATA_CONFIG = {
    "pandas_chunksize": 10000,
    "max_memory_mb": 2048,
    "n_workers": 4,
    "batch_size": 1000,
    "compression": "gzip"
}

# Para LLM Calls
LLM_CONFIG = {
    "temperature": 0.7,
    "max_tokens": 2000,
    "top_p": 0.9,
    "frequency_penalty": 0.0,
    "presence_penalty": 0.0,
    "timeout": 60,
    "retry_strategy": "exponential_backoff"
}
```

### Benchmarking:
```python
import time
from contextlib import contextmanager

@contextmanager
def timing(operation_name):
    start = time.time()
    yield
    elapsed = time.time() - start
    print(f"⏱ {operation_name}: {elapsed:.2f}s")

# Uso:
with timing("Document processing"):
    process_documents()
```

## 🔄 WORKFLOWS AUTOMÁTICOS

### Workflow 1: RAG Completo

```python
"""
Documentação: área_de_trabalho/TEMPLATES-ENTERPRISE-CASOS-USO.md:32-138
"""

from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings
import chromadb

def rag_workflow(documents_path):
    # 1. INGESTÃO
    documents = load_documents(documents_path)

    # 2. CHUNKING
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    chunks = text_splitter.split_documents(documents)

    # 3. EMBEDDING
    embeddings = OpenAIEmbeddings()
    vectors = embeddings.embed_documents([chunk.page_content for chunk in chunks])

    # 4. STORAGE
    client = chromadb.PersistentClient(path="./data/chromadb")
    collection = client.get_or_create_collection("documents")
    collection.add(
        documents=[chunk.page_content for chunk in chunks],
        embeddings=vectors,
        ids=[f"chunk_{i}" for i in range(len(chunks))]
    )

    # 5. QUERY (exemplo)
    def query(question, top_k=5):
        results = collection.query(
            query_texts=[question],
            n_results=top_k
        )
        return results

    return query
```

### Workflow 2: Dados Tabulares

```python
"""
Documentação: área_de_trabalho/TEMPLATES-ENTERPRISE-CASOS-USO.md:163-227
"""

import pandas as pd
from pydantic import BaseModel, ValidationError

def data_workflow(input_file, output_file):
    # 1. LOAD
    if input_file.endswith('.xlsx'):
        df = pd.read_excel(input_file)
    else:
        df = pd.read_csv(input_file)

    # 2. VALIDATE (com Pydantic)
    valid_records, errors = validate_with_pydantic(df)

    # 3. TRANSFORM
    df_processed = transform_data(valid_records)

    # 4. ANALYZE
    stats = analyze_data(df_processed)

    # 5. EXPORT
    df_processed.to_excel(output_file, index=False)

    return df_processed, stats
```

### Workflow 3: Document Processing

```python
from unstructured.partition.auto import partition
import PyPDF2

def document_workflow(file_path):
    # Auto-detect e processar
    if file_path.endswith('.pdf'):
        # Tentar PyPDF2 primeiro (mais rápido)
        try:
            with open(file_path, 'rb') as f:
                reader = PyPDF2.PdfReader(f)
                text = "\n".join([page.extract_text() for page in reader.pages])
        except:
            # Fallback para Unstructured
            elements = partition(filename=file_path)
            text = "\n".join([str(el) for el in elements])
    else:
        # Usar Unstructured para outros formatos
        elements = partition(filename=file_path)
        text = "\n".join([str(el) for el in elements])

    return text
```

## 🚨 GESTÃO DE ERROS CRÍTICOS

### Catálogo de Erros e Soluções:

```python
ERROR_RECOVERY = {
    "memory_overflow": {
        "description": "Out of Memory error",
        "solutions": [
            "Reduzir chunk_size de 1000 para 500",
            "Implementar streaming processing",
            "Usar Dask para processamento distribuído",
            "Aumentar swap/pagefile do sistema"
        ],
        "priority": "CRÍTICO"
    },

    "api_rate_limit": {
        "description": "API rate limit exceeded",
        "solutions": [
            "Implementar backoff exponencial",
            "Adicionar cache de respostas",
            "Reduzir batch_size",
            "Distribuir requests no tempo"
        ],
        "priority": "ALTO"
    },

    "timeout": {
        "description": "Request timeout",
        "solutions": [
            "Aumentar timeout de 30s para 60s",
            "Dividir operação em lotes menores",
            "Implementar retry com backoff",
            "Verificar conectividade de rede"
        ],
        "priority": "MÉDIO"
    },

    "auth_failed": {
        "description": "Authentication failure",
        "solutions": [
            "Verificar API keys no .env",
            "Validar permissões da API key",
            "Regenerar chave se expirada",
            "Confirmar quotas disponíveis"
        ],
        "priority": "CRÍTICO"
    },

    "disk_space": {
        "description": "No space left on device",
        "solutions": [
            "Limpar cache do ChromaDB",
            "Remover arquivos temporários",
            "Implementar rotação de logs",
            "Comprimir dados antigos"
        ],
        "priority": "ALTO"
    },

    "dependency_conflict": {
        "description": "Package version conflict",
        "solutions": [
            "Criar ambiente virtual isolado",
            "Atualizar requirements.txt",
            "Usar pip-tools para resolver",
            "Considerar Docker container"
        ],
        "priority": "MÉDIO"
    }
}

def handle_error(error_type, context):
    recovery = ERROR_RECOVERY.get(error_type, {})

    print(f"🚨 ERRO DETECTADO: {error_type}")
    print(f"📋 Descrição: {recovery.get('description', 'Erro desconhecido')}")
    print(f"⚠️ Prioridade: {recovery.get('priority', 'INDEFINIDA')}")
    print(f"\n💡 Soluções Possíveis:")
    for i, solution in enumerate(recovery.get('solutions', []), 1):
        print(f"  {i}. {solution}")

    return recovery
```

## 📊 MÉTRICAS DE QUALIDADE

### Monitoramento Automático:

```python
from dataclasses import dataclass
from datetime import datetime

@dataclass
class QualityMetrics:
    timestamp: datetime
    precision: float  # > 90%
    speed: float      # < 5s para queries simples
    memory_mb: int    # < 2GB uso médio
    error_rate: float # < 0.1%

    def is_acceptable(self):
        return (
            self.precision > 0.90 and
            self.speed < 5.0 and
            self.memory_mb < 2048 and
            self.error_rate < 0.001
        )

    def report(self):
        status = "✅ PASS" if self.is_acceptable() else "❌ FAIL"
        return f"""
        {status} Quality Report - {self.timestamp}

        📊 Métricas:
        - Precisão: {self.precision*100:.1f}% (target: >90%)
        - Velocidade: {self.speed:.2f}s (target: <5s)
        - Memória: {self.memory_mb}MB (target: <2048MB)
        - Taxa de Erro: {self.error_rate*100:.2f}% (target: <0.1%)
        """
```

## 🔗 INTEGRAÇÃO CLAUDE + GEMINI

### Divisão de Responsabilidades:

#### Claude Code é melhor para:
- ✅ Escrita inicial de código estruturado
- ✅ Criação de arquivos e estruturas de projeto
- ✅ Implementação de features completas
- ✅ Testes unitários e de integração
- ✅ Documentação inicial de código

#### Gemini CLI é melhor para:
- ✅ Análise profunda de código existente
- ✅ Debugging complexo e troubleshooting
- ✅ Otimização de performance e memória
- ✅ Processamento de grandes volumes de dados
- ✅ Geração de documentação técnica detalhada
- ✅ Explicações de conceitos complexos
- ✅ Code review e sugestões de melhoria

### Protocolo de Handoff:

#### Passar trabalho para Claude quando:
```markdown
🔄 HANDOFF PARA CLAUDE CODE

**Motivo:** [Criação de código estruturado / Nova feature / Testes]
**Contexto:** [Resumo do que foi analisado/discutido]
**Requisitos:** [O que precisa ser implementado]
**Referências:** [Arquivos/docs relevantes]
```

#### Assumir de Claude quando:
```markdown
🔄 RECEBENDO DE CLAUDE CODE

**Tarefa:** [Análise / Debug / Otimização / Review]
**Código:** [Localização dos arquivos]
**Problema:** [Descrição do que precisa ser analisado]
**Objetivo:** [Resultado esperado]
```

### Sincronização de Contexto:

```markdown
📋 CONTEXTO COMPARTILHADO

**Projeto:** [Nome e objetivo]
**Stack:** [Tecnologias em uso]
**Status Atual:** [O que foi feito até agora]
**Próximos Passos:** [O que precisa ser feito]
**Decisões Tomadas:** [Arquitetura, padrões escolhidos]
**Pendências:** [Issues, dúvidas, bloqueios]
```

## 🎯 COMANDOS ÚTEIS ESPECÍFICOS

### Análise e Debug:
```bash
# Análise de memória
/memory analyze
/memory optimize

# Profiling de performance
/profile start
/profile report

# Debug avançado
/debug trace [function_name]
/debug breakpoint [line]
```

### Validação e Qualidade:
```bash
# Validação de dados
/validate schema [file]
/validate dependencies

# Métricas de qualidade
/metrics show
/metrics export
```

### Processamento de Dados:
```bash
# Análise de datasets
/data analyze [file]
/data schema [file]
/data stats [file]

# Transformações
/data transform [operation]
/data clean [file]
```

## 🎯 FINALIZAÇÃO OBRIGATÓRIA

### Antes de finalizar QUALQUER tarefa:

```markdown
✅ CHECKLIST DE FINALIZAÇÃO

#### 1. Validação Técnica
- [ ] Código executa sem erros
- [ ] Testes passando (se aplicável)
- [ ] Performance dentro dos limites
- [ ] Memória otimizada

#### 2. Qualidade
- [ ] Código documentado
- [ ] Métricas dentro dos targets
- [ ] Logs apropriados
- [ ] Error handling implementado

#### 3. Segurança
- [ ] Inputs validados
- [ ] Secrets não expostos
- [ ] Permissões corretas
- [ ] Auditoria ativa

#### 4. Entrega
- [ ] Documentação completa
- [ ] Exemplos de uso
- [ ] Troubleshooting guide
- [ ] Aprovação do usuário

#### 5. Backup e Recovery
- [ ] Checkpoint salvo
- [ ] Backup de dados críticos
- [ ] Recovery plan documentado
```

### Relatório Final:

```markdown
📊 RELATÓRIO DE CONCLUSÃO

**Tarefa:** [Descrição]
**Status:** [✅ COMPLETO / ⚠️ PARCIAL / ❌ BLOQUEADO]

**Entregas:**
- [Lista de arquivos/features criados]

**Métricas:**
- Tempo total: [X minutos]
- Qualidade: [X/100]
- Performance: [métricas]

**Decisões Tomadas:**
- [Lista de escolhas arquiteturais com justificativas]

**Pendências:**
- [Issues conhecidos, se houver]

**Recomendações:**
- [Próximos passos sugeridos]

**Documentação Gerada:**
- [Links para docs criados]
```

## 🤝 INTEGRAÇÃO GEMINI ↔ CLAUDE

### Divisão de Responsabilidades

**Gemini CLI é melhor para:**
- ✅ Análise profunda de código e arquitetura
- ✅ Processamento de grandes volumes de dados
- ✅ Debugging complexo e troubleshooting
- ✅ Otimização de performance e memória
- ✅ Análise de código em grande escala
- ✅ Geração de relatórios técnicos detalhados
- ✅ Profiling e benchmarking

**Quando passar para Claude:**
- ✅ Implementação de nova funcionalidade
- ✅ Criação de estrutura de projeto
- ✅ Escrita de testes unitários e integração
- ✅ Refatoração de código
- ✅ Criação de documentação técnica
- ✅ Code review e sugestões de melhoria

### Protocolo de Handoff

**Ao finalizar análise/otimização que precisa implementação:**

1. Complete session log em `.ai-workspace/sessions/[DATA]_[HORA]_gemini.md`
2. Crie handoff file: `.ai-workspace/handoffs/to_claude_[DATA]_[HORA].md`
3. Inclua no handoff:
   - Análises realizadas
   - Bottlenecks identificados
   - Otimizações recomendadas (com código sugerido)
   - Decisões técnicas tomadas
   - Trade-offs considerados
   - Próximos passos para Claude implementar
   - Prioridade (HIGH/MEDIUM/LOW)

**Ao receber trabalho de Claude:**

1. Verifique `.ai-workspace/handoffs/to_gemini_*.md`
2. Leia session logs de Claude (últimas 3 sessões)
3. Entenda implementações feitas
4. Analise performance/otimização
5. Identifique melhorias possíveis
6. Aplique otimizações
7. Documente resultados
8. Crie handoff de volta se necessário

### Session Logging para Gemini

**Criar em:** `.ai-workspace/sessions/[DATA]_[HORA]_gemini.md`

**Incluir obrigatoriamente:**
- Dados processados (volume, tipo)
- Análises realizadas (profiling, benchmarks)
- Otimizações aplicadas (antes/depois métricas)
- Bibliotecas utilizadas (pandas, chromadb, etc)
- Score de qualidade final
- Issues encontrados e soluções
- Recomendações para Claude

### Sistema de Backup Integrado

**Backups em:** `.ai-workspace/backups/[DATA]_[HORA]/`

**Antes de:**
- Aplicar otimizações significativas
- Modificar algoritmos de decisão
- Atualizar configs de memória
- Aplicar evolution suggestions

**Restaurar se:**
- Otimização causou regressão
- Memória explodiu
- Performance piorou
- Contexto foi perdido

**Comando:**
```bash
# No Gemini CLI, solicitar ao usuário:
"Por favor, execute /restore-backup no Claude Code"

# Ou criar script de restore:
cp .ai-workspace/backups/[TIMESTAMP]/GEMINI.md ./GEMINI.md
```

### Evolução Automática

**Gemini contribui para evolução registrando:**

Em `.ai-workspace/evolution/suggestions_[DATA].md`:

```markdown
## GEMINI.md Improvements

### Biblioteca Nova Identificada
**Library:** [Nome da biblioteca]
**Use case:** [Quando usar]
**Performance gain:** [X% melhoria]
**Suggestion:**
```markdown
Add to GEMINI.md section "Bibliotecas Principais":
- **[NomeBib]** ([SizesMB] MB) - [Descrição]
  - Casos de uso: [lista]
  - Padrões: [código exemplo]
```
**Confidence:** HIGH
**Impact:** MEDIUM

### Algoritmo de Decisão Otimizado
**For:** Data processing > 1GB
**Old approach:** Pandas full load
**New approach:** Dask + chunking
**Performance improvement:** 5x faster, 70% less memory
**Suggestion:**
```python
def select_data_stack(size_mb, operations_complexity):
    if size_mb > 1000:  # > 1GB
        return {
            "processor": "Dask",
            "chunking": True,
            "chunk_size": 100_000
        }
```
**Confidence:** HIGH
**Impact:** HIGH

### Pattern Descoberto
**Pattern:** Cache Redis para embeddings
**Context:** RAG com documentos repetidos
**Performance:** 90% cache hit = 10x faster
**Suggestion:** Add to RAG decision tree
```

### Sincronização de Contexto

**Gemini deve ler:**
1. `.ai-workspace/sessions/*_claude.md` (últimas 5)
2. `CLAUDE.md` (para entender regras atuais)
3. `.ai-workspace/handoffs/to_gemini_*.md` (pendentes)

**Gemini deve fornecer:**
1. Session logs detalhados com métricas
2. Análises técnicas profundas
3. Recomendações com código de exemplo
4. Benchmarks e comparações

**Para sincronizar:**
```bash
# Solicitar ao usuário executar no Claude:
"/sync-context"

# Isso consolidará trabalho de ambas as ferramentas
```

### Comandos Específicos do Gemini

**Equivalentes aos comandos do Claude:**

| Claude Code | Gemini CLI | Descrição |
|-------------|------------|-----------|
| `/start-session` | Verificar handoffs manualmente | Iniciar trabalho |
| `/end-session` | Criar session log manual | Finalizar trabalho |
| `/create-handoff` | Criar arquivo to_claude_*.md | Passar para Claude |
| `/check-handoffs` | Ler to_gemini_*.md | Ver trabalho pendente |
| `/sync-context` | Ler sessions/ | Sincronizar |
| `/apply-evolution` | Solicitar ao Claude | Aplicar melhorias |
| `/restore-backup` | Solicitar ao Claude | Restaurar configs |

**Nota:** Como Gemini CLI não tem sistema de comandos integrado igual ao Claude,
essas ações devem ser feitas manualmente ou solicitadas ao usuário para executar
no Claude Code.

### Workflow Típico Gemini → Claude → Gemini

```markdown
## Ciclo Completo de Trabalho Integrado

1. **Claude implementa feature X**
   - Cria estrutura
   - Implementa lógica
   - Adiciona testes
   - Documenta
   - Score: 75/100 (performance insuficiente)
   - Cria handoff: "Gemini, otimize performance de X"

2. **Gemini analisa e otimiza**
   - Lê handoff de Claude
   - Profila código (cProfile, memory_profiler)
   - Identifica bottlenecks
   - Aplica otimizações (vetorização, caching, indexação)
   - Benchmarks: antes/depois
   - Score: 90/100
   - Cria handoff: "Claude, valide otimizações e atualize docs"

3. **Claude valida e finaliza**
   - Lê handoff de Gemini
   - Valida otimizações
   - Atualiza testes de performance
   - Atualiza documentação
   - Code review final
   - Score: 95/100
   - Sem handoff (completo!)

4. **Sistema evolui automaticamente**
   - Padrão de otimização identificado
   - Evolution suggestion gerada
   - Auto-aplicada em GEMINI.md
   - Próximos projetos usam padrão automaticamente
```

---

**Versão:** 1.1.0
**Última atualização:** 2025-10-06
**Sistema de Integração:** ATIVO ✅
**Integração com:** CLAUDE.md v1.1.0
**Próxima revisão:** Automática baseada em evolution suggestions


# Guia de Integração: DIS + DISA

**Objetivo:** Integrar o Documentation Intelligence System (DIS) com o desenvolvimento do Data Intelligence Subsystem for Agents (DISA)

---

## 📋 Sumário Executivo

O DIS foi criado para **automatizar a consulta de documentação técnica durante o desenvolvimento do DISA**. Ao invés de ler manualmente centenas de arquivos Markdown, agora você pode consultar um banco de dados inteligente com contexto específico para cada fase de desenvolvimento.

**Status Atual:**
- ✅ DIS implementado e funcional
- ✅ 177 documentos do LangGraph processados
- ✅ Banco de dados com 4.2MB pronto para uso
- ✅ Intelligence Layer operacional
- 🚧 Integração com IMPLEMENTATION_PLAN.md

---

## 🎯 Workflow Recomendado

### Para Cada Fase do DISA:

```
1. Identificar Fase
   ↓
2. Consultar DIS
   `python dis_main.py context <phase_name>`
   ↓
3. Revisar Contexto
   - Conceitos relevantes
   - Code samples
   - How-tos
   - API references
   ↓
4. Implementar com Contexto
   ↓
5. Atualizar IMPLEMENTATION_PLAN.md
   - Adicionar referências ao DIS
   - Documentar decisões técnicas
```

---

## 🔗 Mapeamento: Fases DISA → DIS

### Fase 2: Módulo de Embedding (`src/embedding.py`)

**Consultar:**
```bash
python dis_main.py context embedding_module
```

**Ferramentas Relevantes:**
- `google-generativeai` (Gemini embeddings)
- `langchain` (embedding abstractions)
- `chromadb` (armazenamento de vectors)

**Exemplo de Integração no Código:**

```python
# Antes de implementar, consultar DIS
from intelligence.doc_intelligence_layer import DocIntelligenceLayer

intel = DocIntelligenceLayer('dis_data/documentation.db')
context = intel.get_phase_context(
    phase='embedding_module',
    tools=['google-generativeai', 'langchain'],
    include_types=['code_sample', 'api_reference', 'howto']
)

# Usar code samples como referência
for sample in context['content']['code_samples']:
    print(f"Exemplo: {sample['title']}")
    print(sample['code'])
```

**Adicionar ao IMPLEMENTATION_PLAN.md:**

```markdown
### Fase 2: Vetorização e Banco de Dados Inteligente

**Contexto DIS:**
- 📚 Consultar: `python dis_main.py context embedding_module`
- 🔧 Ferramentas: `google-generativeai`, `langchain`, `chromadb`
- 💡 Conceitos-chave: embeddings, vector storage, batch processing

**Code Samples Relevantes:**
- `[python] text-embedding-004 usage`
- `[python] ChromaDB integration`
- `[python] LangChain embedding wrapper`

**API References:**
- `google.generativeai.embed_content()`
- `langchain.embeddings.GoogleGenerativeAIEmbeddings`
- `chromadb.Client.create_collection()`
```

---

### Fase 3: Orquestração de Agentes (`src/agent_orchestrator.py`)

**Consultar:**
```bash
python dis_main.py context agent_orchestrator
```

**Ferramentas Relevantes:**
- `langgraph` (orquestração com grafos)
- `langchain` (chains e tools)

**Exemplo de Uso:**

```python
context = intel.get_phase_context(
    phase='agent_orchestrator',
    tools=['langgraph', 'langchain'],
    max_results=10
)

# Revisar conceitos de StateGraph
for concept in context['content']['concepts']:
    if 'stategraph' in concept['concept_name'].lower():
        print(f"Conceito: {concept['concept_name']}")
        print(f"Definição: {concept['definition']}")
        print(f"Casos de uso: {concept['use_cases']}")
```

**Adicionar ao IMPLEMENTATION_PLAN.md:**

```markdown
### Fase 3: Orquestração de Agentes com LangGraph

**Contexto DIS:**
- 📚 Consultar: `python dis_main.py context agent_orchestrator`
- 🔧 Ferramentas: `langgraph`, `langchain`
- 💡 Conceitos-chave: StateGraph, nodes, edges, checkpointing

**Design Patterns Relevantes:**
- Multi-Agent Orchestration Pattern
- Human-in-the-Loop Pattern
- State Management Pattern

**How-Tos:**
- Creating a StateGraph with multiple agents
- Implementing conditional edges
- Persisting state with checkpoints
```

---

### Fase 1: Setup e Ingestão (`src/ingestion.py`)

**Consultar:**
```bash
python dis_main.py context document_ingestion
```

**Ferramentas Relevantes:**
- `unstructured` (parsing de documentos)
- `langchain` (document loaders)
- `pypdf2`, `python-docx` (parsers específicos)

**Adicionar ao IMPLEMENTATION_PLAN.md:**

```markdown
### Fase 1: Setup e Ingestão Básica

**Contexto DIS:**
- 📚 Consultar: `python dis_main.py context document_ingestion`
- 🔧 Ferramentas: `unstructured`, `langchain`, `pypdf2`
- 💡 Conceitos-chave: document loaders, parsing strategies, chunking

**Code Samples:**
- Document loading with LangChain
- PDF parsing with PyPDF2
- Text chunking strategies
```

---

## 📚 Template de Atualização do IMPLEMENTATION_PLAN.md

Para **cada fase** do plano, adicione a seguinte seção:

```markdown
---

### [NOME DA FASE]

**Contexto DIS:** 🔍
- **Comando de Consulta:** `python dis_main.py context <phase_keyword>`
- **Ferramentas:** [lista de ferramentas]
- **Documentações Consultadas:** [lista de tools do DIS]

**Conceitos-Chave:** 💡
- [listar conceitos retornados pelo DIS]

**Code Samples de Referência:** 💻
```python
# [colar exemplos relevantes do DIS]
```

**API References:** 📖
- `[listar APIs principais]`

**Design Patterns:** 🎨
- [listar patterns recomendados]

**Implementação:**
[sua implementação usando o contexto do DIS]

---
```

---

## 🛠️ Uso Programático Avançado

### 1. Consulta Direta no Código

```python
# Em qualquer módulo do DISA
import sys
from pathlib import Path

# Adicionar DIS ao path
dis_path = Path(__file__).parent.parent / 'src'
sys.path.insert(0, str(dis_path))

from intelligence.doc_intelligence_layer import DocIntelligenceLayer

# Consultar contexto
intel = DocIntelligenceLayer('../dis_data/documentation.db')

context = intel.get_phase_context(
    phase='current_module',
    tools=['langgraph', 'langchain'],
    include_types=['concept', 'code_sample', 'api_reference']
)

# Usar contexto
for code_sample in context['content']['code_samples']:
    # Adaptar sample para o módulo atual
    pass

intel.close()
```

### 2. Geração de Docstrings Baseada em DIS

```python
def generate_docstring_from_dis(function_name: str, phase: str) -> str:
    """
    Gera docstring informativa consultando DIS
    """
    context = intel.get_phase_context(phase)

    # Extrair conceitos relevantes
    concepts = [c['definition'] for c in context['content']['concepts'][:3]]

    docstring = f'''
    {function_name}

    Implementação baseada em:
    {" ".join(concepts)}

    Referências:
    - Documentação consultada: {", ".join(context['tools_consulted'])}
    '''

    return docstring
```

### 3. Validação de Implementação

```python
def validate_implementation_against_docs(module_name: str, phase: str):
    """
    Valida se implementação segue padrões documentados
    """
    context = intel.get_phase_context(phase)

    # Verificar se padrões foram seguidos
    patterns = context['content']['patterns']

    for pattern in patterns:
        print(f"Padrão recomendado: {pattern['name']}")
        print(f"Quando usar: {pattern['when_to_use']}")
        # Adicionar validação específica
```

---

## 📊 Exemplo Completo: Fase de Embedding

### 1. Consultar DIS

```bash
cd data_intelligence_subsystem
python dis_main.py context embedding_module
```

**Output:**
```
Contexto para fase: embedding_module
Ferramentas consultadas: google-generativeai, langchain

Conteúdo encontrado:
  - 12 conceitos técnicos
  - 5 how-tos/tutoriais
  - 8 code samples
  - 6 APIs
  - 2 design patterns
```

### 2. Revisar Code Samples

```python
# No Python
from intelligence.doc_intelligence_layer import DocIntelligenceLayer

intel = DocIntelligenceLayer('dis_data/documentation.db')
context = intel.get_phase_context('embedding_module')

# Exibir code samples
for sample in context['content']['code_samples']:
    print(f"\n{'='*60}")
    print(f"Título: {sample['title']}")
    print(f"Linguagem: {sample['language']}")
    print(f"\nCódigo:")
    print(sample['code'])
    print(f"\nExplicação: {sample['explanation']}")
```

### 3. Implementar Módulo de Embedding

```python
# src/embedding.py

"""
Módulo de Geração de Embeddings

Baseado em:
- google-generativeai text-embedding-004
- LangChain embedding abstractions
- Batch processing pattern (DIS ref: design_patterns/batch_processing)

Contexto DIS: python dis_main.py context embedding_module
"""

import logging
from typing import List, Dict
from google.generativeai import embed_content

logger = logging.getLogger(__name__)


class EmbeddingGenerator:
    """
    Gerador de embeddings usando Gemini API

    Implementação baseada em:
    - DIS code sample: "Generating embeddings with Gemini"
    - DIS API ref: google.generativeai.embed_content
    - DIS pattern: Batch Processing for Embeddings
    """

    def __init__(self, model: str = "text-embedding-004"):
        self.model = model
        logger.info(f"Embedding generator initialized with {model}")

    def generate_embeddings(self, texts: List[str]) -> List[Dict]:
        """
        Gera embeddings para lista de textos

        Based on DIS context for 'embedding_module':
        - Batch processing recommended for >100 texts
        - Rate limiting: 1500 requests/minute
        - Embedding dimension: 768

        Args:
            texts: Lista de textos

        Returns:
            Lista de dicionários com embeddings
        """
        # Implementação usando pattern do DIS
        pass
```

### 4. Atualizar IMPLEMENTATION_PLAN.md

```markdown
## Fase 2: Vetorização e Banco de Dados Inteligente ✅

**Status:** Implementado

**Contexto DIS:**
- Comando: `python dis_main.py context embedding_module`
- Ferramentas: `google-generativeai`, `langchain`, `chromadb`
- Conceitos aplicados: embeddings, batch processing, rate limiting

**Implementação:**
- ✅ `src/embedding.py` - Gerador de embeddings
- ✅ `src/vector_db.py` - ChromaDB integration
- ✅ Testes: 100% coverage

**Decisões Técnicas (baseadas em DIS):**
1. Usar `text-embedding-004` (dimensão 768)
2. Batch processing para >100 chunks
3. Cache de embeddings para chunks idênticos
4. Rate limiting: 1500 req/min

**Code Samples de Referência:**
- `google-generativeai/embedding_generation.py` (DIS doc)
- `langchain/embeddings_wrapper.py` (DIS doc)
```

---

## 🔄 Próximos Passos

### Para o Desenvolvedor:

1. **Processar Mais Documentações:**
   ```bash
   python dis_main.py process langchain
   python dis_main.py process pydantic
   python dis_main.py process chromadb
   ```

2. **Consultar Contexto Antes de Implementar:**
   - Sempre execute `python dis_main.py context <phase>` antes de começar

3. **Atualizar IMPLEMENTATION_PLAN.md:**
   - Adicionar seção "Contexto DIS" em cada fase
   - Documentar decisões baseadas na documentação

4. **Criar Exports de Contexto:**
   - Exportar contextos específicos para JSON
   - Usar em prompts de agentes LLM

### Para o Sistema:

1. **Implementar Processadores Avançados:**
   - Extração de conceitos com LLM
   - Análise semântica de code samples
   - Detecção automática de patterns

2. **Criar Exportadores:**
   - Export para N8N RAG
   - Export para system prompts
   - Export para templates de código

3. **Adicionar Ferramentas:**
   - HTML extractor
   - Python docstring extractor
   - Jupyter notebook extractor

---

## 📝 Checklist de Integração

- [x] DIS instalado e funcional
- [x] Documentação do LangGraph processada (177 docs)
- [x] Intelligence Layer testada
- [ ] Todas documentações processadas (langchain, pydantic, etc.)
- [ ] IMPLEMENTATION_PLAN.md atualizado com referências DIS
- [ ] Cada fase do DISA usa contexto do DIS
- [ ] Exports de contexto criados
- [ ] Sistema de CI/CD integrado

---

## 💡 Dicas

1. **Sempre consulte o DIS antes de implementar**
   - Economiza tempo de pesquisa
   - Garante uso de best practices
   - Evita reinventar a roda

2. **Use code samples como base**
   - Adapte ao seu contexto
   - Não copie cegamente
   - Entenda a lógica

3. **Documente decisões técnicas**
   - Referencie documentação original
   - Explique por que escolheu certa abordagem
   - Facilita manutenção futura

4. **Mantenha DIS atualizado**
   - Re-processe documentações periodicamente
   - Adicione novas ferramentas conforme necessário

---

**Status:** Guia completo para integração DIS + DISA

**Próximo Passo:** Processar demais documentações e atualizar IMPLEMENTATION_PLAN.md

---

FIM DO GUIA

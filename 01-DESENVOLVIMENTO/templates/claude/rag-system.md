# CLAUDE.md - AI DevTools V2 Auto-Configurator

## 🚀 Análise do Projeto: Sistema RAG

Este projeto foi identificado como um **Sistema de Retrieval-Augmented Generation (RAG)**. Este arquivo foi gerado para fornecer um contexto inicial e um plano de ação para o desenvolvimento com o agente Claude.

---

## 🛠️ Stack de Tecnologias Detectado

*   **Linguagens:** `{LINGUAGENS}`
*   **Frameworks:** `{FRAMEWORKS}`
*   **Bancos de Dados:** `{DATABASES}`
*   **Complexidade Estimada:** `{COMPLEXIDADE}`

---

## 🏛️ Arquitetura Proposta

Com base nas tecnologias detectadas, a seguinte arquitetura é recomendada para este sistema RAG:

1.  **API (Interface):**
    *   Utilizar **FastAPI** (se detectado) para criar endpoints RESTful para ingestão de dados e para realizar as buscas semânticas.
    *   Endpoints sugeridos: `/ingest`, `/query`.

2.  **Orquestração (Core Logic):**
    *   Utilizar **LangChain** para construir a cadeia de RAG.
    *   A cadeia deve incluir:
        *   Um `Retriever` configurado para o banco de vetores.
        *   Um `PromptTemplate` para formatar a pergunta do usuário com o contexto recuperado.
        *   Um `LLM` (Large Language Model) para gerar a resposta final.

3.  **Banco de Vetores (Memória):**
    *   Utilizar **ChromaDB** (se detectado) para armazenar os embeddings dos documentos.
    *   O processo de ingestão deve lidar com a fragmentação de documentos (`chunking`) e a geração de embeddings.

4.  **Processamento de Dados:**
    *   Utilizar **Pandas** (se detectado) para pré-processamento e limpeza de dados antes da ingestão.

---

## ✅ Checklist de Desenvolvimento (Próximos Passos)

### Fase 1: Setup e Ingestão de Dados

- [ ] **1.1:** Configurar o ambiente virtual e instalar as dependências.
- [ ] **1.2:** Implementar o script de ingestão de dados (`ingest.py`).
    - [ ] Ler os documentos fonte.
    - [ ] Fragmentar os documentos em pedaços (`chunks`).
    - [ ] Gerar embeddings para cada `chunk`.
    - [ ] Armazenar os `chunks` e seus embeddings no ChromaDB.
- [ ] **1.3:** Criar testes unitários para o processo de ingestão.

### Fase 2: Implementação da Cadeia RAG

- [ ] **2.1:** Implementar a lógica de recuperação (`retriever`).
    - [ ] Conectar ao ChromaDB.
    - [ ] Implementar a função que busca os `chunks` mais relevantes para uma dada pergunta.
- [ ] **2.2:** Construir a cadeia LangChain (`qa_chain.py`).
    - [ ] Definir o `PromptTemplate`.
    - [ ] Integrar o `retriever` e o `LLM`.
- [ ] **2.3:** Criar testes para a cadeia RAG, mockando o LLM e o retriever.

### Fase 3: API e Interface

- [ ] **3.1:** Desenvolver a API com FastAPI.
    - [ ] Criar o endpoint `/query` que recebe uma pergunta e retorna a resposta da cadeia RAG.
    - [ ] Criar o endpoint `/ingest` para acionar o processo de ingestão de novos dados.
- [ ] **3.2:** Criar testes de integração para a API.

---

## ⚙️ Como Executar e Testar

*   **Para iniciar o servidor da API:**
    ```bash
    uvicorn src.main:app --reload
    ```

*   **Para executar os testes:**
    ```bash
    pytest
    ```

*   **Para ingerir novos dados (exemplo):**
    ```bash
    python scripts/ingest.py --source ./data/my_docs
    ```

---
*Este arquivo foi gerado automaticamente pela AI DevTools V2.*

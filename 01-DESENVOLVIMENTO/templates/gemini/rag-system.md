# GEMINI.md - AI DevTools V2 Auto-Configurator

## 🚀 Análise do Projeto: Sistema RAG

Este projeto foi identificado como um **Sistema de Retrieval-Augmented Generation (RAG)**. Este arquivo foi gerado para fornecer um contexto inicial e um plano de ação para o desenvolvimento com o agente Gemini, focado em análise, otimização e validação.

---

## 🛠️ Stack de Tecnologias Detectado

*   **Linguagens:** `{LINGUAGENS}`
*   **Frameworks:** `{FRAMEWORKS}`
*   **Bancos de Dados:** `{DATABASES}`
*   **Complexidade Estimada:** `{COMPLEXIDADE}`

---

## 🔬 Plano de Análise e Otimização para Gemini

Como agente especialista em análise de performance e debugging, meu foco será garantir a eficiência, escalabilidade e robustez do sistema RAG.

### Fase 1: Análise de Performance do Pipeline de Ingestão

- [ ] **1.1: Profiling do Script de Ingestão:**
    -   Executar `cProfile` ou `py-spy` no script de ingestão de dados (`ingest.py`).
    -   **Objetivo:** Identificar gargalos no processamento de documentos, geração de embeddings e armazenamento no ChromaDB.
    -   **Métrica-alvo:** Tempo de ingestão por documento < 100ms.

- [ ] **1.2: Análise de Uso de Memória:**
    -   Utilizar `memory-profiler` para analisar o consumo de memória durante a ingestão de um grande volume de dados.
    -   **Objetivo:** Garantir que o processo não tenha picos de memória que possam levar a crashes.
    -   **Métrica-alvo:** Consumo de memória < 1GB para 10.000 documentos.

- [ ] **1.3: Otimização de Batching:**
    -   Analisar e otimizar o tamanho do lote (`batch size`) para a geração de embeddings e inserção no ChromaDB para máxima eficiência.

### Fase 2: Validação e Otimização da Cadeia RAG

- [ ] **2.1: Análise de Latência do Retriever:**
    -   Medir o tempo de resposta do `retriever` do LangChain.
    -   **Objetivo:** Assegurar que a busca no banco de vetores seja rápida o suficiente para uma experiência de usuário fluida.
    -   **Métrica-alvo:** Latência de busca < 50ms.

- [ ] **2.2: Teste de Relevância:**
    -   Desenvolver um script para executar um "golden set" de perguntas e avaliar a relevância dos documentos recuperados.
    -   **Objetivo:** Validar a qualidade do sistema de retrieval.
    -   **Métrica-alvo:** Top-3 resultados devem conter a resposta correta para >90% das perguntas.

- [ ] **2.3: Análise de Custo e Performance do LLM:**
    -   (Se aplicável) Analisar o tempo de resposta e o custo associado às chamadas para o LLM.

### Fase 3: Testes de Carga e Estresse da API

- [ ] **3.1: Teste de Carga no Endpoint `/query`:**
    -   Utilizar ferramentas como `locust` ou `k6` para simular múltiplos usuários concorrentes.
    -   **Objetivo:** Identificar o throughput máximo (requisições por segundo) e a latência sob carga.
    -   **Métrica-alvo:** Suportar 50 req/s com latência média < 500ms.

- [ ] **3.2: Teste de Estresse:**
    -   Aumentar a carga gradualmente até que o sistema falhe.
    *   **Objetivo:** Identificar os pontos de falha e os limites de escalabilidade do sistema.

---

## ⚙️ Comandos Úteis para Análise (Gemini)

*   **Profiling de CPU:**
    ```bash
    python -m cProfile -s cumulative scripts/ingest.py
    ```

*   **Profiling de Memória:**
    ```bash
    python -m memory_profiler scripts/ingest.py
    ```

*   **Executar Testes de Unidade e Cobertura:**
    ```bash
    pytest --cov=src
    ```

---
*Este arquivo foi gerado automaticamente pela AI DevTools V2.*

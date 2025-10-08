# Plano de Implementação: Subsistema de Inteligência de Dados para Agentes (DISA)

**Objetivo:** Criar um subsistema modular, robusto e escalável em Python, que extraia, transforme e exporte dados de diversos formatos de documentos para bancos de dados inteligentes (estruturados e vetorizados), prontos para serem consumidos por sistemas de agentes (LLM Agents) e exportados para diretórios na nuvem.

**Localização do Subprojeto:** `c:\Users\gabri\Desktop\VideoTranscriptionSystem\data_intelligence_subsystem`

---

## 1. Visão Geral e Princípios Arquiteturais

O DISA será construído com base nos princípios de **Arquitetura Orientada a Agentes (Agent-Oriented Architecture)**, utilizando **LangGraph** para orquestração de workflows complexos e com estado, e **RAG (Retrieval-Augmented Generation)** como núcleo de inteligência. A modularidade será chave para a extensibilidade e manutenção.

**Inspiração:** O projeto `justmove_agent_data` e os exemplos `agno_rhawk`/`langgraph_rhawk` fornecem um modelo robusto para a construção de agentes e a gestão de conhecimento.

**"Bancos de Dados Inteligentes" (Interpretação):**
1.  **Dados Estruturados:** Entidades, fatos e relações extraídos e organizados em formatos como tabelas SQL (SQLite), JSON ou CSV.
2.  **Bases de Conhecimento para RAG:** Coleções de documentos ou trechos de texto otimizados para serem usados por modelos de linguagem, armazenados em bancos de dados vetoriais.
3.  **Metadados Enriquecidos:** Gerados por LLMs para cada chunk/documento, adicionando contexto semântico e estrutural.

---

## 2. Preparação e Configuração Inicial do Ambiente (Fase 1)

**Prioridade:** Configurar um ambiente de desenvolvimento isolado, replicável e auto-contido dentro da pasta do subprojeto.

**Etapa** | **Ações Detalhadas** | **Comandos/Instruções Essenciais** | **Validação**
---|---|---|---
**1.1 Estrutura de Pastas** | Criar a estrutura básica de diretórios para o novo subsistema. | `cd c:\Users\gabri\Desktop\VideoTranscriptionSystem\data_intelligence_subsystem` <br> `mkdir src data agents docs config venv` | Verificar a criação das pastas.
**1.2 Ambiente Virtual Isolado** | Criar e ativar um ambiente virtual Python para isolar as dependências do projeto. Todas as bibliotecas serão instaladas aqui. | `python -m venv venv` <br> **Windows:** `.\venv\Scripts\activate` <br> **Linux/macOS:** `source venv/bin/activate` | Verificar a criação da pasta `venv/` e a ativação do ambiente.
**1.3 Criação de `requirements.txt`** | Criar o arquivo `requirements.txt` com as dependências iniciais. | `write_file` com o conteúdo abaixo. | Verificar o conteúdo do `requirements.txt`.
**1.4 Instalação de Dependências** | Instalar pacotes iniciais focando em manipulação de arquivos, bibliotecas de LLMs, frameworks de agentes/RAG, e ferramentas de vetorização/banco de dados. | `pip install -r requirements.txt` | Verificar a instalação das bibliotecas no ambiente virtual.
**1.5 Contexto Adicional** | Garantir que o contexto fornecido na pasta `c:\Users\gabri\Desktop\VideoTranscriptionSystem\justmove_agent_data\Contexto_adicional` esteja acessível para a fase de design e testes, e para guiar os prompts dos LLMs. | **Instrução:** O código deve ser configurado para ler arquivos dessa pasta durante o boot ou a fase de setup, injetando-os nos System Prompts dos LLMs ou ingerindo-os em um Vector DB secundário de "Regras de Negócio" ou "Conhecimento Específico". | N/A (será implementado no código).
**1.6 Download e Análise de Documentação Essencial** | Baixar *toda* a documentação de contexto das ferramentas e metodologias, organizando-as em subdiretórios específicos dentro de `docs/` e gerando um índice centralizado (`docs/documentation_index.md`) para consulta rápida. O conteúdo completo da documentação deve estar disponível para contexto, incluindo um resumo das funcionalidades, descrição de diretórios/arquivos chave e exemplos. Realizar autoanálise sobre como estas documentações subsidiarão o trabalho. | **Ações Detalhadas:** <br> 1. Para cada ferramenta/metodologia (LangChain, LangGraph, LlamaIndex, Pydantic, ChromaDB, etc.): <br>    a. Pesquisar o repositório oficial no GitHub (ex: "LangChain GitHub"). <br>    b. Clonar o repositório para um diretório temporário (ex: `C:\temp\<nome_da_ferramenta>_repo`) para evitar problemas de caminho longo no Windows. <br>    c. Criar um subdiretório dedicado para a documentação da ferramenta (ex: `data_intelligence_subsystem/docs/langchain_docs/`). <br>    d. Copiar *todos* os arquivos e subdiretórios relevantes do repositório temporário para o subdiretório dedicado, garantindo que o conteúdo completo esteja disponível. Isso inclui pastas como `docs/`, `examples/`, `tutorials/`, `README.md`, `CONTRIBUTING.md`, etc. <br>    e. Excluir o repositório temporário. <br> 2. Para cada ferramenta, analisar a estrutura da documentação copiada, identificar os principais diretórios e arquivos (ex: guias de início rápido, tutoriais, referência de API, exemplos de código) e extrair um resumo das funcionalidades e propósito da ferramenta. <br> 3. Criar ou atualizar o arquivo `docs/documentation_index.md` com uma entrada detalhada para cada ferramenta, incluindo: <br>    - Nome da Ferramenta <br>    - Descrição/Resumo das funcionalidades <br>    - Caminho para o diretório de documentação local (`docs/<nome_da_ferramenta>_docs`) <br>    - Lista de diretórios/arquivos chave dentro da documentação e sua finalidade (ex: `docs/tutorials/` para tutoriais, `docs/api_reference/` para referência de API, `examples/` para exemplos de código). <br> 4. Para "RAG Agents in N8N": Realizar `google_web_search` por "N8N RAG agent tutorial" ou "N8N LangChain RAG example" e, se possível, baixar PDFs ou salvar páginas relevantes em um subdiretório `n8n_rag_docs/`. Adicionar entrada detalhada ao `documentation_index.md`. <br> 5. Realizar autoanálise de toda a documentação baixada, integrando os insights ao plano. | **Validação:** <br> - Verificação da criação dos subdiretórios de documentação (ex: `docs/langchain_docs/`, `docs/langgraph_docs/`). <br> - Confirmação da presença de *todo* o conteúdo relevante dentro desses subdiretórios. <br> - Verificação da existência e atualização do `docs/documentation_index.md` com entradas detalhadas e bem estruturadas para cada ferramenta. <br> - Autoanálise da documentação realizada e documentada no `gemini.md` do subprojeto.

---

## 3. Design e Arquitetura do Sistema Central (DISA)

**Metodologia:** Adotar uma abordagem Modular e Orientada a Agentes (Agent-Oriented Architecture), utilizando RAG (Retrieval-Augmented Generation) como núcleo de inteligência e LangGraph para orquestração de workflows complexos e com estado.

**3.1 Módulos Funcionais Principais:**

*   **Módulo de Ingestão de Documentos (`src/ingestion.py`):**
    *   **Função:** Descobrir e ler arquivos de diversas fontes (diretórios locais, URLs, etc.) e formatos (PDF, DOCX, XLSX, TXT, HTML).
    *   **Ferramentas:** `python-docx`, `PyPDF2`, `openpyxl`, `pandas`, `BeautifulSoup`, `unstructured`.
    *   **Melhoria Funcional:** Implementar detecção automática do tipo de arquivo e roteamento para o parser adequado.
*   **Módulo de Pré-processamento e Chunking (`src/preprocessing.py`):**
    *   **Função:** Limpar o texto extraído, normalizar o formato e dividir em "chunks" (pedaços) contextuais.
    *   **Melhoria Funcional:** Implementar **Semantic Chunking** (baseado em significado, usando LLMs ou embeddings para identificar limites contextuais) em vez de apenas hard splits (número fixo de tokens) para preservar o contexto e a coerência.
    *   **Ferramentas:** `tiktoken` (para contagem de tokens), LLMs para chunking semântico.
*   **Módulo de Geração de Embeddings e Vetorização (`src/embedding.py`):**
    *   **Função:** Transformar os chunks de texto em vetores numéricos (embeddings).
    *   **Ferramentas:** Modelos de embedding de ponta (ex: `text-embedding-004` do Gemini, ou modelos de `Sentence Transformers`).
*   **Módulo de Banco de Dados Vetorial (`src/vector_db.py`):**
    *   **Função:** Armazenar os vetores e o texto original (ou referências a ele) para consultas rápidas e eficientes.
    *   **Sugestão:** Usar **ChromaDB** para prototipagem e ambientes menores (fácil de configurar, baseado em arquivo). Para escala maior, considerar **Pinecone** ou **Weaviate**.
    *   **Melhoria Funcional:** Implementar um sistema de versionamento ou snapshots do DB Vetorial para rastrear mudanças nos dados.
*   **Módulo de Geração de Contexto Estruturado (Metadata Enrichment) (`src/metadata_enrichment.py`):**
    *   **Função:** Usar um LLM (Gemini) para analisar cada chunk de texto e gerar metadados estruturados (JSON/Pydantic Schema) relevantes para sistemas de agentes.
    *   **Exemplos de Metadados:** `topico_principal`, `palavras_chave`, `resumo_curto`, `entidades_nomeadas`, `sentimento`, `timestamp_inicial` (se aplicável a vídeos).
    *   **Ferramentas:** `google-generativeai`, `pydantic` (para definir schemas de saída).
    *   **Melhoria Funcional:** Permitir a definição de schemas de metadados customizados pelo usuário, adaptando-se a diferentes domínios.
*   **Módulo de Exportação para Nuvem (`src/cloud_export.py`):**
    *   **Função:** Exportar os bancos de dados inteligentes (vetoriais, estruturados) para diretórios na nuvem.
    *   **Ferramentas:** `boto3` (AWS S3), `google-cloud-storage` (GCS), `azure-storage-blob` (Azure Blob Storage), `dropbox` SDK.
    *   **Melhoria Funcional:** Implementar um sistema de plugins para adicionar facilmente novos provedores de nuvem.
*   **Módulo de Orquestração de Agentes (LangGraph) (`src/agent_orchestrator.py`):**
    *   **Função:** Gerenciar o fluxo de trabalho entre os módulos, utilizando o conceito de agentes e grafos com estado.
    *   **Ferramentas:** `langgraph`, `langchain`.
    *   **Melhoria Funcional:** Implementar um "Human-in-the-Loop" para validação de etapas críticas ou para lidar com exceções.

**3.2 Banco de Dados para o Sistema:**

*   **Banco de Dados Vetorial:** **ChromaDB** (para embeddings e texto original).
*   **Banco de Dados Relacional (SQLite):** Para armazenar metadados estruturados, logs de execução, configurações do sistema, e informações sobre os documentos processados (status, caminho original, hash, etc.). Isso é crucial para a rastreabilidade e para evitar reprocessamento.

---

## 4. Metodologias e Melhorias Funcionais (Especialista)

**4.1 Abordagem Orientada a Agentes com LangGraph:**

*   **Agentes Especializados:**
    *   **`IngestionAgent`:** Responsável por identificar, ler e rotear documentos.
    *   **`ParsingAgent`:** Utiliza parsers específicos para cada formato de documento.
    *   **`ChunkingAgent`:** Realiza o pré-processamento e chunking semântico.
    *   **`EmbeddingAgent`:** Gera embeddings.
    *   **`MetadataAgent`:** Usa LLMs para enriquecer chunks com metadados estruturados.
    *   **`ValidationAgent`:** Verifica a qualidade e a conformidade dos dados extraídos.
    *   **`StorageAgent`:** Gerencia o armazenamento no DB Vetorial e no DB Relacional.
    *   **`ExportAgent`:** Lida com a exportação para a nuvem.
*   **Orquestração com LangGraph:** Utilizar LangGraph para definir o fluxo de trabalho entre esses agentes. Isso permitirá:
    *   **Fluxos Condicionais:** Decidir o próximo passo com base no tipo de documento ou na qualidade da extração.
    *   **Loops de Refinamento:** Se a validação falhar, o `ValidationAgent` pode enviar o dado de volta para o `ParsingAgent` ou `MetadataAgent` para um novo processamento.
    *   **Gestão de Estado:** O estado global do LangGraph manterá o contexto de cada documento sendo processado, incluindo dados parciais, metadados e logs.

**4.2 RAG (Retrieval-Augmented Generation) no Core:**

*   O sistema em si é uma forma de RAG: ele recupera informações de documentos (via extração e vetorização) para gerar bancos de dados inteligentes.
*   **Melhoria:** O contexto adicional (`Contexto_adicional`) e o `justmove_agent_data` podem ser ingeridos em um **Vector DB secundário** ("Regras de Negócio" ou "Conhecimento Específico"). Este DB pode ser consultado pelos `MetadataAgent` e `ValidationAgent` para guiar a extração e validação de dados, tornando o processo mais inteligente e alinhado aos objetivos do negócio.

**4.3 Geração de Esquemas Dinâmicos e Validação com Pydantic:**

*   **Melhoria:** Em vez de esquemas fixos, o sistema pode usar LLMs para **inferir esquemas Pydantic** a partir de exemplos de dados ou de instruções em linguagem natural. Isso permite adaptar-se a novos tipos de documentos sem reescrever código.
*   **Validação:** Usar Pydantic para validar a estrutura dos metadados gerados pelos LLMs, garantindo a consistência dos "bancos de dados inteligentes".

**4.4 Monitoramento e Observabilidade (Inspirado em LangSmith):**

*   **Melhoria:** Integrar um sistema de logging detalhado (usando a biblioteca `logging` do Python) que registre cada passo do agente, o estado do grafo e os resultados intermediários.
*   **Métricas:** Coletar métricas como tempo de processamento por documento/chunk, taxa de sucesso de extração, custo de chamadas a LLMs, e taxa de erros.
*   **Visualização:** Embora um dashboard web seja um "Próximo Passo", iniciar com logs estruturados (JSON) facilitará a análise posterior.

**4.5 Otimização de Desempenho:**

*   **Processamento Assíncrono/Paralelo:** Utilizar `asyncio` ou `concurrent.futures` para processar múltiplos documentos ou chunks em paralelo, otimizando o uso de recursos.
*   **Cache de Embeddings:** Armazenar embeddings gerados para chunks idênticos ou muito similares para evitar recomputação.

---

## 5. Estrutura de Pastas e Organização Final

O ambiente será auto-contido e limpo, seguindo as melhores práticas.

**Pasta** | **Conteúdo Principal** | **Finalidade**
---|---|---
`data_intelligence_subsystem/` | Raiz do subprojeto | Contém todo o subsistema.
`venv/` | O ambiente virtual Python | Contém todas as bibliotecas necessárias para o funcionamento.
`src/` | Todo o código-fonte Python | `main.py` (ponto de entrada), `ingestion.py`, `preprocessing.py`, `embedding.py`, `vector_db.py`, `metadata_enrichment.py`, `cloud_export.py`, `agent_orchestrator.py`, `utils.py`.
`data/` | Arquivos de dados brutos e processados | Subpastas para: `raw_documents/` (documentos originais), `transcripts/` (transcrições de vídeo, se aplicável), `chunks/` (chunks pré-processados), `vector_db_data/` (dados do ChromaDB), `structured_data/` (JSON/CSV de metadados).
`agents/` | Definições de agentes e ferramentas | Arquivos de configuração/definição dos agentes LLM e suas ferramentas (ex: `parsing_agent.py`, `metadata_agent.py`).
`docs/` | Documentação do projeto | `README.md`, planos de teste, diagramas de arquitetura, guias de uso.
`config/` | Arquivos de configuração | `config.yaml` (variáveis de ambiente, chaves de API, configurações de modelo, provedores de nuvem).
`requirements.txt` | Lista de dependências Python | Essencial para replicabilidade do ambiente.
`tests/` | Testes unitários e de integração | Garante a robustez do código.

**5.1 Boas Práticas para Gerenciamento de Caminhos no Código:**

Para garantir a portabilidade, manutenibilidade e facilitar a revisão de caminhos no código, as seguintes práticas serão adotadas:

*   **Caminhos Relativos à Raiz do Projeto:** Todos os caminhos internos ao projeto (`data/raw_documents`, `config/config.yaml`, etc.) serão definidos como relativos à raiz do subprojeto (`data_intelligence_subsystem/`).
*   **Uso de `pathlib` ou `os.path.join`:** Evitar concatenação manual de strings para caminhos. Utilizar `pathlib.Path` ou `os.path.join` para construir caminhos de forma segura e compatível com diferentes sistemas operacionais.
*   **Centralização de Caminhos Configuráveis:** Caminhos para diretórios de entrada/saída de documentos, bancos de dados e outros recursos externos serão definidos no arquivo `config/config.yaml`. O código fará referência a essas variáveis de configuração.
*   **Variáveis de Ambiente para Caminhos Sensíveis:** Caminhos para credenciais ou outros recursos sensíveis podem ser carregados via variáveis de ambiente (e.g., `.env` file com `python-dotenv`).
*   **Função Utilitária para Caminhos:** Uma função utilitária (`src/utils.py`) pode ser criada para resolver caminhos relativos à raiz do projeto, garantindo consistência.

---

## 6. Etapas de Implementação (Roteiro Faseado)

**Fase 1: Setup e Ingestão Básica (Estimativa: 1-2 dias)**

*   **Objetivo:** Configurar o ambiente, criar a estrutura básica e implementar a ingestão de documentos TXT e PDF simples.
*   **Ações:**
    1.  **Criar Estrutura de Pastas:** Conforme item 5.
    2.  **Criar `requirements.txt`:** Com as dependências iniciais (ver 2.3).
    3.  **Configurar Ambiente Virtual:** Criar e ativar `venv`.
    4.  **Instalar Dependências:** `pip install -r requirements.txt`.
    5.  **Módulo de Ingestão (`src/ingestion.py`):** Implementar leitura básica de TXT e PDF (usando `PyPDF2`).
    6.  **Módulo de Pré-processamento (`src/preprocessing.py`):** Implementar limpeza básica (remoção de espaços extras) e chunking por tamanho fixo (ex: 500 tokens).
    7.  **`src/main.py`:** Ponto de entrada para orquestrar ingestão e pré-processamento de um documento de teste.
*   **Validação:**
    *   Executar `python src/main.py --input_file "caminho/para/teste.txt"`
    *   Verificar se o texto é lido, limpo e chunkado corretamente (imprimir chunks no terminal).
    *   **Correção:** Ajustar parsers e lógica de chunking conforme necessário.

**Fase 2: Vetorização e Banco de Dados Inteligente (Estimativa: 2-3 dias)**

*   **Objetivo:** Transformar chunks em embeddings e armazená-los em um banco de dados vetorial, além de gerar metadados básicos.
*   **Ações:**
    1.  **Módulo de Geração de Embeddings (`src/embedding.py`):** Integrar `google-generativeai` para embeddings do Gemini.
    2.  **Módulo de Banco de Dados Vetorial (`src/vector_db.py`):** Implementar ChromaDB para armazenamento de embeddings e chunks.
    3.  **Módulo de Geração de Metadados (`src/metadata_enrichment.py`):** Implementar extração de metadados básicos (tópico principal, palavras-chave) usando LLM (Gemini) e Pydantic para um schema simples.
    4.  **Integração:** Conectar os módulos para gerar embeddings e armazenar no DB Vetorial, enriquecendo com metadados.
    5.  **`src/main.py`:** Atualizar para incluir a pipeline de vetorização e metadados.
*   **Validação:**
    *   Ingerir um documento de teste completo.
    *   Consultar o ChromaDB para verificar se os embeddings e chunks foram armazenados.
    *   Verificar a estrutura e o conteúdo dos metadados gerados.
    *   **Correção:** Ajustar prompts do LLM para metadados, verificar a integração com ChromaDB.

**Fase 3: Orquestração de Agentes com LangGraph e Exportação (Estimativa: 3-4 dias)**

*   **Objetivo:** Orquestrar o pipeline completo usando LangGraph e implementar a exportação para um provedor de nuvem.
*   **Ações:**
    1.  **Módulo de Orquestração de Agentes (`src/agent_orchestrator.py`):**
        *   Definir os nós (agentes) para cada etapa do pipeline (Ingestão, Pré-processamento, Embedding, Metadata, Storage).
        *   Implementar o grafo com estado usando LangGraph para orquestrar o fluxo.
    2.  **Módulo de Exportação para Nuvem (`src/cloud_export.py`):** Implementar exportação para um provedor de nuvem inicial (ex: Google Cloud Storage ou AWS S3, dependendo da sua escolha).
    3.  **`src/main.py`:** Atualizar para usar o `agent_orchestrator.py` e incluir a exportação para a nuvem.
*   **Validação:**
    *   Executar o pipeline completo com um documento de teste.
    *   Verificar o fluxo de execução do LangGraph (imprimir estados intermediários).
    *   Confirmar a criação do banco de dados inteligente na nuvem.
    *   **Correção:** Ajustar a lógica do grafo, a comunicação entre agentes e a configuração da exportação para a nuvem.

**Fase 4: Refinamento e Melhorias Contínuas (Contínuo)**

*   **Objetivo:** Aprimorar a inteligência, robustez e usabilidade do sistema.
*   **Ações:**
    1.  **Semantic Chunking:** Substituir chunking fixo por semântico (usando LLMs/embeddings).
    2.  **Schema Inference/Mapping:** Implementar inferência de esquema dinâmico para metadados.
    3.  **Data Validation & Quality Checks:** Adicionar agentes de validação para garantir a qualidade dos dados extraídos.
    4.  **Mecanismo de Retentativa:** Implementar lógica de retentativa para falhas em etapas críticas.
    5.  **Monitoramento:** Integrar logging estruturado e métricas de desempenho.
    6.  **Expansão de Formatos:** Adicionar suporte a mais formatos de documentos (XLSX, DOC, HTML).
    7.  **Interface de Usuário:** Considerar uma CLI mais amigável ou um dashboard web simples.
    8.  **Contexto Adicional:** Ingerir o `Contexto_adicional` em um Vector DB secundário para guiar os prompts dos LLMs.

---

## 7. Estratégia de Execução e Monitoramento

*   **Execução:** O `src/main.py` será o ponto de entrada principal, aceitando parâmetros para o diretório de entrada de documentos, tipo de saída (DB vetorial, JSON, etc.) e destino na nuvem.
*   **Modo de Operação:** O sistema será projetado para rodar em modo batch (processando um diretório de documentos) ou em modo de monitoramento (observando novas entradas).
*   **Monitoramento:** Utilizar a biblioteca `logging` do Python para registrar o progresso, erros e métricas de desempenho. O `gemini.md` do subprojeto será atualizado com os resultados das validações e correções.
*   **Feedback:** O Gemini atuará como um especialista, avaliando os resultados de cada fase, sugerindo correções e otimizações.

---

## 8. Documentação e Pesquisa Essencial

**Links Úteis para Pesquisa e Download de Documentação:**

*   **LangChain Docs:** [https://python.langchain.com/v0.2/docs/get_started/introduction/](https://python.langchain.com/v0.2/docs/get_started/introduction/)
*   **LangGraph Docs:** [https://langchain-ai.github.io/langgraph/](https://langchain-ai.github.io/langgraph/)
*   **LangSmith Docs:** [https://docs.smith.langchain.com/](https://docs.smith.langchain.com/) (para observabilidade avançada)
*   **LlamaIndex Docs:** [https://docs.llamaindex.ai/en/stable/](https://docs.llamaindex.ai/en/stable/)
*   **Google GenAI Docs:** [https://ai.google.dev/docs/gemini_api_overview](https://ai.google.dev/docs/gemini_api_overview)
*   **Pydantic Docs:** [https://docs.pydantic.dev/](https://docs.pydantic.dev/)
*   **ChromaDB Docs:** [https://docs.trychroma.com/](https://docs.trychroma.com/)
*   **Python-docx Docs:** [https://python-docx.readthedocs.io/en/latest/](https://python-docx.readthedocs.io/en/latest/)
*   **PyPDF2 Docs:** [https://pypdf2.readthedocs.io/en/3.0.0/](https://pypdf2.readthedocs.io/en/3.0.0/)
*   **Openpyxl Docs:** [https://openpyxl.readthedocs.io/en/stable/](https://openpyxl.readthedocs.io/en/stable/)
*   **Pandas Docs:** [https://pandas.pydata.org/docs/](https://pandas.pydata.org/docs/)
*   **Unstructured Docs:** [https://unstructured-io.github.io/unstructured/](https://unstructured-io.github.io/unstructured/) (para extração de texto de documentos complexos)
*   **Boto3 Docs (AWS S3):** [https://boto3.amazonaws.com/v1/documentation/api/latest/index.html](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html)
*   **Google Cloud Storage Docs (Python):** [https://cloud.google.com/python/docs/reference/storage/latest](https://cloud.google.com/python/docs/reference/storage/latest)
*   **Azure Blob Storage Docs (Python):** [https://learn.microsoft.com/en-us/azure/storage/blobs/storage-quickstart-blobs-python](https://learn.microsoft.com/en-us/azure/storage/blobs/storage-quickstart-blobs-python)

---

Este plano é o nosso guia. Estou pronto para iniciar a **Fase 1: Setup e Ingestão Básica**.

Você aprova o plano para darmos o próximo passo?

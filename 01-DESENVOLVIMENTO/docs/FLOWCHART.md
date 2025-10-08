# FLOWCHARTS DO SISTEMA

**Data:** 2025-10-07
**Objetivo:** Diagramas visuais do sistema completo

---

## 1. USER JOURNEY - JORNADA DO USUARIO

```mermaid
flowchart TD
    Start([Usuario inicia ferramenta]) --> InstallCheck{Dependencias<br/>instaladas?}

    InstallCheck -->|Nao| Install[Executar:<br/>pip install -r requirements.txt]
    Install --> InstallCheck

    InstallCheck -->|Sim| RunCLI[Executar:<br/>ai-config ./meu-projeto]

    RunCLI --> Banner[Exibir banner<br/>AI DevTools CLI V2]
    Banner --> Phase1[FASE 1:<br/>Analise Automatica]

    Phase1 --> Scanning[Escaneando projeto...]
    Scanning --> DetectLang[Detectar linguagens<br/>Python, JS, TS, etc]
    DetectLang --> DetectFw[Detectar frameworks<br/>FastAPI, React, etc]
    DetectFw --> DetectDB[Detectar databases<br/>PostgreSQL, Redis, etc]
    DetectDB --> Classify[Classificar tipo<br/>RAG, Full-Stack, etc]

    Classify --> ShowResults[Mostrar tabela<br/>com stack detectado]

    ShowResults --> Phase2[FASE 2:<br/>Perguntas Estrategicas]

    Phase2 --> Q1[Nome do projeto?]
    Q1 --> Q2[Objetivo principal?]
    Q2 --> Q3{Perguntas<br/>especificas?}

    Q3 -->|RAG System| QRag1[Tipos de documentos?]
    QRag1 --> QRag2[Volume de docs?]
    QRag2 --> Phase3

    Q3 -->|Full-Stack| QFS1[Usuarios simultaneos?]
    QFS1 --> QFS2[Tipo de autenticacao?]
    QFS2 --> Phase3

    Q3 -->|Outros| Phase3[FASE 3:<br/>Validacao DIS]

    Phase3 --> QueryDIS[Consultar DIS database<br/>2,656 docs]
    QueryDIS --> Validate{Stack conhecido<br/>no DIS?}

    Validate -->|Sim| ValidOK[Stack validado!]
    ValidOK --> Phase4

    Validate -->|Nao| WarnUnknown[Aviso: Biblioteca desconhecida<br/>Sugerir alternativas]
    WarnUnknown --> UserChoice{Usuario aceita<br/>sugestao?}
    UserChoice -->|Sim| Phase4
    UserChoice -->|Nao| Continuar[Continuar com stack original]
    Continuar --> Phase4

    Phase4[FASE 4:<br/>Geracao de Configs]

    Phase4 --> GenClaude[Gerar CLAUDE.md<br/>personalizado]
    GenClaude --> LoadTemplate[Carregar template<br/>por tipo de projeto]
    LoadTemplate --> SubstVars[Substituir variaveis<br/>nome, stack, etc]
    SubstVars --> AddContext[Adicionar contexto DIS<br/>best practices]
    AddContext --> SaveClaude[Salvar CLAUDE.md]

    SaveClaude --> GenGemini[Gerar GEMINI.md<br/>personalizado]
    GenGemini --> LoadTemplateG[Carregar template<br/>Gemini]
    LoadTemplateG --> SubstVarsG[Substituir variaveis]
    SubstVarsG --> SaveGemini[Salvar GEMINI.md]

    SaveGemini --> Phase5[FASE 5:<br/>Resumo Final]

    Phase5 --> ShowSummary[Exibir resumo:<br/>- Arquivos criados<br/>- Proximos passos]
    ShowSummary --> NextSteps[Instrucoes:<br/>1. Revisar configs<br/>2. Iniciar Claude Code<br/>3. Comecar dev!]

    NextSteps --> End([Fim])

    style Start fill:#90EE90
    style End fill:#90EE90
    style Phase1 fill:#87CEEB
    style Phase2 fill:#87CEEB
    style Phase3 fill:#87CEEB
    style Phase4 fill:#87CEEB
    style Phase5 fill:#87CEEB
```

---

## 2. WORKFLOW INTERNO - COMO FUNCIONA

```mermaid
flowchart LR
    subgraph Input
        Project[Projeto do Usuario]
        UserAnswers[Respostas do Usuario]
    end

    subgraph Core
        Analyzer[AnalisadorProjeto]
        DIS[DIS Integration]
        GenC[GeradorClaude]
        GenG[GeradorGemini]
    end

    subgraph Output
        ClaudeMD[CLAUDE.md]
        GeminiMD[GEMINI.md]
    end

    subgraph Database
        DISDb[(DIS Database<br/>2,656 docs)]
    end

    Project --> Analyzer
    Analyzer -->|Stack detectado| DIS
    DIS --> DISDb
    DISDb -->|Best practices| DIS
    DIS -->|Contexto| GenC
    DIS -->|Contexto| GenG

    UserAnswers --> GenC
    UserAnswers --> GenG
    Analyzer -->|Stack| GenC
    Analyzer -->|Stack| GenG

    GenC --> ClaudeMD
    GenG --> GeminiMD

    style Project fill:#FFE4B5
    style DISDb fill:#ADD8E6
    style ClaudeMD fill:#90EE90
    style GeminiMD fill:#90EE90
```

---

## 3. ARQUITETURA DE MODULOS

```mermaid
flowchart TB
    subgraph CLI
        AutoConfig[auto_configurador.py<br/>Interface Rich]
    end

    subgraph CoreModules[Modulos Core]
        Analyzer[analisador_projeto.py<br/>Detecta stack]
        GenClaude[gerador_claude.py<br/>Gera CLAUDE.md]
        GenGemini[gerador_gemini.py<br/>Gera GEMINI.md]
    end

    subgraph DISModule[DIS Module]
        DISInt[dis_integration.py<br/>Consulta docs]
        DISDb[(DIS Database<br/>SQLite)]
    end

    subgraph Templates
        TClaude[Templates Claude<br/>rag, fullstack, etc]
        TGemini[Templates Gemini<br/>rag, fullstack, etc]
    end

    subgraph Tests
        Unit[Testes Unitarios<br/>pytest]
        E2E[Testes E2E<br/>workflow completo]
    end

    AutoConfig --> Analyzer
    AutoConfig --> GenClaude
    AutoConfig --> GenGemini

    Analyzer --> DISInt
    GenClaude --> DISInt
    GenGemini --> DISInt
    GenClaude --> TClaude
    GenGemini --> TGemini

    DISInt --> DISDb

    Unit -.testa.-> Analyzer
    Unit -.testa.-> GenClaude
    Unit -.testa.-> GenGemini
    E2E -.testa.-> AutoConfig

    style AutoConfig fill:#FFD700
    style DISDb fill:#ADD8E6
```

---

## 4. DETECCAO DE STACK - PROCESSO DETALHADO

```mermaid
flowchart TD
    Start[Inicio da Analise] --> ScanFiles[Escanear arquivos<br/>limite: 1000]

    ScanFiles --> CheckLang{Extensao<br/>conhecida?}
    CheckLang -->|.py| AddPython[Adicionar Python]
    CheckLang -->|.js| AddJS[Adicionar JavaScript]
    CheckLang -->|.ts| AddTS[Adicionar TypeScript]
    CheckLang -->|.go| AddGo[Adicionar Go]
    CheckLang -->|outros| CheckNext

    AddPython --> CheckNext{Mais<br/>arquivos?}
    AddJS --> CheckNext
    AddTS --> CheckNext
    AddGo --> CheckNext

    CheckNext -->|Sim| ScanFiles
    CheckNext -->|Nao| DetectFw[Detectar Frameworks]

    DetectFw --> CheckReq{requirements.txt<br/>existe?}
    CheckReq -->|Sim| ParseReq[Parsear requirements.txt]
    ParseReq --> FindFastAPI{Contem<br/>fastapi?}
    FindFastAPI -->|Sim| AddFastAPI[Adicionar FastAPI]
    FindFastAPI -->|Nao| FindDjango{Contem<br/>django?}
    FindDjango -->|Sim| AddDjango[Adicionar Django]
    FindDjango -->|Nao| FindLangChain{Contem<br/>langchain?}
    FindLangChain -->|Sim| AddLangChain[Adicionar LangChain]
    FindLangChain -->|Nao| CheckPkg

    CheckReq -->|Nao| CheckPkg{package.json<br/>existe?}
    CheckPkg -->|Sim| ParsePkg[Parsear package.json]
    ParsePkg --> FindReact{Contem<br/>react?}
    FindReact -->|Sim| AddReact[Adicionar React]
    FindReact -->|Nao| FindNext{Contem<br/>next?}
    FindNext -->|Sim| AddNext[Adicionar Next.js]
    FindNext -->|Nao| DetectDB

    CheckPkg -->|Nao| DetectDB
    AddFastAPI --> DetectDB
    AddDjango --> DetectDB
    AddLangChain --> DetectDB
    AddReact --> DetectDB
    AddNext --> DetectDB

    DetectDB[Detectar Databases]
    DetectDB --> CheckEnv{.env ou config<br/>existe?}
    CheckEnv -->|Sim| ParseConfig[Parsear configs]
    ParseConfig --> FindPostgres{Contem<br/>postgres?}
    FindPostgres -->|Sim| AddPostgres[Adicionar PostgreSQL]
    FindPostgres -->|Nao| FindMongo{Contem<br/>mongo?}
    FindMongo -->|Sim| AddMongo[Adicionar MongoDB]
    FindMongo -->|Nao| FindRedis{Contem<br/>redis?}
    FindRedis -->|Sim| AddRedis[Adicionar Redis]
    FindRedis -->|Nao| FindChroma{Contem<br/>chroma?}
    FindChroma -->|Sim| AddChroma[Adicionar ChromaDB]
    FindChroma -->|Nao| Classify

    CheckEnv -->|Nao| Classify
    AddPostgres --> Classify
    AddMongo --> Classify
    AddRedis --> Classify
    AddChroma --> Classify

    Classify[Classificar Tipo de Projeto]
    Classify --> HasLangChain{Tem LangChain<br/>+ ChromaDB?}
    HasLangChain -->|Sim| TypeRAG[Tipo: RAG System]
    HasLangChain -->|Nao| HasReactAPI{Tem React<br/>+ API?}
    HasReactAPI -->|Sim| TypeFullStack[Tipo: Full-Stack]
    HasReactAPI -->|Nao| HasStreamlit{Tem<br/>Streamlit?}
    HasStreamlit -->|Sim| TypeDashboard[Tipo: Dashboard]
    HasStreamlit -->|Nao| TypeGeral[Tipo: Geral]

    TypeRAG --> EvalComplexity
    TypeFullStack --> EvalComplexity
    TypeDashboard --> EvalComplexity
    TypeGeral --> EvalComplexity

    EvalComplexity[Avaliar Complexidade]
    EvalComplexity --> CountFiles{Numero de<br/>arquivos?}
    CountFiles -->|< 10| Simple[Complexidade: Simples]
    CountFiles -->|10-50| Medium[Complexidade: Medio]
    CountFiles -->|50-200| Complex[Complexidade: Complexo]
    CountFiles -->|> 200| Enterprise[Complexidade: Enterprise]

    Simple --> Return[Retornar Stack Completo]
    Medium --> Return
    Complex --> Return
    Enterprise --> Return

    Return --> End[Fim da Analise]

    style Start fill:#90EE90
    style End fill:#90EE90
    style TypeRAG fill:#FFD700
    style TypeFullStack fill:#FFD700
    style TypeDashboard fill:#FFD700
    style TypeGeral fill:#FFD700
```

---

## 5. GERACAO DE CLAUDE.MD - PROCESSO

```mermaid
flowchart TD
    Start[Inicio Geracao] --> Input[Receber:<br/>- Stack detectado<br/>- Respostas usuario]

    Input --> LoadTemplate[Carregar template<br/>por tipo de projeto]

    LoadTemplate --> CheckType{Tipo de<br/>projeto?}
    CheckType -->|RAG System| LoadRAG[templates/claude/rag-system.md]
    CheckType -->|Full-Stack| LoadFS[templates/claude/full-stack.md]
    CheckType -->|Data Pipeline| LoadDP[templates/claude/data-pipeline.md]
    CheckType -->|Dashboard| LoadDash[templates/claude/dashboard.md]
    CheckType -->|Geral| LoadGeral[templates/claude/geral.md]

    LoadRAG --> ParseTemplate
    LoadFS --> ParseTemplate
    LoadDP --> ParseTemplate
    LoadDash --> ParseTemplate
    LoadGeral --> ParseTemplate

    ParseTemplate[Parsear template<br/>Identificar variaveis]

    ParseTemplate --> SubstVars[Substituir variaveis]
    SubstVars --> SubName[nome_projeto]
    SubName --> SubObj[objetivo]
    SubObj --> SubLang[linguagens]
    SubLang --> SubFw[frameworks]
    SubFw --> SubDB[databases]
    SubDB --> SubType[tipo_projeto]
    SubType --> SubComp[complexidade]

    SubComp --> QueryDIS[Consultar DIS<br/>Best practices]

    QueryDIS --> BuildQuery[Construir query:<br/>tipo_projeto + best practices]
    BuildQuery --> ExecuteQuery[Executar busca no DIS]
    ExecuteQuery --> GetResults[Obter resultados<br/>top 5 docs relevantes]

    GetResults --> AddContext[Adicionar contexto DIS<br/>ao template]

    AddContext --> AddAntiHalluc[Adicionar regras<br/>anti-alucinacao]
    AddAntiHalluc --> AddPatterns[Adicionar padroes<br/>de codigo]
    AddPatterns --> AddErrorHandling[Adicionar<br/>error handling]

    AddErrorHandling --> Validate[Validar markdown<br/>gerado]

    Validate --> CheckValid{Markdown<br/>valido?}
    CheckValid -->|Nao| FixIssues[Corrigir issues]
    FixIssues --> Validate

    CheckValid -->|Sim| Return[Retornar CLAUDE.md]

    Return --> Save[Salvar arquivo]
    Save --> End[Fim]

    style Start fill:#90EE90
    style End fill:#90EE90
    style QueryDIS fill:#ADD8E6
```

---

## 6. INTEGRACAO CLAUDE + GEMINI

```mermaid
sequenceDiagram
    participant User
    participant CLI
    participant Claude
    participant Gemini
    participant DIS

    User->>CLI: Executar ai-config
    CLI->>DIS: Consultar best practices
    DIS-->>CLI: Retornar contexto
    CLI->>CLI: Gerar CLAUDE.md
    CLI->>CLI: Gerar GEMINI.md
    CLI-->>User: Configs prontos!

    User->>Claude: Iniciar Claude Code
    Claude->>Claude: Ler CLAUDE.md
    Claude-->>User: Claude configurado!

    Note over Claude,User: Usuario desenvolve...

    Claude->>Claude: Tarefa de performance?
    Claude->>Gemini: Criar handoff manual
    Note over Claude,Gemini: handoff_gemini.md

    User->>Gemini: Copiar handoff
    Gemini->>Gemini: Executar tarefas
    Gemini->>Gemini: Profiling, otimizacao
    Gemini-->>User: Relatorio de performance

    User->>Claude: Copiar resposta
    Claude->>Claude: Aplicar otimizacoes
    Claude-->>User: Codigo otimizado!
```

---

## 7. FLUXO DE TESTES

```mermaid
flowchart LR
    subgraph Development
        Code[Codigo Python]
    end

    subgraph Unit Tests
        TestAnalyzer[test_analisador.py]
        TestGenClaude[test_gerador_claude.py]
        TestGenGemini[test_gerador_gemini.py]
    end

    subgraph Integration Tests
        TestDIS[test_dis_integration.py]
        TestWorkflow[test_workflow.py]
    end

    subgraph E2E Tests
        TestComplete[test_workflow_completo.py]
    end

    subgraph Coverage
        Report[Coverage Report<br/>Target: > 80%]
    end

    Code --> TestAnalyzer
    Code --> TestGenClaude
    Code --> TestGenGemini

    TestAnalyzer --> TestDIS
    TestGenClaude --> TestDIS
    TestGenGemini --> TestDIS

    TestDIS --> TestWorkflow
    TestWorkflow --> TestComplete

    TestComplete --> Report

    Report -->|< 80%| Code
    Report -->|>= 80%| Pass[Testes Passam!]

    style Pass fill:#90EE90
```

---

## 8. ROADMAP VISUAL

```mermaid
timeline
    title Roadmap AI DevTools CLI V2

    section MVP V1.0
        Semana 1 : FASE 0 Setup
                 : FASE 1 Analisador
        Semana 2 : FASE 2 Geradores
                 : FASE 3 DIS Integration
        Semana 3 : FASE 4 CLI
                 : FASE 5 Docs
                 : FASE 6 Testes

    section V1.5 Enhanced
        Semana 4 : Sistema de Memoria
        Semana 5 : Learning Engine
                 : Templates Adicionais

    section V2.0 Professional
        Semana 6-7 : MCP Server
        Semana 8 : Semantic Search (ChromaDB)
        Semana 9 : Analytics Dashboard
        Semana 10 : Website Docs

    section V3.0 Enterprise
        Mes 4 : Multi-tenant
        Mes 5 : SaaS Deployment
        Mes 6 : Produto Comercial
```

---

## 9. DECISOES E VALIDACOES

```mermaid
flowchart TD
    Start[Inicio do Marco] --> Implement[Implementar features]
    Implement --> Test[Executar testes]
    Test --> PassTests{Testes<br/>passam?}

    PassTests -->|Nao| Fix[Corrigir bugs]
    Fix --> Test

    PassTests -->|Sim| Coverage{Coverage<br/>> 80%?}
    Coverage -->|Nao| AddTests[Adicionar testes]
    AddTests --> Test

    Coverage -->|Sim| ValidateUsers[Validar com usuarios]
    ValidateUsers --> GetFeedback[Coletar feedback]
    GetFeedback --> AnalyzeFeedback{NPS<br/>> 8.0?}

    AnalyzeFeedback -->|Nao| AnalyzeIssues[Analisar problemas]
    AnalyzeIssues --> PrioritizeFixes[Priorizar fixes]
    PrioritizeFixes --> Implement

    AnalyzeFeedback -->|Sim| CheckBugs{Bugs<br/>criticos?}
    CheckBugs -->|Sim| PrioritizeFixes

    CheckBugs -->|Nao| Decision{Continuar para<br/>proximo marco?}

    Decision -->|Sim| NextPhase[Iniciar proximo marco]
    Decision -->|Nao| Consolidate[Consolidar versao atual]

    NextPhase --> End[Fim]
    Consolidate --> End

    style Start fill:#90EE90
    style End fill:#90EE90
    style Decision fill:#FFD700
```

---

## COMO USAR ESTES DIAGRAMAS

### 1. User Journey (Diagrama 1)
**Use quando:** Explicar para usuarios como usar a ferramenta
**Mostra:** Passo-a-passo da experiencia do usuario

### 2. Workflow Interno (Diagrama 2)
**Use quando:** Entender arquitetura high-level
**Mostra:** Como modulos se conectam

### 3. Arquitetura de Modulos (Diagrama 3)
**Use quando:** Planejar desenvolvimento
**Mostra:** Estrutura de codigo e dependencias

### 4. Deteccao de Stack (Diagrama 4)
**Use quando:** Implementar ou debugar analisador
**Mostra:** Logica detalhada de deteccao

### 5. Geracao Claude.md (Diagrama 5)
**Use quando:** Implementar ou debugar geradores
**Mostra:** Processo de geracao de configs

### 6. Integracao Claude + Gemini (Diagrama 6)
**Use quando:** Explicar workflow colaborativo
**Mostra:** Sequencia de comunicacao entre ferramentas

### 7. Fluxo de Testes (Diagrama 7)
**Use quando:** Planejar estrategia de testes
**Mostra:** Piramide de testes e coverage

### 8. Roadmap Visual (Diagrama 8)
**Use quando:** Apresentar timeline do projeto
**Mostra:** Fases e marcos ao longo do tempo

### 9. Decisoes e Validacoes (Diagrama 9)
**Use quando:** Explicar processo de release
**Mostra:** Criterios de decisao entre versoes

---

**Versao:** 1.0.0
**Criado:** 2025-10-07
**Ferramenta:** Mermaid.js
**Visualizar:** GitHub, VS Code (com extensao), ou https://mermaid.live/

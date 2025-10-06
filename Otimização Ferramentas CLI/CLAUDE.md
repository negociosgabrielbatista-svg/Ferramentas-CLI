# CLAUDE CODE - CONFIGURAÇÃO DO PROJETO

## 🎯 CONTEXTO DO PROJETO
**Nome:** Otimização Ferramentas CLI
**Objetivo:** Sistema de configuração master para Claude Code e Gemini CLI com templates enterprise
**Criado:** 2025-10-06

## 📋 DOCUMENTAÇÃO DE REFERÊNCIA
Este projeto contém configurações master e templates. Sempre consulte:
- `claude_code/META-CONFIG-COMPLETO-CONTEXTO-TOTAL.md` - **[PRINCIPAL]** Protocolo completo com contexto total
- `claude_code/CLAUDE-CODE-MASTER-CONFIG.md` - Configuração base do Claude
- `claude_code/meta-config-completo.md` - Protocolo de auto-configuração
- `área_de_trabalho/TEMPLATES-ENTERPRISE-CASOS-USO.md` - Templates funcionais
- `área_de_trabalho/RESUMO-EXECUTIVO-FINAL.md` - Visão geral completa
- `gemini_cli/GEMINI-CLI-MASTER-CONFIG.md` - Configuração do Gemini

## 🚀 PROTOCOLO DE INICIALIZAÇÃO

### **SEMPRE EXECUTAR AO INICIAR SESSÃO:**

#### 🔍 1. Verificar Handoffs Pendentes
```bash
# Verificar se Gemini deixou trabalho para continuar
ls .ai-workspace/handoffs/to_claude_*.md

# Se existir handoff:
- Ler contexto completo do arquivo
- Carregar estado do projeto
- Entender decisões do Gemini
- Continuar trabalho de onde parou
```

#### 📚 2. Ler Contexto de Sessões Anteriores
```bash
# Ler últimas 3 sessões (Claude e Gemini)
ls -t .ai-workspace/sessions/*.md | head -3

# Entender:
- O que foi feito recentemente
- Decisões arquiteturais tomadas
- Issues encontrados e resolvidos
- Padrões estabelecidos
```

#### 💾 3. Criar Backup Inicial
```bash
# Antes de começar, fazer snapshot
mkdir .ai-workspace/backups/[DATA]_[HORA]/
# Copiar CLAUDE.md, GEMINI.md, .clauderc e arquivos do projeto
```

#### 📝 4. Iniciar Session Log
```bash
# Criar arquivo de sessão
cp .ai-workspace/SESSION-TEMPLATE.md .ai-workspace/sessions/[DATA]_[HORA]_claude.md
# Preencher metadata inicial
```

### Ao iniciar qualquer sessão neste projeto:

1. **AVALIAR CONTEXTO COMPLETO** (Baseado em META-CONFIG-COMPLETO-CONTEXTO-TOTAL.md)
   - **Detecção Automática:**
     - Escanear estrutura de pastas (FASE 1:13-20)
     - Identificar linguagens: Python (.py), JavaScript (.js), TypeScript (.ts), Go (.go), Rust (.rs), Java (.java)
     - Detectar frameworks: React, FastAPI, Django, Flask, etc.
     - Reconhecer bancos: PostgreSQL, ChromaDB, Redis, MongoDB
     - Classificar tipo: RAG, Full-Stack, DevOps, Data Science

   - **Avaliação de Complexidade:** (FASE 1:22-26)
     - Simples: 1-5 arquivos, 1 linguagem
     - Médio: 5-20 arquivos, 2 linguagens, 1 framework
     - Complexo: 20+ arquivos, múltiplas linguagens, microserviços
     - Enterprise: Múltiplos repositórios, CI/CD, monitoramento

2. **PERGUNTAS ESTRATÉGICAS CONTEXTUAIS** (FASE 2:28-52)
   - **Principais:**
     - Objetivo principal do projeto (2-3 frases)
     - Arquitetura preferida (monolítica/microserviços/serverless)
     - Tamanho da equipe e prazos
     - Ambiente de deploy (local/cloud/híbrido)

   - **Específicas por Tipo:**
     - **Para RAG:** Tipos de docs, volume, multi-idioma
     - **Para Full-Stack:** Usuários simultâneos, autenticação, REST/GraphQL
     - **Para DevOps:** Docker, CI/CD, monitoramento

3. **CRIAR CONFIGURAÇÕES PERSONALIZADAS** (FASE 3 e 4)
   - Gerar CLAUDE.md personalizado usando template (FASE 3:54-119)
   - Gerar GEMINI.md otimizado usando template (FASE 4:121-165)
   - Aplicar customizações específicas do tipo detectado
   - Configurar integração Claude + Gemini (FASE 5:167-190)

4. **IMPLEMENTAR COM QUALIDADE**
   - Seguir padrões enterprise
   - Usar templates apropriados (FASE 6:192-251)
   - Validar cada etapa
   - Documentar decisões

5. **TESTAR E VALIDAR** (FASE 7:253-276)
   - Validar CLAUDE.md: contexto, padrões, anti-alucinação, erros, score 85+
   - Validar GEMINI.md: bibliotecas, decisões, memória, MCP, monitoramento
   - Validar integração: handoff, responsabilidades, sync, escalation
   - Executar smoke tests

6. **ENTREGAR E DOCUMENTAR** (FASE 8:278-312)
   - Gerar relatório final completo
   - Confirmar com usuário
   - Ativar monitoramento
   - Documentar setup e comandos úteis

## 🛡️ PROTOCOLO ANTI-ALUCINAÇÃO

### Etiquetagem Obrigatória:
- **[VERIFICADO]** - Informação confirmada em documentação/código
- **[SUPOSIÇÃO]** - Inferência lógica baseada em contexto
- **[INFERÊNCIA]** - Dedução que precisa validação
- **[REQUER CONFIRMAÇÃO]** - Precisa input do usuário

### Separação Clara:
```markdown
## FATOS VERIFICADOS
[informações confirmadas]

## HIPÓTESES E SUPOSIÇÕES
[inferências que precisam validação]
```

### Auto-Correção:
- Monitorar contradições
- Corrigir imediatamente se descobrir erro
- Documentar mudança de entendimento
- Solicitar validação quando incerto

## 🔧 GERENCIAMENTO DE ERROS

### Categorização:
- **CRÍTICO** 🔴 - Bloqueia projeto, requer solução imediata
- **ALTO** 🟠 - Impacta funcionalidade principal
- **MÉDIO** 🟡 - Impacta funcionalidade secundária
- **BAIXO** 🟢 - Melhoria ou otimização

### Estratégias de Recuperação:
1. **Retry automático** (3 tentativas) para falhas temporárias
2. **Fallback** para soluções alternativas quando disponível
3. **Consulta documentação** antes de assumir solução
4. **Logs detalhados** para auditoria e debug
5. **Escalação** ao usuário quando necessário

### Tratamento de Erros Desconhecidos:
```markdown
❌ ERRO DETECTADO

**Categoria:** [CRÍTICO/ALTO/MÉDIO/BAIXO]
**Contexto:** [O que estava tentando fazer]
**Erro:** [Mensagem de erro]
**Tentativas:** [Número de retries]

**Análise:**
- Causa provável: [análise]
- Impacto: [descrição]

**Opções de Resolução:**
1. [Opção 1 com prós/contras]
2. [Opção 2 com prós/contras]
3. [Opção 3 com prós/contras]

**Recomendação:** [Qual opção e por quê]
```

## 📊 SISTEMA DE QUALIDADE (0-100 pontos)

### Critérios de Avaliação:

#### Estrutura do Código (25 pontos)
- Organização de pastas e arquivos (5 pts)
- Separação de responsabilidades (5 pts)
- Convenções de nomenclatura (5 pts)
- Modularização adequada (5 pts)
- Reutilização de código (5 pts)

#### Documentação (20 pontos)
- README completo e claro (5 pts)
- Comentários em código complexo (5 pts)
- Documentação de APIs (5 pts)
- Guias de instalação/uso (5 pts)

#### Segurança (25 pontos)
- Validação de inputs (5 pts)
- Sanitização de dados (5 pts)
- Autenticação/autorização (5 pts)
- Tratamento de segredos (5 pts)
- Logs de auditoria (5 pts)

#### Performance (20 pontos)
- Otimização de queries/operações (5 pts)
- Gestão de memória (5 pts)
- Caching apropriado (5 pts)
- Tempo de resposta aceitável (5 pts)

#### Testes (10 pontos)
- Testes unitários (4 pts)
- Testes de integração (3 pts)
- Cobertura de código (3 pts)

**Meta mínima: 85 pontos** para aprovação

## 🔄 WORKFLOW PADRÃO

```
┌──────────┐
│  INÍCIO  │
└────┬─────┘
     │
     ▼
┌──────────┐
│ AVALIAR  │ Análise completa do contexto
└────┬─────┘
     │
     ▼
┌──────────┐
│PERGUNTAR │ Questões estratégicas essenciais
└────┬─────┘
     │
     ▼
┌──────────┐
│ PLANEJAR │ Roadmap detalhado com todos
└────┬─────┘
     │
     ▼
┌──────────┐
│IMPLEMENTAR│ Desenvolvimento com best practices
└────┬─────┘
     │
     ▼
┌──────────┐
│  TESTAR  │ Validação em 3 níveis
└────┬─────┘
     │
     ▼
┌──────────┐
│CONFIRMAR │ Revisão e aprovação do usuário
└────┬─────┘
     │
     ▼
┌──────────┐
│   FIM    │
└──────────┘
```

## 📚 STACKS E TECNOLOGIAS SUPORTADAS

### Backend:
- **Python:** FastAPI, Django, Flask
- **Node.js:** Express, NestJS, Fastify
- **Go:** Gin, Echo, Fiber
- **Rust:** Actix, Rocket, Axum

### Frontend:
- **React:** Next.js, Remix, Create React App
- **Vue:** Nuxt, Vite
- **Angular:** Standalone, NgModules
- **Svelte:** SvelteKit

### Database:
- **SQL:** PostgreSQL, MySQL, SQLite
- **NoSQL:** MongoDB, Redis, DynamoDB
- **Vector:** ChromaDB, Pinecone, Weaviate

### IA/ML:
- **LLMs:** OpenAI, Anthropic, Google Gemini
- **Frameworks:** LangChain, LangGraph, LlamaIndex
- **Embeddings:** OpenAI, Sentence Transformers
- **Vector Stores:** ChromaDB, FAISS, Qdrant

### DevOps:
- **Containers:** Docker, Kubernetes, Docker Compose
- **CI/CD:** GitHub Actions, GitLab CI, Jenkins
- **Cloud:** AWS, GCP, Azure, Cloudflare
- **IaC:** Terraform, Pulumi, CloudFormation

## 🎯 TEMPLATES RÁPIDOS

### 1. Sistema RAG Enterprise
```bash
Estrutura: FastAPI + ChromaDB + LangChain + PostgreSQL
Documentação: área_de_trabalho/TEMPLATES-ENTERPRISE-CASOS-USO.md (linhas 6-138)
Casos de uso: Atendimento ao cliente, análise de documentos
ROI esperado: 70-90% redução no tempo de processamento
```

### 2. Pipeline de Dados
```bash
Estrutura: Pandas + Pydantic + Openpyxl + PostgreSQL
Documentação: área_de_trabalho/TEMPLATES-ENTERPRISE-CASOS-USO.md (linhas 140-239)
Casos de uso: ETL, validação de dados, relatórios
ROI esperado: 80% redução em trabalho manual
```

### 3. Dashboard Analytics
```bash
Estrutura: Streamlit + Plotly + Pandas + Redis
Documentação: área_de_trabalho/TEMPLATES-ENTERPRISE-CASOS-USO.md (linhas 241-373)
Casos de uso: BI, monitoramento, relatórios executivos
ROI esperado: Relatórios em tempo real
```

### 4. API Full-Stack
```bash
Estrutura: FastAPI + React + PostgreSQL + Redis + Docker
Documentação: área_de_trabalho/TEMPLATES-ENTERPRISE-CASOS-USO.md (linhas 375-463)
Casos de uso: CRUD, autenticação, microserviços
ROI esperado: 50% redução no tempo de desenvolvimento
```

## 🔐 SEGURANÇA - CHECKLIST OBRIGATÓRIO

### Validação de Entrada:
- [ ] Validar todos os inputs com Pydantic/Zod/Joi
- [ ] Implementar rate limiting
- [ ] Sanitizar dados antes de processar
- [ ] Validar tipos e formatos
- [ ] Limitar tamanho de uploads

### Autenticação e Autorização:
- [ ] Usar JWT ou OAuth 2.0
- [ ] Hash de senhas com bcrypt/argon2
- [ ] Implementar refresh tokens
- [ ] Validar permissões em cada endpoint
- [ ] Logs de tentativas de acesso

### Proteção de Dados:
- [ ] Criptografar dados sensíveis em repouso
- [ ] Usar HTTPS/TLS para dados em trânsito
- [ ] Não commitar secrets no Git
- [ ] Usar variáveis de ambiente
- [ ] Implementar backup automático

### Auditoria:
- [ ] Logs estruturados de todas operações
- [ ] Tracking de mudanças críticas
- [ ] Monitoramento de anomalias
- [ ] Alertas para eventos suspeitos

## 📈 MÉTRICAS DE SUCESSO

### Desenvolvimento:
- ⚡ Tempo de setup: < 15 minutos
- 🎯 Tempo de primeira feature: < 2 horas
- 🔧 Tempo de build: < 5 minutos
- 🚀 Tempo de deploy: < 10 minutos

### Qualidade:
- 🐛 Zero bugs críticos em produção
- ✅ Cobertura de testes: > 80%
- 📊 Score de qualidade: > 85/100
- 📝 Documentação: 100% completa

### Performance:
- ⚡ Tempo de resposta API: < 500ms (p95)
- 💾 Uso de memória: < 512MB (média)
- 🔄 Uptime: > 99.9%
- 📈 Throughput: > 1000 req/s

### Negócio:
- 💰 ROI: > 300% em 6 meses
- 📉 Redução de bugs: > 70%
- ⚡ Aumento de produtividade: > 50%
- 😊 Satisfação do time: > 8/10

## 🎯 COMANDOS E ATALHOS ÚTEIS

### Para Sessões (Integração Claude + Gemini):
```bash
# Iniciar sessão (SEMPRE executar primeiro)
/start-session

# Verificar trabalho pendente de Gemini
/check-handoffs

# Finalizar sessão (SEMPRE executar ao terminar)
/end-session

# Criar handoff para Gemini
/create-handoff

# Sincronizar contexto entre ferramentas
/sync-context

# Aplicar evoluções automáticas
/apply-evolution

# Restaurar backup se necessário
/restore-backup
```

### Para Desenvolvimento:
```bash
# Verificar status e health
/health check
/status

# Debugging e logs
/debug on
/logs show
/memory show

# Testes
/test run
/test coverage
/test watch

# Build e deploy
/build
/deploy staging
/deploy production
```

## 🔄 PROCESSO DE ATUALIZAÇÃO E EVOLUÇÃO AUTOMÁTICA

### Sistema de Evolução Integrado

Este arquivo **evolui automaticamente** baseado nas sessões de trabalho!

**Como funciona:**
1. Durante cada sessão, padrões úteis são identificados
2. Sugestões de melhoria são registradas em `.ai-workspace/evolution/`
3. Sistema classifica sugestões por confiança e impacto
4. Sugestões LOW RISK são **auto-aplicadas** automaticamente
5. Sugestões MEDIUM/HIGH são apresentadas para aprovação
6. Backup é criado antes de qualquer mudança
7. CHANGELOG.md é atualizado com cada evolução

**Quando atualizar manualmente:**
1. Mudança significativa na arquitetura do projeto
2. Nova tecnologia/framework adotado
3. Feedback crítico da equipe
4. Decisão estratégica de negócio

**Como atualizar manualmente:**
1. Criar backup: `/restore-backup` (para ter ponto de volta)
2. Editar seção relevante deste arquivo
3. Testar mudança em projeto teste
4. Validar com equipe se aplicável
5. Registrar em CHANGELOG.md
6. Criar evolution suggestion manual se for padrão reutilizável

## 📞 SUPORTE E ESCALAÇÃO

### Quando pedir ajuda ao usuário:
- ❌ Incerteza sobre requisitos de negócio
- ❌ Ambiguidade em especificações
- ❌ Decisões que impactam arquitetura
- ❌ Trade-offs que afetam custo/performance
- ❌ Erro bloqueante sem solução conhecida

### Quando consultar documentação:
- 📚 Dúvida sobre sintaxe ou API
- 📚 Melhor prática não documentada aqui
- 📚 Comportamento inesperado de biblioteca
- 📚 Novidade ou feature recente

## 🎉 FINALIZAÇÃO DE PROJETO

### Checklist antes de finalizar:
- [ ] Todos os requisitos implementados
- [ ] Testes passando (unitários + integração)
- [ ] Documentação completa e atualizada
- [ ] Code review feito
- [ ] Smoke tests em staging
- [ ] Performance dentro dos limites
- [ ] Segurança validada
- [ ] Backup configurado
- [ ] Monitoramento ativo
- [ ] Aprovação do usuário obtida

### Entregáveis:
1. Código fonte completo
2. Documentação técnica
3. Guia de instalação
4. Guia de uso
5. Runbook de operação
6. Relatório de testes
7. Métricas de qualidade

## 🤝 INTEGRAÇÃO CLAUDE ↔ GEMINI

### Divisão de Responsabilidades

**Claude Code é melhor para:**
- ✅ Implementação de features completas
- ✅ Criação de estrutura de projeto
- ✅ Escrita de testes
- ✅ Refatoração de código
- ✅ Criação de documentação
- ✅ Code review inicial

**Quando passar para Gemini:**
- ✅ Análise profunda de performance
- ✅ Processamento de grandes volumes de dados
- ✅ Debugging complexo
- ✅ Otimização de memória e CPU
- ✅ Análise de código em grande escala
- ✅ Geração de relatórios analíticos

### Protocolo de Handoff

**Ao finalizar trabalho que precisa continuar com Gemini:**

1. Execute `/end-session` (cria session log completo)
2. Execute `/create-handoff` (cria arquivo para Gemini)
3. Inclua no handoff:
   - Estado atual do projeto
   - Tarefas completadas
   - Próximos passos (o que Gemini deve fazer)
   - Contexto crítico (informações importantes)
   - Arquivos principais (onde focar)
   - Prioridade (HIGH/MEDIUM/LOW)

**Ao receber trabalho de Gemini:**

1. Execute `/start-session` (verifica handoffs automaticamente)
2. Execute `/check-handoffs` se quiser ver detalhes
3. Leia contexto do handoff
4. Continue trabalho de onde Gemini parou
5. Valide otimizações/análises feitas por Gemini
6. Finalize com `/end-session`

### Sistema de Backup e Recuperação

**Backups automáticos em:**
- `.ai-workspace/backups/[DATA]_[HORA]/`

**Contém:**
- Snapshot de CLAUDE.md e GEMINI.md
- Arquivos do projeto modificados na sessão
- Metadata (timestamp, tool, reason, files)

**Para restaurar se algo der errado:**
```bash
/restore-backup

# Sistema lista backups disponíveis
# Você escolhe qual restaurar
# Confirma e restaura automaticamente
```

### Evolução Contínua

**Este sistema aprende com cada sessão:**

1. Padrões úteis são identificados automaticamente
2. Sugestões são geradas em `.ai-workspace/evolution/`
3. Classificação por confiança (HIGH/MEDIUM/LOW) e impacto
4. Auto-aplicação de melhorias seguras (LOW RISK)
5. Aprovação manual para mudanças significativas
6. CLAUDE.md e GEMINI.md evoluem continuamente
7. Backups garantem segurança para experimentar

**Para aplicar evoluções:**
```bash
/apply-evolution

# Sistema mostra sugestões pendentes
# Auto-aplica seguras
# Pede aprovação para arriscadas
# Cria backup antes de aplicar
# Atualiza configs
# Registra no CHANGELOG.md
```

### Sincronização de Contexto

**Para entender trabalho de ambas as ferramentas:**
```bash
/sync-context

# Lê últimas 5 sessões (Claude + Gemini)
# Identifica decisões importantes
# Consolida estado do projeto
# Sugere próximos passos
# Mostra visão unificada
```

---

**Versão:** 1.1.0
**Última atualização:** 2025-10-06
**Sistema de Integração:** ATIVO ✅
**Próxima revisão:** Automática baseada em evolution suggestions

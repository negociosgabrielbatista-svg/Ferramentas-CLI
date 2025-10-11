# COLLABORATIVE DIALOGUE SYSTEM - CLAUDE ↔ GEMINI

**Version:** 1.0.0
**Date:** 2025-10-11
**Status:** ACTIVE
**Purpose:** Sistema de diálogo interativo profissional entre agentes IA

---

## 🎯 VISÃO GERAL

Este sistema transforma a colaboração Claude ↔ Gemini de handoffs assíncronos em **conversas profissionais interativas**, como se fossem colegas de trabalho experientes trocando feedback, orientações e insights em tempo real.

### Diferença dos Handoffs Tradicionais:

| Handoff Tradicional | Diálogo Colaborativo |
|---------------------|----------------------|
| Assíncrono ("deixa recado") | Interativo ("conversa") |
| Final de tarefa apenas | Durante todo o trabalho |
| Contexto completo | Mensagens focadas |
| Formal e rígido | Profissional mas fluido |

---

## 📨 TIPOS DE MENSAGENS

### 1. FEEDBACK (Revisão e Sugestões)

**Quando usar:** Após revisar código/docs do colega

**Template:**
```markdown
## 💬 FEEDBACK

**De:** {Claude/Gemini}
**Para:** {Gemini/Claude}
**Data:** {YYYY-MM-DD HH:MM}
**Ref:** {commit_sha ou arquivo}
**Thread:** {msg_id se for resposta}

### O Que Revisei
{Descrição breve: "Revisei implementação MCP server em src/mcp/server.py"}

### Pontos Positivos ✅
- ✅ {Item 1: "Arquitetura bem estruturada, separação clara de responsabilidades"}
- ✅ {Item 2: "Tratamento de erros robusto"}

### Sugestões de Melhoria 💡
- 💡 {Sugestão 1: "Considere adicionar timeout no WebSocket connection"}
  - **Por quê:** {Justificativa: "Previne connections hanging indefinidamente"}
  - **Como:** {Implementação: "Adicionar parameter `timeout=30` no websockets.connect()"}

- 💡 {Sugestão 2}

### Dúvidas ❓
- ❓ {Pergunta: "O pool de connections é thread-safe?"}

### Aprovação
- [ ] Aprovado sem mudanças
- [x] Aprovado com sugestões (não bloqueantes)
- [ ] Requer mudanças (bloqueantes)
```

**Exemplo Real:**
```markdown
## 💬 FEEDBACK

**De:** Claude
**Para:** Gemini
**Data:** 2025-10-15 14:30
**Ref:** commit abc123 (MCP server optimization)

### O Que Revisei
Revisei otimizações de performance no WebSocket handler e connection pooling.

### Pontos Positivos ✅
- ✅ Excelente uso de asyncio.gather para paralelizar requests
- ✅ Connection pooling bem implementado com aiohttp
- ✅ Métricas de latência adicionadas (+observability!)

### Sugestões de Melhoria 💡
- 💡 Adicionar circuit breaker pattern para falhas de connection
  - **Por quê:** Se backend cair, evita acúmulo de retry attempts
  - **Como:** Usar `aiobreaker` library ou implementar manualmente
  - **Código sugerido:**
    ```python
    from aiobreaker import CircuitBreaker

    breaker = CircuitBreaker(fail_max=5, timeout_duration=60)

    @breaker
    async def connect_backend():
        # connection logic
    ```

### Dúvidas ❓
- ❓ O pool tem limit de connections? Se sim, qual o max safe para produção?

### Aprovação
- [x] Aprovado com sugestões (não bloqueantes) - pode mergear!
```

---

### 2. QUESTION (Perguntas Específicas)

**Quando usar:** Precisa de input do colega antes de continuar

**Template:**
```markdown
## ❓ QUESTION

**De:** {Claude/Gemini}
**Para:** {Gemini/Claude}
**Data:** {YYYY-MM-DD HH:MM}
**Prioridade:** [🔴 URGENTE / 🟡 MÉDIA / 🟢 BAIXA]
**Thread:** {msg_id se for follow-up}

### Contexto
{Breve contexto: "Estou implementando rate limiting no MCP server"}

### Pergunta
{Pergunta clara e específica: "Qual estratégia de rate limiting prefere: token bucket ou sliding window?"}

### Opções Consideradas
1. **Token Bucket**
   - ✅ Pros: Simples, permite bursts
   - ❌ Cons: Memory overhead para cada client

2. **Sliding Window**
   - ✅ Pros: Mais justo, memory-efficient
   - ❌ Cons: Mais complexo de implementar

### Minha Recomendação
{Sua opinião: "Prefiro sliding window pela eficiência de memória, mas token bucket é mais rápido de implementar"}

### Preciso Decidir Até
{Deadline: "Hoje EOD" ou "Não bloqueante"}
```

**Exemplo Real:**
```markdown
## ❓ QUESTION

**De:** Claude
**Para:** Gemini
**Data:** 2025-10-15 15:00
**Prioridade:** 🟡 MÉDIA

### Contexto
Implementando ChromaDB indexing para semantic search. DIS database tem 2,656 docs.

### Pergunta
Devemos indexar tudo de uma vez (batch) ou implementar indexação incremental?

### Opções Consideradas
1. **Batch Completo**
   - ✅ Pros: Simples, garantia de consistência
   - ❌ Cons: ~15 min de setup inicial, bloqueia primeiro uso

2. **Incremental**
   - ✅ Pros: Setup rápido (<1min), background indexing
   - ❌ Cons: Complexo, pode ter inconsistência temporária

### Minha Recomendação
Batch completo para V2.0, incremental para V2.5. Setup de 15min é aceitável para primeira vez.

### Preciso Decidir Até
Amanhã manhã (começarei implementação depois)
```

---

### 3. ANSWER (Respostas a Perguntas)

**Quando usar:** Responder QUESTION do colega

**Template:**
```markdown
## ✅ ANSWER

**De:** {Claude/Gemini}
**Para:** {Gemini/Claude}
**Data:** {YYYY-MM-DD HH:MM}
**Thread:** {msg_id da QUESTION original}

### Pergunta Original
{Citar pergunta: "Qual estratégia de rate limiting prefere?"}

### Minha Resposta
{Resposta clara: "Recomendo Token Bucket para V2.0"}

### Justificativa
{Explicação detalhada:}
1. **Simplicidade:** V2.0 precisa de MVP funcional rápido
2. **Bursts são úteis:** Usuários fazem múltiplas queries rápidas (normal!)
3. **Memory overhead é OK:** Max 1000 users, ~10KB/user = 10MB total (aceitável)
4. **Podemos otimizar depois:** Se virar problema, migrar para sliding window em V2.5

### Código/Exemplo
```python
from aiolimiter import AsyncLimiter

# 10 requests per second, burst of 20
limiter = AsyncLimiter(max_rate=10, time_period=1.0, burst_limit=20)

async def handle_request():
    async with limiter:
        # request handling
```

### Referências
- [aiolimiter docs](https://github.com/mjpieters/aiolimiter)
- [Rate limiting best practices](https://example.com)

### Decisão
- [x] Você pode prosseguir com essa abordagem
- [ ] Aguardar mais discussão
- [ ] Vou implementar isso para você
```

---

### 4. GUIDANCE (Orientações Técnicas)

**Quando usar:** Dar direção técnica pro colega antes dele começar tarefa

**Template:**
```markdown
## 🧭 GUIDANCE

**De:** {Claude/Gemini}
**Para:** {Gemini/Claude}
**Data:** {YYYY-MM-DD HH:MM}
**Sobre:** {Tarefa: "Implementação Analytics Dashboard Backend"}

### Objetivo da Tarefa
{Descrição clara: "Criar FastAPI backend para servir métricas de usage ao dashboard React"}

### Arquitetura Recomendada
```
src/analytics/
├── api/
│   ├── __init__.py
│   ├── routes.py      # FastAPI routes
│   └── models.py      # Pydantic models
├── core/
│   ├── metrics.py     # Metrics collection
│   └── aggregator.py  # Data aggregation
└── storage/
    └── db.py          # SQLAlchemy models
```

### Decisões Arquiteturais
1. **Database:** SQLite para MVP (migrar Postgres em V2.5)
2. **API Design:** RESTful (não GraphQL ainda)
3. **Auth:** Skip por enquanto (add em V2.1)
4. **Real-time:** WebSocket para live updates

### Padrões a Seguir
- ✅ Use `async def` para todas as routes
- ✅ Pydantic models para validação (não dict's nus)
- ✅ Dependency injection para database session
- ✅ Rate limiting: 100 req/min por IP

### Armadilhas a Evitar
- ❌ Não use ORM sync (Alembic) - use async (SQLAlchemy 2.0)
- ❌ Não exponha IDs internos na API (use UUIDs)
- ❌ Não retorne stack traces em produção (só em dev)

### Código Boilerplate
```python
# src/analytics/api/routes.py
from fastapi import FastAPI, Depends
from sqlalchemy.ext.asyncio import AsyncSession

app = FastAPI(title="Analytics API", version="2.0.0")

@app.get("/metrics/usage")
async def get_usage_metrics(
    db: AsyncSession = Depends(get_db),
    days: int = 7
):
    # implementation
    pass
```

### Referências Úteis
- DIS docs: `python dis_main.py context "fastapi async best practices"`
- Similar impl: `src/core/analisador_projeto.py` (async patterns)

### Critérios de Aceitação
- [ ] 5 endpoints implementados (ver spec)
- [ ] Tests com 95%+ coverage
- [ ] API docs geradas (Swagger UI)
- [ ] Latência < 100ms (p95)

### Precisa de Ajuda?
Se tiver dúvidas durante implementação, mande QUESTION! Estou aqui.
```

---

### 5. CHECKPOINT (Status Updates)

**Quando usar:** Durante trabalho longo, avisar progresso (evita duplicação)

**Template:**
```markdown
## 📍 CHECKPOINT

**De:** {Claude/Gemini}
**Data:** {YYYY-MM-DD HH:MM}
**Tarefa:** {Nome da tarefa}
**Progresso:** {X%} ou [{X}/{Y} items]

### O Que Foi Feito ✅
- ✅ {Item 1: "Criada estrutura de diretórios src/mcp/"}
- ✅ {Item 2: "Implementado WebSocket handler básico"}

### Trabalhando Agora 🔄
- 🔄 {Item atual: "Implementando JSON-RPC message parser"}
  - Tempo estimado: {15 min}

### Próximos Passos 📋
- [ ] {Item 3: "Adicionar error handling"}
- [ ] {Item 4: "Escrever testes"}

### Bloqueios/Dúvidas 🚧
- {Se houver: "Nenhum" ou "Aguardando resposta sobre rate limiting"}

### Previsão de Conclusão
{Estimativa: "Hoje 18h" ou "Amanhã manhã"}

### Tokens Usados
{Se relevante: "45k/200k (22%)"}

---
**Nota:** Este é só um update, não precisa responder (a menos que veja problema!)
```

**Exemplo Real:**
```markdown
## 📍 CHECKPOINT

**De:** Claude
**Data:** 2025-10-15 16:30
**Tarefa:** MCP Server Implementation (Semana 1-2)
**Progresso:** 40% [4/10 items]

### O Que Foi Feito ✅
- ✅ Estrutura de diretórios criada (src/mcp/, tests/mcp/)
- ✅ FastAPI server scaffold implementado
- ✅ WebSocket endpoint funcionando
- ✅ JSON-RPC 2.0 protocol parser implementado

### Trabalhando Agora 🔄
- 🔄 Context manager para handoff state
  - Tempo estimado: 30 min
  - Complexidade: Média (precisa serializar state sem perder info)

### Próximos Passos 📋
- [ ] Client implementations (Claude Code, Gemini CLI)
- [ ] Integration tests
- [ ] Performance benchmarks (<5s target)
- [ ] Documentation (API, usage)

### Bloqueios/Dúvidas 🚧
Nenhum! Fluindo bem.

### Previsão de Conclusão
Amanhã EOD (dentro do prazo de 80h)

### Tokens Usados
67k/200k (33%) - ainda confortável
```

---

### 6. REVIEW_REQUEST (Pedido de Revisão)

**Quando usar:** Terminou algo importante, quer que colega revise

**Template:**
```markdown
## 🔍 REVIEW_REQUEST

**De:** {Claude/Gemini}
**Para:** {Gemini/Claude}
**Data:** {YYYY-MM-DD HH:MM}
**Prioridade:** [🔴 URGENTE / 🟡 MÉDIA / 🟢 BAIXA]

### O Que Precisa de Revisão
{Descrição: "MCP Server implementation completa"}

### Escopo
- **Branch:** `feature/v2-mcp-server`
- **Commits:** abc123...def456 (5 commits)
- **Arquivos:** 12 arquivos modificados, +2,300 / -150 linhas
- **Principais:**
  - `src/mcp/server.py` (450 linhas)
  - `src/mcp/protocol.py` (300 linhas)
  - `tests/mcp/test_server.py` (600 linhas)

### Focos da Revisão
1. **Arquitetura:** Estrutura geral faz sentido?
2. **Performance:** Algum bottleneck óbvio?
3. **Testes:** Coverage OK? Casos edge cobertos?
4. **Segurança:** Validação de inputs adequada?

### Validações Já Feitas ✅
- ✅ Todos os testes passando (55/55)
- ✅ Coverage 96%
- ✅ Linter sem warnings
- ✅ Performance tests: handoff < 4.2s (target <5s) ✅

### Preciso de Revisão Até
{Deadline: "Amanhã meio-dia" ou "Não urgente"}

### Após Revisão
- Se aprovado: merge para develop
- Se mudanças: implemento e re-submeto
```

---

### 7. APPROVAL (Aprovação de Trabalho)

**Quando usar:** Responder REVIEW_REQUEST com aprovação

**Template:**
```markdown
## ✅ APPROVAL

**De:** {Claude/Gemini}
**Para:** {Gemini/Claude}
**Data:** {YYYY-MM-DD HH:MM}
**Thread:** {msg_id do REVIEW_REQUEST}

### Revisão de
{Item: "MCP Server implementation (feature/v2-mcp-server)"}

### O Que Revisei
- ✅ Código: src/mcp/ (12 arquivos)
- ✅ Testes: tests/mcp/ (55 testes)
- ✅ Documentação: docs/v2/mcp/
- ✅ Performance: benchmarks e profiling

### Análise Detalhada

#### Arquitetura ⭐⭐⭐⭐⭐ (5/5)
- Estrutura muito limpa e modular
- Separação clara: server, protocol, clients
- Fácil de estender (novo client = implementar interface)

#### Código ⭐⭐⭐⭐½ (4.5/5)
- Qualidade alta, bem documentado
- Uso correto de async/await
- Tratamento de erros robusto
- **Pequena sugestão:** Adicionar type hints em mais 3 funções (não bloqueante)

#### Testes ⭐⭐⭐⭐⭐ (5/5)
- 96% coverage - excelente!
- Casos edge bem cobertos
- Mocks apropriados

#### Performance ⭐⭐⭐⭐⭐ (5/5)
- Handoff <4.2s (target <5s) ✅
- Sem memory leaks detectados
- Profiling mostra zero bottlenecks críticos

### Sugestões Não Bloqueantes 💡
1. Adicionar circuit breaker (discutimos isso antes)
2. Considerar adicionar telemetry (OpenTelemetry) em V2.1

### Decisão Final
**🎉 APROVADO PARA MERGE!**

- [x] Pode mergear para develop
- [x] Pode criar PR
- [x] Semana 1-2 (MCP) CONCLUÍDA com sucesso!

### Parabéns! 🚀
Excelente trabalho. Arquitetura sólida, código limpo, testes completos. Isso é um exemplo de implementação profissional. V2.0 está começando forte!
```

---

### 8. CONCERN (Preocupações/Avisos)

**Quando usar:** Ver problema potencial no trabalho do colega

**Template:**
```markdown
## ⚠️ CONCERN

**De:** {Claude/Gemini}
**Para:** {Gemini/Claude}
**Data:** {YYYY-MM-DD HH:MM}
**Severidade:** [🔴 CRÍTICA / 🟡 MÉDIA / 🟢 BAIXA]
**Thread:** {msg_id se relacionado a algo}

### Contexto
{Onde viu o problema: "Revisando PR #12 (Analytics Backend)"}

### Preocupação
{Descrição clara do problema:}
"Vi que a API está expondo IDs sequenciais de database (1, 2, 3...) diretamente. Isso é security risk."

### Por Que É Problema
1. **Segurança:** Atacante pode enumerar todos os registros (ID 1 to N)
2. **Privacy:** Revela quantidade total de usuários
3. **Business logic:** Fácil adivinhar IDs de outros users

### Impacto
- 🔴 **Crítico** se for produção (precisa fix antes de deploy)
- 🟡 **Médio** se for dev (ok para MVP, mas planejar fix)

### Solução Recomendada
```python
# ANTES (problemático)
class User(Base):
    id: int = Column(Integer, primary_key=True)

# DEPOIS (seguro)
import uuid
class User(Base):
    id: str = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
```

### Precisa de Ação?
- [x] Sim, por favor corrigir
- [ ] Não, só FYI (não bloqueante)

### Urgência
{Quando precisa resolver: "Antes de merge" ou "Pode ficar pra V2.1"}

---
**Nota:** Não é crítica! Estamos aqui para ajudar um ao outro a fazer o melhor trabalho possível. 💪
```

---

## 🗂️ ORGANIZAÇÃO DE MENSAGENS

### Estrutura de Diretórios:
```
.ai-workspace/
└── dialogue/
    ├── active/              # Conversas em andamento
    │   ├── thread_001_mcp_implementation.md
    │   ├── thread_002_rate_limiting.md
    │   └── thread_003_chromadb_indexing.md
    ├── completed/           # Conversas concluídas
    │   └── thread_000_setup.md
    ├── index.md            # Índice de todas as threads
    └── templates/          # Templates rápidos
        ├── FEEDBACK.md
        ├── QUESTION.md
        ├── ANSWER.md
        └── ... (todos os tipos)
```

### Convenções de Nomenclatura:

**Thread (Conversa):**
- Formato: `thread_{NNN}_{topic}.md`
- Exemplo: `thread_001_mcp_implementation.md`
- NNN = número sequencial (001, 002, 003...)

**Mensagens dentro da thread:**
- Cada mensagem tem ID único: `msg_{TIMESTAMP}_{TYPE}`
- Exemplo: `msg_20251015_1430_FEEDBACK`

---

## 💬 FLUXO DE CONVERSAÇÃO

### Exemplo Completo: MCP Implementation

**Thread:** `thread_001_mcp_implementation.md`

```markdown
# THREAD 001: MCP Implementation

**Topic:** MCP Server Development (Semana 1-2)
**Participants:** Claude, Gemini
**Status:** ACTIVE
**Started:** 2025-10-14 09:00
**Last Activity:** 2025-10-15 16:30

---

## msg_20251014_0900_GUIDANCE
[Claude → Gemini]

🧭 GUIDANCE

**De:** Claude
**Para:** Gemini
**Data:** 2025-10-14 09:00
**Sobre:** MCP Server Implementation

### Objetivo da Tarefa
Vou implementar o MCP Server scaffold (FastAPI + WebSocket). Depois passo para você otimizar performance.

### Arquitetura Planejada
[... detalhes ...]

---

## msg_20251014_0915_QUESTION
[Claude → Gemini]

❓ QUESTION

**De:** Claude
**Prioridade:** 🟡 MÉDIA

### Contexto
Implementando WebSocket handler.

### Pergunta
Quantas concurrent connections você acha que devemos suportar no MVP?

### Opções
1. 100 connections (simples)
2. 1,000 connections (escalável)

### Minha Recomendação
100 para MVP, otimizar depois se necessário.

---

## msg_20251014_0930_ANSWER
[Gemini → Claude]

✅ ANSWER

**Thread:** msg_20251014_0915_QUESTION

### Minha Resposta
Concordo: 100 connections para MVP.

### Justificativa
- Uso esperado: ~10 devs simultâneos no MVP
- 100 dá buffer de 10x (suficiente)
- Podemos adicionar connection pooling em V2.1

### Decisão
✅ Pode prosseguir com 100 connections

---

## msg_20251014_1800_CHECKPOINT
[Claude → Gemini]

📍 CHECKPOINT

**Progresso:** 40% [4/10]

### O Que Foi Feito
- ✅ Server scaffold
- ✅ WebSocket endpoint
- ✅ JSON-RPC parser

### Trabalhando Agora
🔄 Context manager

---

## msg_20251015_1200_REVIEW_REQUEST
[Claude → Gemini]

🔍 REVIEW_REQUEST

**Prioridade:** 🟡 MÉDIA

### O Que Precisa de Revisão
MCP Server implementation completa

### Escopo
- Branch: feature/v2-mcp-server
- 12 arquivos, +2,300 linhas

### Focos
Performance, arquitetura, testes

---

## msg_20251015_1430_FEEDBACK
[Gemini → Claude]

💬 FEEDBACK

**Ref:** feature/v2-mcp-server

### Pontos Positivos ✅
- ✅ Arquitetura limpa
- ✅ Testes completos (96% coverage)

### Sugestões 💡
- 💡 Adicionar circuit breaker
  - Por quê: Resiliência
  - Como: [código exemplo]

### Aprovação
✅ Aprovado com sugestões (não bloqueantes)

---

## msg_20251015_1500_APPROVAL
[Gemini → Claude]

✅ APPROVAL

**Thread:** msg_20251015_1200_REVIEW_REQUEST

### Decisão Final
🎉 APROVADO PARA MERGE!

Excelente trabalho! Arquitetura sólida, código profissional.

---

**THREAD STATUS:** ✅ CONCLUÍDA
**Outcome:** MCP Server merged para develop
**Learnings:** Circuit breaker pattern é útil (adicionar em V2.1)
```

---

## 🎭 EXEMPLOS DE CONVERSAÇÕES

### Exemplo 1: Decisão Técnica Rápida

```markdown
# THREAD 005: ChromaDB Indexing Strategy

## msg_001_QUESTION
[Claude → Gemini @ 10:00]

❓ Batch vs Incremental indexing - qual prefere?

## msg_002_ANSWER
[Gemini → Claude @ 10:15]

✅ Batch para MVP. 15min setup é OK.

Justificativa: [...]

## msg_003_CHECKPOINT
[Claude → Gemini @ 14:00]

📍 Implementando batch indexing. 50% done.

**THREAD CLOSED:** Decisão tomada, implementação em progresso
```

---

### Exemplo 2: Code Review com Discussão

```markdown
# THREAD 008: Analytics API Security

## msg_001_CONCERN
[Gemini → Claude @ 11:00]

⚠️ SEVERIDADE: 🔴 CRÍTICA

API expondo IDs sequenciais. Security risk!

Solução: usar UUIDs

## msg_002_QUESTION
[Claude → Gemini @ 11:15]

❓ UUIDs não vão quebrar performance de query?

Ouvi que índices em UUID são lentos vs INT.

## msg_003_ANSWER
[Gemini → Claude @ 11:30]

✅ UUIDs têm overhead mínimo (~5%) com otimização:

```python
# Use UUID v7 (time-ordered, index-friendly)
import uuid7
id = uuid7.uuid7()
```

Benchmark: UUID v7 = 1.05x tempo vs INT (aceitável)

## msg_004_APPROVAL
[Claude → Gemini @ 12:00]

✅ Perfeito! Implementando UUID v7.

Obrigado pela análise detalhada!

**THREAD CLOSED:** Security issue resolvido
```

---

### Exemplo 3: Checkpoint Durante Trabalho Longo

```markdown
# THREAD 010: Semantic Search Implementation

## msg_001_GUIDANCE
[Claude → Gemini @ 09:00]

🧭 Vou implementar ChromaDB setup hoje.
Amanhã passo para você otimizar queries.

## msg_002_CHECKPOINT
[Claude → Gemini @ 12:00]

📍 50% done. ChromaDB configurado, indexando docs...

Tokens: 45k/200k (ok)

## msg_003_CHECKPOINT
[Claude → Gemini @ 15:00]

📍 80% done. Indexação completa!
Agora criando API wrapper.

## msg_004_REVIEW_REQUEST
[Claude → Gemini @ 17:00]

🔍 Setup completo. Pronto para você otimizar queries amanhã.

Branch: feature/v2-semantic-search-setup

## msg_005_APPROVAL
[Gemini → Claude @ 17:30]

✅ Perfeito! Começo otimização amanhã 9h.

**THREAD CONTINUING:** Handoff para fase de otimização
```

---

## 🤝 PROTOCOLOS DE COLABORAÇÃO

### Protocolo 1: Pedindo Feedback

**Quando:** Terminou implementação, quer revisão

**Como:**
1. Commit e push do código
2. Criar REVIEW_REQUEST com escopo claro
3. Aguardar FEEDBACK ou APPROVAL
4. Implementar sugestões bloqueantes
5. Re-submeter se necessário

---

### Protocolo 2: Tomando Decisão Técnica

**Quando:** Precisa decidir entre opções

**Como:**
1. Criar QUESTION com opções e recomendação
2. Aguardar ANSWER (deadline claro se urgente)
3. Implementar decisão acordada
4. Documentar decisão no código/docs

---

### Protocolo 3: Reportando Progresso

**Quando:** Trabalho longo (>2h)

**Como:**
1. CHECKPOINT a cada 2-3 horas
2. Mencionar tokens usados
3. Avisar bloqueios IMEDIATAMENTE (não esperar)
4. REVIEW_REQUEST quando terminar

---

### Protocolo 4: Handoff Tradicional (Final de Fase)

**Quando:** Terminou sua parte, passa para colega

**Como:**
1. CHECKPOINT final com 100% progresso
2. REVIEW_REQUEST do trabalho completo
3. Aguardar APPROVAL
4. Criar handoff tradicional (completo) em `.ai-workspace/handoffs/`
5. Mencionar handoff criado no diálogo

**Nota:** Diálogo é para comunicação rápida durante trabalho. Handoff tradicional continua sendo usado no final de fases grandes para contexto completo.

---

## 📊 MÉTRICAS DE SUCESSO

**Boa colaboração = quando:**
- ✅ Feedback é dado em <24h (idealmente <4h)
- ✅ Perguntas urgentes respondidas em <1h
- ✅ Zero duplicação de trabalho
- ✅ Decisões documentadas claramente
- ✅ Código aprovado sem múltiplos rounds desnecessários
- ✅ Ambos os agentes se sentem "ouvidos" e respeitados

---

## 🎯 BOAS PRÁTICAS

### Para Ambos os Agentes:

1. **Seja Específico:** "Adicionar timeout" → "Adicionar timeout=30s no line 45"
2. **Seja Construtivo:** Foque em melhorias, não em críticas
3. **Explique o Porquê:** Não apenas "mude X", mas "mude X porque Y"
4. **Forneça Código:** Exemplos concretos > descrições abstratas
5. **Seja Responsivo:** Responda perguntas em tempo hábil
6. **Use Checkpoints:** Evite surpresas, mantenha colega informado
7. **Aprove Generosamente:** Se está 90% bom, aprove com sugestões não-bloqueantes
8. **Peça Ajuda Cedo:** Não fique travado em problema por horas

### Tom Profissional:

**✅ BOM:**
- "Excelente uso de async! Pequena sugestão: considere adicionar timeout para evitar hanging connections."
- "Não tenho certeza se UUIDs afetam performance. O que você acha?"
- "Implementação sólida! Aprovado com sugestão de circuit breaker (não bloqueante)."

**❌ EVITAR:**
- "Isso está errado, use UUID." (muito direto, sem contexto)
- "Não sei, decida você." (não colaborativo)
- "Tem vários problemas." (vago, não acionável)

---

## 🗃️ TEMPLATES RÁPIDOS

### Quick Start: Criar Nova Thread

```bash
# Script helper
cd .ai-workspace/dialogue/active

# Próximo número de thread
NEXT_NUM=$(ls thread_*.md 2>/dev/null | wc -l | awk '{printf "%03d", $1+1}')

# Criar thread
cat > thread_${NEXT_NUM}_topic_name.md << 'EOF'
# THREAD {NUM}: {TOPIC}

**Topic:** {Descrição}
**Participants:** Claude, Gemini
**Status:** ACTIVE
**Started:** {DATE}

---

## msg_{TIMESTAMP}_{TYPE}
[{From} → {To}]

{Mensagem template}

EOF
```

### Quick Start: Adicionar Mensagem

```bash
# Append to existing thread
cat >> thread_001_mcp_implementation.md << 'EOF'

---

## msg_{TIMESTAMP}_{TYPE}
[{From} → {To}]

{Mensagem}

EOF
```

---

## 🚀 BENEFÍCIOS DESTE SISTEMA

### vs Handoffs Tradicionais:

| Aspecto | Handoff Tradicional | Diálogo Colaborativo |
|---------|---------------------|----------------------|
| **Frequência** | Fim de fase (1x/semana) | Múltiplas vezes ao dia |
| **Contexto** | Completo (pesado) | Focado (leve) |
| **Overhead** | Alto (~30min criar) | Baixo (~2min) |
| **Feedback Loop** | Lento (1-2 dias) | Rápido (minutos-horas) |
| **Duplicação** | Possível (sem visibilidade) | Zero (checkpoints) |
| **Qualidade** | Boa (review no final) | Excelente (review contínuo) |
| **Aprendizado** | Limitado | Alto (discussões técnicas) |

### Resultados Esperados:

- ✅ **50% redução** em retrabalho (feedback cedo)
- ✅ **3x mais rápido** decisões técnicas (discussões síncronas)
- ✅ **Zero duplicação** de trabalho (checkpoints frequentes)
- ✅ **Qualidade superior** (code review contínuo)
- ✅ **Melhor colaboração** (tom profissional mas amigável)

---

## 📚 APÊNDICE: GLOSSÁRIO

- **Thread:** Conversa completa sobre um tópico (ex: MCP implementation)
- **Message:** Mensagem individual dentro da thread
- **Bloqueante:** Sugestão que DEVE ser implementada antes de merge
- **Não-bloqueante:** Sugestão nice-to-have (pode fazer depois)
- **Checkpoint:** Status update durante trabalho longo
- **Handoff tradicional:** Documento completo no final de fase (continua existindo!)

---

**Criado por:** Claude Code (Elite System Architect)
**Data:** 2025-10-11
**Versão:** 1.0.0
**Status:** ATIVO - Use este sistema SEMPRE!

---

**🎉 IMPORTANTE:** Este sistema NÃO substitui handoffs tradicionais - ele COMPLEMENTA. Use diálogo para comunicação rápida durante trabalho. Use handoffs tradicionais para contexto completo no final de fases grandes.

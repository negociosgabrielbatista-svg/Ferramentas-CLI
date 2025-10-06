# 🤝 Guia de Uso - Sistema de Integração Claude ↔ Gemini

Guia prático para usar o sistema de integração, registro e evolução automática.

---

## ⚡ Quick Start - Primeira Sessão

### No Claude Code:

```bash
# 1. Inicie sempre com:
/start-session

# O sistema automaticamente:
# ✅ Verifica handoffs pendentes de Gemini
# ✅ Lê últimas 3 sessões (contexto)
# ✅ Cria backup inicial
# ✅ Inicia session log

# 2. Trabalhe normalmente no projeto
# ... seu código aqui ...

# 3. Ao finalizar:
/end-session

# O sistema automaticamente:
# ✅ Completa session log
# ✅ Calcula quality score
# ✅ Cria backup final
# ✅ Registra evolution suggestions
```

---

## 🔄 Handoff Claude → Gemini

### Quando passar trabalho para Gemini?

- ✅ Implementou feature mas performance < 5s
- ✅ Código funciona mas usa muita memória
- ✅ Precisa processar grande volume de dados
- ✅ Precisa análise profunda de bottlenecks
- ✅ Debugging complexo necessário

### Como fazer handoff:

```bash
# No Claude Code, após terminar seu trabalho:

/create-handoff

# O sistema perguntará:
# - Prioridade? (HIGH/MEDIUM/LOW)
# - Razão do handoff?
# - O que Gemini deve fazer?

# Exemplo de resposta:
"Prioridade: HIGH
Razão: Performance degradation em processamento de dados
Gemini deve: Analisar bottlenecks e otimizar queries do database"

# Sistema cria: .ai-workspace/handoffs/to_gemini_[DATA]_[HORA].md
```

### O que incluir no handoff:

```markdown
✅ Estado atual (o que você fez)
✅ Arquivos principais modificados
✅ Issue específico que precisa resolver
✅ Contexto crítico (ex: "db tem 1M+ registros")
✅ Próximos passos sugeridos
✅ Prioridade e urgência
```

---

## 🔄 Handoff Gemini → Claude

### No Gemini CLI:

**Gemini deve criar manualmente:**

`.ai-workspace/handoffs/to_claude_[DATA]_[HORA].md`

**Formato:**

```markdown
# Handoff: Gemini → Claude

## Metadata
- From: Gemini
- To: Claude
- Priority: HIGH
- Created: 2025-10-06 14:30:00
- Project: /path/to/project

## Reason for Handoff
Performance otimizada, precisa validação e atualização de docs

## What Was Done
- ✅ Profiled código com cProfile
- ✅ Identificado bottleneck em data processing
- ✅ Otimizado com vetorização (pandas → numpy)
- ✅ Adicionado caching Redis
- ✅ Performance: 15s → 2s (7.5x faster)

## What Needs to Be Done
1. [ ] Validar otimizações funcionam em prod
2. [ ] Atualizar testes de performance
3. [ ] Documentar mudanças no README
4. [ ] Adicionar configuração Redis ao docker-compose

## Critical Context
- Otimização usa numpy vectorization
- Requer Redis para caching (opcional mas recomendado)
- Backward compatible

## Files Modified
```
src/data/processor.py - Otimizado (linhas 45-89)
config/redis.conf - Adicionado
tests/performance/test_benchmarks.py - Criado
```

## Recommendations
- Testar com dataset real antes de deploy
- Monitorar uso de memória Redis
- Considerar TTL para cache (1 hora?)
```

### No Claude Code (receber handoff):

```bash
/check-handoffs

# Sistema mostra:
# "📬 Handoff pendente de Gemini!"
# - Prioridade: HIGH
# - Criado: 2025-10-06 14:30:00
# - Razão: Performance otimizada...

# Continuar trabalho:
# ... validar otimizações ...
# ... atualizar docs ...
# ... criar testes ...

/end-session
```

---

## 📊 Verificar Contexto Consolidado

```bash
/sync-context

# Sistema mostra:
# 📊 Contexto das últimas 5 sessões (Claude + Gemini)
#
# Claude (3 sessões):
# - 2025-10-06 10:00: Implementou feature X
# - 2025-10-06 11:30: Adicionou testes
# - 2025-10-06 13:00: Criou documentação
#
# Gemini (2 sessões):
# - 2025-10-06 12:00: Analisou performance
# - 2025-10-06 14:30: Otimizou queries
#
# Decisões Importantes:
# - Arquitetura: Microserviços
# - Database: PostgreSQL com indexação
# - Cache: Redis implementado
#
# Próximos Passos Sugeridos:
# 1. Deploy em staging
# 2. Monitorar métricas 24h
# 3. Deploy em produção
```

---

## 🔄 Sistema de Evolução Automática

### Como funciona:

```mermaid
graph TD
    A[Trabalho em sessão] --> B[Padrão útil identificado]
    B --> C[Suggestion gerada automaticamente]
    C --> D{Confiança & Impacto}
    D -->|LOW RISK| E[Auto-aplicada]
    D -->|MEDIUM/HIGH| F[Requer aprovação]
    E --> G[Backup criado]
    F --> H[Usuário aprova?]
    H -->|Sim| G
    H -->|Não| I[Descartada]
    G --> J[CLAUDE.md/GEMINI.md atualizados]
    J --> K[CHANGELOG.md atualizado]
```

### Aplicar evoluções:

```bash
/apply-evolution

# Sistema mostra:
# 🔄 3 Evolution Suggestions Pendentes
#
# [AUTO-APLICÁVEL - LOW RISK]
# 1. Add Redis caching pattern to RAG template
#    Confidence: HIGH | Impact: MEDIUM
#    → Será aplicado automaticamente
#
# [REQUER APROVAÇÃO - MEDIUM RISK]
# 2. Change default chunk_size from 1000 to 500
#    Confidence: MEDIUM | Impact: MEDIUM
#    → Deseja aplicar? (s/n)
#
# [REQUER APROVAÇÃO - HIGH RISK]
# 3. Modify architectural decision in CLAUDE.md
#    Confidence: LOW | Impact: HIGH
#    → Deseja aplicar? (s/n)

# Você responde s/n para cada suggestion MEDIUM/HIGH
# Sistema:
# ✅ Cria backup antes de aplicar
# ✅ Aplica mudanças aprovadas
# ✅ Atualiza CHANGELOG.md
# ✅ Mostra diff do que mudou
```

---

## 💾 Sistema de Backup e Restore

### Backups automáticos em:

```
.ai-workspace/backups/
├── 2025-10-06_100000/  ← Início da sessão 10:00
│   ├── CLAUDE.md
│   ├── GEMINI.md
│   ├── .clauderc
│   ├── project_files/
│   └── metadata.json
├── 2025-10-06_133000/  ← Antes de apply evolution
├── 2025-10-06_140000/  ← Fim da sessão 14:00
└── ...
```

### Restaurar backup:

```bash
/restore-backup

# Sistema lista:
# 📦 Backups Disponíveis:
#
# 1. 2025-10-06 14:00:00
#    Tool: claude
#    Reason: end_session
#    Files: 12
#    Size: 250 KB
#    ✅ Can restore
#
# 2. 2025-10-06 13:30:00
#    Tool: claude
#    Reason: before_evolution_apply
#    Files: 10
#    Size: 245 KB
#    ✅ Can restore
#
# 3. 2025-10-06 10:00:00
#    Tool: claude
#    Reason: start_session
#    Files: 8
#    Size: 230 KB
#    ✅ Can restore
#
# Qual backup restaurar? (número ou timestamp)

# Você escolhe: 2

# Sistema:
# ⚠️ ATENÇÃO: Isso vai substituir:
#   - CLAUDE.md
#   - GEMINI.md
#   - .clauderc
#   - 10 arquivos do projeto
#
# Confirma restore? (s/n)

# Você: s

# ✅ Backup restaurado com sucesso!
# 📝 Log criado em: .ai-workspace/sessions/restore_log_[DATA].md
```

---

## 📋 Boas Práticas

### ✅ Sempre Fazer:

1. **Iniciar sessão:** `/start-session`
2. **Verificar handoffs:** Automático no start, mas pode usar `/check-handoffs`
3. **Finalizar sessão:** `/end-session`
4. **Criar handoff:** Quando passar trabalho para outra ferramenta
5. **Aplicar evoluções:** Periodicamente com `/apply-evolution`

### ❌ Evitar:

1. **NÃO** esquecer de finalizar sessão (session log fica incompleto)
2. **NÃO** aplicar evolutions sem ler as suggestions
3. **NÃO** deletar backups manualmente (sistema gerencia automaticamente)
4. **NÃO** editar handoff files depois de criados
5. **NÃO** trabalhar sem verificar handoffs pendentes primeiro

---

## 🎯 Cenários de Uso

### Cenário 1: Desenvolvimento Solo

```bash
# Você usa só Claude
/start-session
# ... implementa feature ...
/end-session

# Sistema evolui sozinho baseado no seu trabalho!
```

### Cenário 2: Claude → Gemini → Claude

```bash
# Claude implementa
/start-session
# ... implementa feature ...
/create-handoff  # "Gemini, otimize performance"
/end-session

# Gemini otimiza (cria handoff manual)

# Claude valida
/start-session  # Detecta handoff de Gemini automaticamente
/check-handoffs  # Ver detalhes
# ... valida otimizações ...
/end-session
```

### Cenário 3: Evolução Contínua

```bash
# Após 10 sessões, muitos patterns identificados
/apply-evolution

# Sistema auto-aplica melhorias seguras
# Você aprova mudanças significativas
# CLAUDE.md e GEMINI.md evoluem!
```

---

## 🔍 Localização dos Arquivos

```
.ai-workspace/
├── SESSION-TEMPLATE.md           # Template de sessão
├── INTEGRATION-PROTOCOL.md       # Protocolo completo
├── sessions/                     # Logs de todas as sessões
│   ├── 2025-10-06_100000_claude.md
│   ├── 2025-10-06_143000_gemini.md
│   └── ...
├── handoffs/                     # Comunicação entre ferramentas
│   ├── to_claude_2025-10-06_143000.md
│   ├── to_gemini_2025-10-06_130000.md
│   └── ...
├── evolution/                    # Suggestions de melhoria
│   ├── suggestions_2025-10-06.md
│   └── ...
└── backups/                      # Backups automáticos
    ├── 2025-10-06_100000/
    ├── 2025-10-06_140000/
    └── ...
```

---

## ❓ FAQ

### P: E se eu esquecer de fazer /start-session?

**R:** Não é crítico, mas você perde:
- Verificação automática de handoffs pendentes
- Contexto das sessões anteriores
- Backup inicial
- Session log completo

### P: Posso deletar sessions antigas?

**R:** Sim, mas mantenha pelo menos as últimas 10 sessões.
O `/sync-context` usa as últimas 5 para entender o projeto.

### P: E se a evolução automática quebrar algo?

**R:** Sempre há backup antes! Use `/restore-backup` para voltar.

### P: Como Gemini cria handoffs sem comandos?

**R:** Manualmente, criando arquivo em `.ai-workspace/handoffs/to_claude_*.md`
seguindo o formato do INTEGRATION-PROTOCOL.md.

### P: Quantos backups são mantidos?

**R:** Todos! Mas você pode limpar manualmente se quiser.
Recomendo manter pelo menos 1 semana de backups.

---

## 🚀 Começando Agora

```bash
# 1. Vá para seu projeto
cd /path/to/your/project

# 2. Inicie primeira sessão
/start-session

# 3. Trabalhe normalmente
# ... código ...

# 4. Finalize
/end-session

# Pronto! Sistema já está registrando e aprendendo! 🎉
```

---

**Este sistema torna Claude e Gemini uma equipe integrada que aprende e evolui continuamente!** 🤖🤝🤖

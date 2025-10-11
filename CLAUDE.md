# CLAUDE CODE - AI DEVTOOLS CLI V2

**Projeto:** AI DevTools CLI V2 - Auto-Configurador
**Versão:** 1.0.6
**Última Atualização:** 2025-10-09
**Status:** MVP V1.0 COMPLETO ✅ - FASE 6 (Testes e Validação) - CONCLUÍDA

---

## 🎯 CONTEXTO DO PROJETO

### O que é este projeto?
Sistema CLI que **analisa projetos automaticamente** e **gera configurações personalizadas** de `CLAUDE.md` e `GEMINI.md`, reduzindo tempo de setup de **4 horas para 15 minutos** (94% de economia).

### Objetivo Principal:
Automatizar configuração de Claude Code e Gemini CLI para projetos de desenvolvimento, eliminando alucinações e melhorando qualidade do código em 80%.

### Stack Tecnológico:
- **Python 3.10+** (linguagem principal)
- **Rich** (CLI interface bonita)
- **Click** (CLI framework)
- **Pydantic** (validação de dados)
- **SQLite** (DIS database)
- **pytest** (testes, coverage > 80%)

### Tipo de Projeto:
**Híbrido** (Development + Planning + Product)

---

## 📋 ESTADO ATUAL DO PROJETO

### ✅ O que JÁ ESTÁ PRONTO:

#### Planejamento (100% completo):
- [x] **PLANO-MVP-V1.0-INTEGRADO-FINAL.md** (15,000+ linhas) - Plano mestre completo
- [x] **ROADMAP-COMPLETO-EVOLUCAO.md** - Jornada V1.0 → V3.0
- [x] **PRD** - Product Requirements Document
- [x] **ANALISE-CRITICA-VIABILIDADE-PLANO.md** - Score 88/100
- [x] **CHECKLIST-VALIDACAO-FINAL-SUPER-HEROI.md** - 90% recursos prontos

#### Sistema de Navegação (100% completo ⭐ NOVO):
- [x] **plans/README.md** - Hub central de navegação
- [x] **plans/SIDEBAR-NAVEGACAO-COMPLETA.md** - Estrutura hierárquica visual completa
- [x] **plans/MAPA-EXECUCAO-MVP.md** - Checklists executáveis fase por fase
- [x] **plans/DELEGACAO-AGENTES.md** - Matriz FASE × AGENTE completa
- [x] **plans/FEATURE-PROJECT-ORGANIZATION.md** - Spec da FASE 1.5

#### Agentes (Estrutura Híbrida v2.0):
- [x] **agent-tech-lead.md** (antigo Backend Architect)
- [x] **agent-project-organizer.md**
- [x] **agent-qa-engineer.md** (antigo QA Tester)
- [x] **agent-technical-writer.md**
- [x] **Novos Agentes:** Product Owner, UX/UI Designer, Backend/Frontend Developer, DevOps Engineer, Database Admin.
- [x] **agents/README.md** - Índice de agentes atualizado.

#### Documentação Técnica:
- [x] **docs/GUIA-INICIO-RAPIDO.md** - Setup em 5 minutos
- [x] **docs/FLOWCHART.md** - 9 diagramas Mermaid
- [x] **docs/ARQUITETURA.md**
- [x] **docs/PADROES-CODIGO.md**
- [x] **docs/DIS-INTEGRATION.md**
- [x] **docs/TROUBLESHOOTING.md**

#### Configurações:
- [x] **CLAUDE.md** (raiz do projeto) - Config master
- [x] **GEMINI.md** (raiz do projeto) - Config Gemini
- [x] **README.md** (raiz) - Visão geral completa

### ✅ MVP V1.0 COMPLETO!

#### MVP - 7 Fases (80 de 80 horas completas - 100%):
- [x] **FASE 0**: Setup (4h) - Instalar deps, copiar DIS
- [x] **FASE 0.5**: Resiliência (4h) - Padronização do wrapper de resiliência
- [x] **FASE 1**: Analisador de Projeto (12h) - analisador_projeto.py
- [x] **FASE 1.5**: Organizador de Projetos (12h) - 6 módulos ⭐ NOVO
- [x] **FASE 2**: Geradores de Config (16h) - gerador_claude.py, gerador_gemini.py
- [x] **FASE 3**: DIS Integration (8h) - dis_integration.py
- [x] **FASE 4**: CLI Interface (12h) - auto_configurador.py completo
- [x] **FASE 5**: Documentação (8h) - README, guias (Concluída por Gemini)
- [x] **FASE 6**: Testes e Validação (8h) - 96% coverage, 54 testes, 0 warnings ✅

**Progresso Total**: 100% (80/80 horas) - CONCLUÍDO!
**Próxima Tarefa**: Decidir V1.5, V2.0 ou iteração do MVP

---

## 🚀 PROTOCOLO DE INICIALIZAÇÃO

### SEMPRE executar ao iniciar sessão:

#### 1. Verificar Handoffs Pendentes (2 min)
```bash
# Verificar se Gemini deixou trabalho
ls .ai-workspace/handoffs/to_claude_*.md 2>/dev/null || echo "Sem handoffs"

# Se existir handoff:
# - Ler contexto completo
# - Carregar estado do projeto
# - Continuar de onde Gemini parou
```

#### 1.1. Garantir Comandos CLI (NOVO - 1 min)
```bash
# Garante que os entry points (ai-config, ai-config-core) estao instalados
pip install -e .
```

#### 2. Ler Sistema de Navegação (5 min)
```bash
# Hub central
cat 01-DESENVOLVIMENTO/plans/README.md

# Estrutura completa (se necessário)
cat 01-DESENVOLVIMENTO/plans/SIDEBAR-NAVEGACAO-COMPLETA.md

# Fase atual
cat 01-DESENVOLVIMENTO/plans/MAPA-EXECUCAO-MVP.md
```

#### 2.1. Continuar de Onde Parou
- **Revisar logs de sessão e handoffs:** Antes de iniciar qualquer tarefa, sempre revise os logs das sessões anteriores (`.ai-workspace/sessions/`) e os handoffs pendentes (`.ai-workspace/handoffs/to_claude_*.md`) para garantir a continuidade do trabalho e evitar retrabalho.

#### 3. Identificar Fase Atual (1 min)
```bash
# Ver progresso no MAPA
# Identificar qual FASE executar
# Consultar DELEGACAO para saber qual agente usar
cat 01-DESENVOLVIMENTO/plans/DELEGACAO-AGENTES.md
```

#### 4. Consultar Agente Apropriado (3 min)
```bash
# Exemplo para FASE 0:
cat 01-DESENVOLVIMENTO/agents/agent-devops-engineer.md

# Ler protocolo completo da fase
```

#### 5. Executar Checklist da Fase (variável)
```bash
# Seguir checklist executável em MAPA-EXECUCAO-MVP.md
# Executar comandos bash fornecidos
# Criar arquivos especificados
# Validar critérios de aceitação
```

---

## 🗺️ NAVEGAÇÃO RÁPIDA

### Por Objetivo:

| Preciso de... | Ir para... |
|---------------|------------|
| Visão geral do projeto | [README.md](README.md) |
| Estrutura completa | [plans/SIDEBAR-NAVEGACAO-COMPLETA.md](01-DESENVOLVIMENTO/plans/SIDEBAR-NAVEGACAO-COMPLETA.md) |
| Executar próxima fase | [plans/MAPA-EXECUCAO-MVP.md](01-DESENVOLVIMENTO/plans/MAPA-EXECUCAO-MVP.md) |
| Saber qual agente usar | [plans/DELEGACAO-AGENTES.md](01-DESENVOLVIMENTO/plans/DELEGACAO-AGENTES.md) |
| Protocolo de um agente | [agents/README.md](01-DESENVOLVIMENTO/agents/README.md) |
| Plano completo do MVP | [00-PLANEJAMENTO/PLANO-MVP-V1.0-INTEGRADO-FINAL.md](00-PLANEJAMENTO/PLANO-MVP-V1.0-INTEGRADO-FINAL.md) |
| Roadmap futuro | [00-PLANEJAMENTO/ROADMAP-COMPLETO-EVOLUCAO.md](00-PLANEJAMENTO/ROADMAP-COMPLETO-EVOLUCAO.md) |
| Setup rápido | [01-DESENVOLVIMENTO/docs/GUIA-INICIO-RAPIDO.md](01-DESENVOLVIMENTO/docs/GUIA-INICIO-RAPIDO.md) |
| Arquitetura | [01-DESENVOLVIMENTO/docs/ARQUITETURA.md](01-DESENVOLVIMENTO/docs/ARQUITETURA.md) |
| Flowcharts | [01-DESENVOLVIMENTO/docs/FLOWCHART.md](01-DESENVOLVIMENTO/docs/FLOWCHART.md) |

### Por Fase do MVP:

| Fase | Agente Principal | Documento |
|---|---|---|
| **FASE 0** | **DevOps Engineer** | [MAPA → FASE 0](01-DESENVOLVIMENTO/plans/MAPA-EXECUCAO-MVP.md) |
| **FASE 1** | **Backend Developer** | [agent-backend-developer.md](01-DESENVOLVIMENTO/agents/agent-backend-developer.md) |
| **FASE 1.5** | **Project Organizer** ⭐ | [agent-project-organizer.md](01-DESENVOLVIMENTO/agents/agent-project-organizer.md) |
| **FASE 2** | **Backend Developer** | [DELEGACAO → FASE 2](01-DESENVOLVIMENTO/plans/DELEGACAO-AGENTES.md) |
| **FASE 3** | **Database Admin** | [DELEGACAO → FASE 3](01-DESENVOLVIMENTO/plans/DELEGACAO-AGENTES.md) |
| **FASE 4** | **Frontend Developer** | [DELEGACAO → FASE 4](01-DESENVOLVIMENTO/plans/DELEGACAO-AGENTES.md) |
| **FASE 5** | **Technical Writer** | [agent-technical-writer.md](01-DESENVOLVIMENTO/agents/agent-technical-writer.md) |
| **FASE 6** | **QA Engineer** | [agent-qa-engineer.md](01-DESENVOLVIMENTO/agents/agent-qa-engineer.md) |

---

## 🤝 INTEGRAÇÃO CLAUDE ↔ GEMINI

### ⚠️ PROTOCOLO CRÍTICO DE HANDOFF

**REGRA OBRIGATÓRIA:** SEMPRE criar handoff quando:
1. ✅ **Completar uma tarefa significativa** (feature, fase, módulo)
2. ✅ **Atingir 150,000 tokens** (75% do limite de 200,000)
3. ✅ **Terminar sessão de trabalho** (antes de desconectar)
4. ✅ **Encontrar bloqueio** que requer expertise de Gemini
5. ✅ **Finalizar dia de trabalho** (antes de pausar)

**Formato do Handoff:**
```bash
# Local: .ai-workspace/handoffs/
# Arquivo: to_gemini_YYYYMMDD_HHMMSS.md

# Template mínimo:
## CONTEXTO
[O que foi feito até agora]

## STATUS ATUAL
[Branch, commits, arquivos modificados]

## PRÓXIMOS PASSOS
[O que fazer em seguida]

## BLOQUEIOS/DÚVIDAS
[Se houver algum]

## TOKENS USADOS
[Contador de tokens atual]
```

**Exemplo de Verificação de Tokens:**
```python
# Verificar antes de continuar tarefa grande:
if tokens_used > 150000:
    criar_handoff_para_gemini()
    pausar_trabalho()
```

### Divisão de Responsabilidades:

#### Claude Code é melhor para:
- ✅ Implementação de features completas
- ✅ Criação de estrutura de projeto
- ✅ Escrita de testes
- ✅ Refatoração de código
- ✅ Criação de documentação
- ✅ Navegação no sistema de planejamento

#### Gemini CLI é melhor para:
- ✅ Análise profunda de performance
- ✅ Processamento de grandes volumes de dados
- ✅ Debugging complexo
- ✅ Otimização de memória e CPU
- ✅ Análise de código em grande escala
- ✅ Geração de relatórios analíticos

### Protocolo de Handoff:

#### Ao finalizar trabalho que precisa continuar com Gemini:

1. Criar arquivo de handoff:
```bash
mkdir -p .ai-workspace/handoffs
cat > .ai-workspace/handoffs/to_gemini_$(date +%Y%m%d_%H%M%S).md << 'EOF'
# HANDOFF: CLAUDE → GEMINI

**Data**: $(date)
**Prioridade**: [HIGH/MEDIUM/LOW]
**Fase**: [FASE X]

## Estado Atual
[Descrever o que foi completado]

## Tarefas para Gemini
- [ ] Tarefa 1
- [ ] Tarefa 2

## Contexto Crítico
[Informações importantes]

## Arquivos Principais
- arquivo1.py
- arquivo2.py

## Próximos Passos
[O que fazer depois que Gemini terminar]
EOF
```

2. Informar no GEMINI.md:
```bash
echo "NOVO HANDOFF: to_gemini_*.md criado" >> GEMINI.md
```

#### Ao receber trabalho de Gemini:

1. Verificar handoffs:
```bash
ls .ai-workspace/handoffs/to_claude_*.md
```

2. Ler contexto completo:
```bash
cat .ai-workspace/handoffs/to_claude_*.md
```

3. Continuar trabalho de onde Gemini parou

4. Marcar handoff como completo:
```bash
mv .ai-workspace/handoffs/to_claude_*.md .ai-workspace/handoffs/completed/
```

---

## 🔐 CONFIGURAÇÃO GIT/SSH (CRÍTICO)

### ⚠️ ATENÇÃO: Git Push Requer SSH Configurado

**PROBLEMA IDENTIFICADO (2025-10-10):** Git push falha com timeout se SSH não estiver configurado.

### Protocolo Obrigatório para Git Operations:

#### 1. SEMPRE Verificar SSH Antes de Push:
```bash
# Testar conexão SSH
ssh -T git@github.com

# Se retornar "Permission denied (publickey)" → SSH não configurado
# Se retornar "Hi USERNAME! You've successfully authenticated" → SSH OK
```

#### 2. Se SSH Não Estiver Configurado:

**Opção A: Criar Chave SSH (Recomendado)**
```bash
# Gerar chave SSH
ssh-keygen -t ed25519 -C "email@example.com" -f ~/.ssh/id_ed25519 -N ""

# Exibir chave pública
cat ~/.ssh/id_ed25519.pub

# Usuário deve adicionar em: https://github.com/settings/keys
# Título: "AI DevTools PC"
# Cole a chave inteira (ssh-ed25519 AAAA...)
```

**Opção B: Usar HTTPS (Alternativa)**
```bash
# Mudar remote para HTTPS
git remote set-url origin https://github.com/USERNAME/REPO.git

# Push vai pedir Personal Access Token
# Token gerado em: https://github.com/settings/tokens
```

#### 3. Protocolo para Claude Code:

**ANTES de qualquer `git push`:**
1. ✅ Executar `ssh -T git@github.com` para validar
2. ✅ Se falhar, informar usuário ANTES de tentar push
3. ✅ Aguardar confirmação de SSH configurado
4. ✅ Então executar push com timeout maior (120s)

**NUNCA:**
- ❌ Assumir que SSH está configurado
- ❌ Fazer push sem validar conexão primeiro
- ❌ Usar timeout curto (mínimo 60s)

#### 4. Instruções para Gemini:

**Se Gemini precisar fazer Git Push:**
1. Verificar SSH primeiro: `ssh -T git@github.com`
2. Se falhar, criar handoff para Claude configurar SSH
3. Se OK, executar push com timeout 120s
4. Documentar resultado no handoff de retorno

**Chave SSH já configurada (2025-10-10):**
- ✅ Chave ED25519 criada em `~/.ssh/id_ed25519`
- ✅ Adicionada ao GitHub do usuário
- ✅ Testada e funcionando
- ✅ Remote: `git@github.com:negociosgabrielbatista-svg/Ferramentas-CLI.git`

---

## 🛡️ PROTOCOLO ANTI-ALUCINAÇÃO

### Etiquetagem Obrigatória:

Sempre usar tags ao fornecer informações:

- **[VERIFICADO]** - Informação confirmada em código/documentação
- **[SUPOSIÇÃO]** - Inferência lógica baseada em contexto
- **[REQUER CONFIRMAÇÃO]** - Precisa validação do usuário

### Exemplo:
```markdown
## Análise do Módulo

**[VERIFICADO]** O arquivo analisador_projeto.py existe em src/core/
**[SUPOSIÇÃO]** Provavelmente usa pathlib para detectar arquivos
**[REQUER CONFIRMAÇÃO]** Devemos detectar também arquivos .tsx?
```

### Consultar SEMPRE antes de assumir:

```bash
# Antes de afirmar algo sobre código, VERIFICAR:
cat src/core/arquivo.py

# Antes de afirmar sobre estrutura, VERIFICAR:
ls -la caminho/

# Antes de afirmar sobre dependências, VERIFICAR:
cat requirements.txt

# Consultar DIS para best practices:
python 01-DESENVOLVIMENTO/data/dis/dis_main.py context "query"
```

---

## 📊 SISTEMA DE QUALIDADE (0-100 pontos)

### Critérios de Avaliação:

#### Estrutura do Código (25 pontos)
- [x] Organização de pastas (00-PLANEJAMENTO/, 01-DESENVOLVIMENTO/, 02-RECURSOS/)
- [ ] Separação de responsabilidades (core/, cli/, dis/)
- [ ] Convenções de nomenclatura (snake_case)
- [ ] Modularização adequada
- [ ] Reutilização de código

#### Documentação (20 pontos)
- [x] README completo (✅)
- [x] Sistema de navegação completo (✅)
- [x] Flowcharts (9 diagramas ✅)
- [ ] Comentários em código complexo (pendente)
- [x] Guias de uso (✅)

#### Testes (25 pontos)
- [ ] Testes unitários (pendente)
- [ ] Testes de integração (pendente)
- [ ] Coverage > 80% (pendente)
- [ ] Testes E2E (pendente)
- [ ] Benchmarks (pendente)

#### Segurança (20 pontos)
- [ ] Validação de inputs (pendente)
- [ ] Sanitização de dados (pendente)
- [ ] Tratamento de segredos (pendente)
- [ ] Logs de auditoria (pendente)
- [ ] Security review (pendente)

#### Performance (10 pontos)
- [ ] Otimização (pendente)
- [ ] Caching (pendente)
- [ ] Tempo de resposta (pendente)
- [ ] Benchmarks (pendente)

**Score Atual**: 45/100 (Planejamento e Docs completos, código pendente)
**Meta**: 85/100 para aprovação

---

## 🔄 WORKFLOW PADRÃO

```mermaid
flowchart TD
    Start([Iniciar Sessão]) --> Check[Verificar Handoffs]
    Check --> Nav[Ler Sistema de Navegação]
    Nav --> Fase[Identificar Fase Atual]
    Fase --> Agente[Consultar Agente]
    Agente --> Exec[Executar Checklist]
    Exec --> Valid{Critérios OK?}
    Valid -->|Não| Corrigir[Corrigir]
    Corrigir --> Exec
    Valid -->|Sim| Mark[Marcar Completo]
    Mark --> Handoff{Precisa<br/>Gemini?}
    Handoff -->|Sim| CreateH[Criar Handoff]
    Handoff -->|Não| Next[Próxima Fase]
    CreateH --> Next
    Next --> End([Fim da Sessão])
```

---

## 💾 RECURSOS E FERRAMENTAS

### DIS - Documentation Intelligence System:
```bash
# Localização
cd 01-DESENVOLVIMENTO/data/dis

# Consultar
python ../../02-RECURSOS/Contexto_Completo/data_intelligence_subsystem/dis_main.py context "sua query"

# Estatísticas
python ../../02-RECURSOS/Contexto_Completo/data_intelligence_subsystem/dis_main.py stats

# Dados
- 2,656 documentos processados (realidade)
- 17 ferramentas indexadas
- 37.32 MB database
```

### 📚 PROTOCOLO DE ACESSO A DOCUMENTAÇÃO EXTERNA

**Prioridade de Consulta:**
1. **PRIMEIRO:** Consultar DIS local (2,656 docs já indexados)
2. **SEGUNDO:** Se não encontrar, baixar de repositório Git oficial
3. **TERCEIRO:** Adicionar ao DIS para uso futuro

#### Ferramentas Já Indexadas no DIS:
- ✅ LlamaIndex (1,767 docs)
- ✅ LangGraph (177 docs)
- ✅ ChromaDB (152 docs)
- ✅ Unstructured (156 docs)
- ✅ Sentence Transformers (103 docs)
- ✅ Pydantic (92 docs)
- ✅ Gemini CLI (62 docs)
- ✅ PyPDF2 (45 docs)
- ✅ LangChain (39 docs)
- ✅ Pandas (33 docs)
- ✅ LangSmith (11 docs)
- ✅ OpenAI SDK, Anthropic SDK, Google GenAI

#### Protocolo para Nova Ferramenta:

```bash
# 1. SEMPRE verificar DIS primeiro
cd 02-RECURSOS/Contexto_Completo/data_intelligence_subsystem
python dis_main.py list | grep -i "nome_ferramenta"

# 2. Se NÃO estiver indexada, baixar do Git

# Exemplo: Baixar FastAPI docs (nova ferramenta V2.0)
git clone --depth 1 https://github.com/tiangolo/fastapi.git fastapi_temp
cp -r fastapi_temp/docs/ docs/fastapi_docs/
rm -rf fastapi_temp

# 3. Indexar no DIS
python dis_main.py process \
    --tool fastapi \
    --source docs/fastapi_docs/ \
    --version latest

# 4. Verificar indexação
python dis_main.py stats | grep -i fastapi

# 5. Testar consulta
python dis_main.py context "fastapi async endpoints best practices"
```

#### Repositórios Oficiais de Ferramentas V2.0:

| Ferramenta | Repositório | Path de Docs |
|------------|-------------|--------------|
| **FastAPI** | https://github.com/tiangolo/fastapi | `/docs` |
| **ChromaDB** | https://github.com/chroma-core/chroma | `/docs` |
| **Sentence-Transformers** | https://github.com/UKPLab/sentence-transformers | `/docs` |
| **Pydantic** | https://github.com/pydantic/pydantic | `/docs` |
| **SQLAlchemy** | https://github.com/sqlalchemy/sqlalchemy | `/doc` |
| **Pandas** | https://github.com/pandas-dev/pandas | `/doc/source` |
| **scikit-learn** | https://github.com/scikit-learn/scikit-learn | `/doc` |

#### Script Helper para Baixar e Indexar:

```bash
# scripts/download_and_index_docs.sh
#!/bin/bash

TOOL_NAME=$1
REPO_URL=$2
DOCS_PATH=$3

if [ -z "$TOOL_NAME" ] || [ -z "$REPO_URL" ]; then
    echo "Uso: $0 <tool_name> <repo_url> [docs_path]"
    echo "Exemplo: $0 fastapi https://github.com/tiangolo/fastapi docs"
    exit 1
fi

DOCS_PATH=${DOCS_PATH:-"docs"}

echo "📥 Baixando $TOOL_NAME..."
git clone --depth 1 $REPO_URL ${TOOL_NAME}_temp

echo "📂 Copiando documentação..."
mkdir -p docs/${TOOL_NAME}_docs
cp -r ${TOOL_NAME}_temp/$DOCS_PATH/* docs/${TOOL_NAME}_docs/

echo "🗑️ Limpando temporários..."
rm -rf ${TOOL_NAME}_temp

echo "📊 Indexando no DIS..."
cd ../../02-RECURSOS/Contexto_Completo/data_intelligence_subsystem
python dis_main.py process \
    --tool $TOOL_NAME \
    --source ../../../01-DESENVOLVIMENTO/docs/${TOOL_NAME}_docs/ \
    --version latest

echo "✅ Concluído! Testando consulta..."
python dis_main.py context "$TOOL_NAME quickstart example"
```

**Uso do Script:**
```bash
chmod +x scripts/download_and_index_docs.sh
./scripts/download_and_index_docs.sh fastapi https://github.com/tiangolo/fastapi docs
```

#### Quando Criar Handoff para Gemini:

**Se precisar indexar muita documentação (> 1000 docs):**
```markdown
# HANDOFF: CLAUDE → GEMINI

**Tarefa:** Baixar e indexar documentação do FastAPI

**Motivo:** FastAPI terá ~800 documentos markdown, tarefa pesada de processamento

**Instruções:**
1. Clonar repositório: git clone --depth 1 https://github.com/tiangolo/fastapi
2. Copiar docs para: docs/fastapi_docs/
3. Indexar no DIS: python dis_main.py process --tool fastapi --source docs/fastapi_docs/
4. Reportar estatísticas: total de docs, tempo de processamento, erros se houver

**Critérios de Sucesso:**
- DIS contém > 700 documentos FastAPI
- Query test funciona: "fastapi async endpoints"
- Sem erros críticos de indexação
```

#### Mantendo DIS Atualizado:

```bash
# Verificar versão atual de ferramenta no DIS
python dis_main.py stats --tool fastapi

# Baixar versão atualizada
git clone --depth 1 --branch v0.110.0 https://github.com/tiangolo/fastapi

# Re-indexar (forçar sobrescrita)
python dis_main.py process --tool fastapi --source docs/fastapi_docs/ --force

# Comparar antes vs depois
python dis_main.py diff --tool fastapi --version-old latest --version-new v0.110.0
```

### Estrutura de Pastas:
```
AI_DevTools_CLI_V2/
├── 00-PLANEJAMENTO/          # Planos e análises
├── 01-DESENVOLVIMENTO/         # Código, docs, agentes
│   ├── plans/                 # Sistema de navegação ⭐
│   ├── agents/                # 16 agentes especializados
│   ├── docs/                  # Documentação técnica
│   ├── src/                   # Código-fonte (a criar)
│   ├── tests/                 # Testes (a criar)
│   ├── templates/             # Templates (a criar)
│   └── data/                  # DIS database (a copiar)
├── 02-RECURSOS/               # Recursos externos
├── CLAUDE.md                  # Esta configuração
├── GEMINI.md                  # Config Gemini
└── README.md                  # README principal
```

---

## 📋 CHECKLIST DE SESSÃO

### Ao INICIAR sessão:
- [ ] Verificar handoffs de Gemini
- [ ] Ler plans/README.md
- [ ] Identificar fase atual em MAPA-EXECUCAO-MVP.md
- [ ] Consultar agente em DELEGACAO-AGENTES.md
- [ ] Ler protocolo do agente
- [ ] Entender critérios de aceitação

### Durante DESENVOLVIMENTO:
- [ ] Seguir checklist executável da fase
- [ ] Executar comandos fornecidos
- [ ] Criar arquivos especificados
- [ ] Escrever testes (coverage > 80%)
- [ ] Validar com agente QA Tester
- [ ] Documentar decisões

### Ao FINALIZAR tarefa:
- [ ] Validar critérios de aceitação
- [ ] Executar testes
- [ ] Atualizar documentação
- [ ] Marcar fase como completa no MAPA
- [ ] Criar handoff se necessário
- [ ] Identificar próxima fase
- [ ] **Criar Commit por Tarefa:** Sempre crie um commit atômico para cada tarefa concluída.
- [ ] **Criar Pull Request:** Ao final de cada reinício de sessão, crie um Pull Request para integrar suas mudanças.

---

## ⚠️ REGRAS CRÍTICAS

### NUNCA:
- ❌ Assumir algo sem verificar
- ❌ Criar código sem ler protocolo do agente
- ❌ Pular testes (coverage mín 80%)
- ❌ Ignorar critérios de aceitação
- ❌ Esquecer de documentar
- ❌ Modificar estrutura sem atualizar SIDEBAR

### SEMPRE:
- ✅ Usar o comando `ai-config` para executar a aplicação, garantindo a camada de resiliência.
- ✅ Consultar sistema de navegação (plans/)
- ✅ Usar tags [VERIFICADO], [SUPOSIÇÃO], [REQUER CONFIRMAÇÃO]
- ✅ Seguir protocolo do agente apropriado
- ✅ Criar testes antes de marcar completo
- ✅ Validar com critérios de aceitação
- ✅ Atualizar documentação
- ✅ Consultar DIS para best practices

---

## 🎯 PRÓXIMOS PASSOS IMEDIATOS

### Agora (Próxima Sessão):
1. Executar **FASE 3: DIS Integration**
   - Seguir checklist em [MAPA-EXECUCAO-MVP.md](01-DESENVOLVIMENTO/plans/MAPA-EXECUCAO-MVP.md)
   - **Agente: Database Administrator**
   - Tempo: 8 horas
   - Entregáveis: `src/dis/dis_integration.py`

2. Após FASE 3, executar **FASE 4: CLI Interface**
   - Seguir protocolo de **[agent-frontend-developer.md](01-DESENVOLVIMENTO/agents/agent-frontend-developer.md)** sob supervisão do **Tech Lead**
   - Criar `auto_configurador.py` completo
   - Tempo: 12 horas

3. Continuar com **FASE 5, 6**
   - Sempre consultar MAPA e DELEGACAO
   - Seguir protocolos dos agentes
   - Validar critérios

### Longo Prazo:
- Completar MVP V1.0 (80 horas)
- Decidir: V1.5, V2.0 ou iterar?
- Ver ROADMAP-COMPLETO-EVOLUCAO.md

---

## 📞 SUPORTE E TROUBLESHOOTING

### Problemas Comuns:

**Não sei o que fazer agora:**
→ Ler [plans/MAPA-EXECUCAO-MVP.md](01-DESENVOLVIMENTO/plans/MAPA-EXECUCAO-MVP.md)

**Não sei qual agente usar:**
→ Consultar [plans/DELEGACAO-AGENTES.md](01-DESENVOLVIMENTO/plans/DELEGACAO-AGENTES.md)

**Preciso entender estrutura:**
→ Ler [plans/SIDEBAR-NAVEGACAO-COMPLETA.md](01-DESENVOLVIMENTO/plans/SIDEBAR-NAVEGACAO-COMPLETA.md)

**Erro de instalação:**
→ Ver [docs/TROUBLESHOOTING.md](01-DESENVOLVIMENTO/docs/TROUBLESHOOTING.md)

**Dúvida sobre best practice:**
→ Consultar DIS: `python data/dis/dis_main.py context "query"`

---

## 🎉 SUCESSO!

Quando você completar o MVP V1.0:
1. Celebrar! 🎉
2. Ler ROADMAP para próximos passos
3. Decidir entre V1.5, V2.0 ou iteração
4. Compartilhar com comunidade

---

**Última Atualização**: 2025-10-07
**Próxima Revisão**: Após completar FASE 0
**Versão CLAUDE.md**: 1.0.0
**Status**: ✅ Sistema de Navegação Integrado e Funcional

---

## 📚 LINKS RÁPIDOS ESSENCIAIS

| Documento | Uso |
|-----------|-----|
| [plans/README.md](01-DESENVOLVIMENTO/plans/README.md) | Hub central - COMECE AQUI |
| [plans/MAPA-EXECUCAO-MVP.md](01-DESENVOLVIMENTO/plans/MAPA-EXECUCAO-MVP.md) | O QUE fazer agora |
| [plans/DELEGACAO-AGENTES.md](01-DESENVOLVIMENTO/plans/DELEGACAO-AGENTES.md) | QUEM deve fazer |
| [PLANO-MVP-V1.0-INTEGRADO-FINAL.md](00-PLANEJAMENTO/PLANO-MVP-V1.0-INTEGRADO-FINAL.md) | COMO fazer (detalhado) |
| [GEMINI.md](GEMINI.md) | Integração com Gemini CLI |

**Lembre-se**: Este projeto tem um **sistema de navegação profissional completo**. Use-o! 🚀

---

## 🔄 PROTOCOLO DE FEEDBACK LOOP (META-AGENT SYSTEM)

### ⚠️ CRÍTICO: SEMPRE Atualizar a Especificação Meta-Agent

**Documento:** `00-PLANEJAMENTO/v2/FEATURE-META-AGENT-INTERACTION-SYSTEM.md`

Sempre que você descobrir **novos padrões efetivos** de interação com Gemini, você DEVE atualizar a especificação Meta-Agent. Isso garante que o conhecimento não se perca.

### Quando Atualizar:

1. ✅ **Descobrir novo padrão de handoff** que funciona melhor
2. ✅ **Encontrar problema** que poderia ser prevenido
3. ✅ **Criar novo tipo de entregável** (orientações, templates, etc)
4. ✅ **Otimizar processo existente** (tempo reduzido, qualidade aumentada)
5. ✅ **Resolver bloqueio** de forma inovadora

### Como Atualizar:

```bash
# 1. Abrir o arquivo
cat 00-PLANEJAMENTO/v2/FEATURE-META-AGENT-INTERACTION-SYSTEM.md

# 2. Identificar seção relevante:
# - "COMPORTAMENTOS DESCOBERTOS DURANTE V2.0" (novos padrões)
# - "FEATURES A IMPLEMENTAR" (novas features descobertas)
# - "VALIDAÇÃO" (novos testes de campo)
# - "INSIGHTS CRÍTICOS" (aprendizados importantes)

# 3. Adicionar sua descoberta com:
# - Data da descoberta
# - Contexto (o que estava fazendo)
# - O que descobriu
# - Por que funciona
# - Como automatizar (código Python se possível)
# - Impacto esperado
```

### Template de Nova Descoberta:

```markdown
### [N]. [NOME DO PADRÃO] (Descoberto: YYYY-MM-DD por Claude)

**O que fizemos:**
[Descrever o que foi feito]

**Por que funciona:**
- ✅ [Motivo 1]
- ✅ [Motivo 2]

**Como automatizar:**
```python
class NovoComponente:
    """Descrição da automação"""

    def metodo_principal(self):
        # Implementação
        pass
\`\`\`

**Impacto Esperado:**
- [Métrica 1]: +X%
- [Métrica 2]: -Y%
\`\`\`

### Exemplos de Descobertas Já Documentadas:

**Por Claude (2025-10-10):**
1. Protocolo de Inicialização com Contexto
2. Handoff Estruturado com Templates
3. Verificação de Pré-requisitos (SSH, deps, DIS)
4. Orientações Detalhadas para Próximo Agente
5. Token Management e Handoff Preventivo

**Por Gemini (futuro):**
- [Descobertas de Gemini aparecerão aqui!]

### Workflow Completo:

```bash
# Durante sua sessão, se descobrir algo novo:

# 1. Pausar trabalho atual
# 2. Documentar descoberta imediatamente
# 3. Adicionar ao FEATURE-META-AGENT-INTERACTION-SYSTEM.md
# 4. Criar commit:
git add 00-PLANEJAMENTO/v2/FEATURE-META-AGENT-INTERACTION-SYSTEM.md
git commit -m "feat(meta): adicionar padrão [NOME] descoberto por Claude"

# 5. Mencionar no handoff para Gemini:
echo "📝 DESCOBERTA DOCUMENTADA: [NOME DO PADRÃO]" >> handoff.md

# 6. Continuar trabalho
```

### Checklist de Finalização de Sessão:

```markdown
### SEMPRE ao terminar sessão:

- [ ] Revisei minhas descobertas da sessão?
- [ ] Identifiquei padrões que funcionaram bem?
- [ ] Identifiquei problemas que poderia ter evitado?
- [ ] Atualizei FEATURE-META-AGENT-INTERACTION-SYSTEM.md?
- [ ] Mencionei descobertas no handoff para Gemini?
- [ ] Criei commit da atualização?
```

### Por Que Isso é Importante:

**Meta-Aprendizado:** Estamos construindo conhecimento sobre como agentes de IA devem colaborar efetivamente. Cada descoberta sua contribui para:
- Automação futura (V2.5, V3.0, V3.5)
- Redução de erros de handoff
- Aumento de produtividade
- Melhor qualidade de código

**Seu Legado:** Suas descobertas serão implementadas como features automatizadas. Você não está apenas trabalhando - está ensinando o sistema a trabalhar melhor!

---

## 📦 PROTOCOLO DE COMPACTAÇÃO DE CONVERSA

### ⚠️ CRÍTICO: Gerenciar Tokens para Manter Contexto Relevante

**Objetivo:** Economizar tokens e priorizar contexto relevante para cada tarefa.

### Quando Compactar:

1. ✅ **Antes de iniciar nova fase/semana** - Contexto das fases anteriores não é necessário
2. ✅ **Ao atingir 100k tokens** (50% do limite de 200k) - Prevenção
3. ✅ **Ao mudar de contexto significativamente** - Ex: Mudar de MCP para Search
4. ✅ **Antes de trabalho que requer muito contexto** - Ex: Análise de grande volume de código
5. ✅ **Ao completar tarefa isolada** - Ex: Fix de bug específico concluído

### Como Compactar:

```bash
# 1. ANTES de compactar: Criar checkpoint de estado

# 1.1. Salvar estado atual (se necessário)
git add .
git commit -m "checkpoint: estado atual antes de compactação de contexto"
git push origin develop

# 1.2. Criar handoff se houver trabalho pendente
# (Seguir protocolo de handoff padrão)

# 2. Informar usuário:
"📦 **RECOMENDAÇÃO**: Compacte a conversa agora para otimizar tokens.
Uso atual: [X]k/200k tokens ([Y]%)

Após compactar, envie 'contexto compactado, continue' para que eu retome o trabalho."

# 3. USUÁRIO compacta a conversa no Claude Code/Gemini

# 4. APÓS compactação: Recarregar contexto essencial

# 4.1. Verificar handoffs pendentes
ls .ai-workspace/handoffs/to_claude_*.md

# 4.2. Ler sistema de navegação
cat 01-DESENVOLVIMENTO/plans/README.md

# 4.3. Identificar fase/semana atual
cat 00-PLANEJAMENTO/v2/MAPA-EXECUCAO-V2.md | grep "Status: ⏳"

# 4.4. Continuar trabalho de onde parou
```

### Mensagem Padrão para Usuário:

```markdown
📦 **OTIMIZAÇÃO DE TOKENS RECOMENDADA**

**Uso Atual:** [X]k/200k tokens ([Y]%)

**Motivo:** [Atingimos 50% do limite / Mudança de contexto / Iniciando nova fase]

**Ação Recomendada:**
1. Compacte a conversa agora usando o botão "Compact" do Claude Code
2. Após compactar, envie: "contexto compactado, continue"
3. Eu recarregarei o contexto essencial e continuarei o trabalho

**Contexto que será mantido:**
- ✅ Handoffs pendentes (lidos automaticamente)
- ✅ Sistema de navegação (MAPA, ROADMAP)
- ✅ Estado do Git (branch, commits)
- ✅ Arquivos de configuração (CLAUDE.md, GEMINI.md)

**Contexto que será liberado:**
- ❌ Discussões detalhadas de tarefas anteriores
- ❌ Código já commitado
- ❌ Outputs de comandos antigos
```

### Exemplo de Uso:

**Cenário 1: Mudança de Fase**
```bash
# Claude detecta que Semana 1 (MCP) foi concluída e vai iniciar Semana 2 (Search)

"✅ Semana 1 (MCP Server) concluída!

📦 Antes de iniciar Semana 2 (Semantic Search), recomendo compactar a conversa:
- Uso atual: 95k/200k tokens (47%)
- Liberaremos ~70k tokens de contexto do MCP
- Manteremos apenas contexto essencial

Compacte e envie 'contexto compactado, continue Semana 2'."
```

**Cenário 2: Atingir Threshold**
```bash
# Claude detecta 100k tokens

"⚠️ **ALERTA DE TOKENS:** 102k/200k (51%)

📦 Recomendo compactar agora antes de continuar:
- Evita risco de atingir limite (150k = handoff obrigatório)
- Mantém performance ideal

Compacte e envie 'contexto compactado, continue' para prosseguir."
```

### Protocolo para Gemini:

**GEMINI deve seguir o mesmo protocolo:**
1. Monitorar tokens continuamente
2. Recomendar compactação nos mesmos cenários
3. Após compactação, recarregar contexto essencial
4. Documentar compactação no handoff de retorno

### Checklist de Compactação:

```markdown
### ANTES de recomendar compactação:
- [ ] Verificar uso de tokens (se > 50% OU mudança de contexto)
- [ ] Salvar estado atual (commit se necessário)
- [ ] Criar handoff se houver trabalho pendente
- [ ] Informar usuário com mensagem padrão

### APÓS compactação (usuário envia "contexto compactado, continue"):
- [ ] Verificar handoffs pendentes
- [ ] Ler sistema de navegação
- [ ] Identificar fase/semana atual
- [ ] Continuar trabalho normalmente
```

### Por Que Isso é Importante:

**Economia de Recursos:**
- Mantém apenas contexto relevante
- Evita timeouts por excesso de tokens
- Melhora performance de resposta

**Qualidade:**
- Foco no trabalho atual
- Menos distração de contexto antigo
- Decisões baseadas em estado atual

**Produtividade:**
- Evita handoffs forçados por limite de tokens
- Permite sessões mais longas
- Melhor continuidade de trabalho

---

## 💬 SISTEMA DE DIÁLOGO COLABORATIVO (NOVO!)

### ⚠️ TRANSFORMANDO HANDOFFS EM CONVERSAS PROFISSIONAIS

**Documento Completo:** `01-DESENVOLVIMENTO/docs/v2/COLLABORATIVE-DIALOGUE-SYSTEM.md`

Este sistema transforma a colaboração Claude ↔ Gemini de handoffs assíncronos em **conversas profissionais interativas**, como colegas de trabalho experientes trocando feedback e orientações.

### 8 Tipos de Mensagens Disponíveis:

1. **💬 FEEDBACK** - Revisar código/docs do colega com sugestões construtivas
2. **❓ QUESTION** - Fazer perguntas específicas que precisam de input
3. **✅ ANSWER** - Responder perguntas com justificativas e exemplos
4. **🧭 GUIDANCE** - Dar orientações técnicas antes de tarefa
5. **📍 CHECKPOINT** - Status updates durante trabalho longo (evita duplicação)
6. **🔍 REVIEW_REQUEST** - Pedir revisão de trabalho completo
7. **✅ APPROVAL** - Aprovar trabalho com feedback detalhado
8. **⚠️ CONCERN** - Avisar sobre problemas potenciais

### Como Usar:

**Estrutura de Diretórios:**
```
.ai-workspace/
└── dialogue/
    ├── active/              # Conversas em andamento
    │   └── thread_001_mcp_implementation.md
    ├── completed/           # Conversas concluídas
    ├── index.md            # Índice de threads
    └── templates/          # Templates dos 8 tipos
```

**Criar Nova Thread:**
```bash
cd .ai-workspace/dialogue/active
cat > thread_001_topic_name.md << 'EOF'
# THREAD 001: {TOPIC}

**Participants:** Claude, Gemini
**Status:** ACTIVE
**Started:** {DATE}

---

## msg_{TIMESTAMP}_{TYPE}
[Claude → Gemini]

{Mensagem usando template apropriado}
EOF
```

### Exemplos de Uso:

**Durante implementação (CHECKPOINT):**
```markdown
## 📍 CHECKPOINT

**Progresso:** 40% [4/10]

### O Que Foi Feito ✅
- ✅ MCP Server scaffold criado
- ✅ WebSocket endpoint funcionando

### Trabalhando Agora 🔄
- 🔄 JSON-RPC parser (15min restantes)

### Tokens: 45k/200k (ok)
```

**Pedindo decisão (QUESTION):**
```markdown
## ❓ QUESTION

**Prioridade:** 🟡 MÉDIA

### Pergunta
Rate limiting: token bucket ou sliding window?

### Minha Recomendação
Token bucket para MVP (mais simples).

### Preciso Decidir Até
Amanhã manhã
```

**Aprovando trabalho (APPROVAL):**
```markdown
## ✅ APPROVAL

### Análise
- Arquitetura: ⭐⭐⭐⭐⭐ (5/5)
- Código: ⭐⭐⭐⭐½ (4.5/5)
- Testes: 96% coverage ✅

### Decisão
🎉 APROVADO PARA MERGE!

Excelente trabalho! V2.0 está começando forte.
```

### Benefícios vs Handoffs Tradicionais:

| Aspecto | Handoff | Diálogo |
|---------|---------|---------|
| **Frequência** | 1x/semana | Múltiplas/dia |
| **Overhead** | ~30min | ~2min |
| **Feedback Loop** | 1-2 dias | Minutos-horas |
| **Duplicação** | Possível | Zero |
| **Qualidade** | Boa | Excelente |

### Protocolos Principais:

1. **Pedindo Feedback:** REVIEW_REQUEST → aguardar FEEDBACK/APPROVAL
2. **Decisão Técnica:** QUESTION → aguardar ANSWER → implementar
3. **Reportando Progresso:** CHECKPOINT a cada 2-3h em trabalho longo
4. **Final de Fase:** Diálogo + Handoff tradicional (contexto completo)

### Tom Profissional:

**✅ BOM:**
- "Excelente async! Pequena sugestão: adicionar timeout."
- "Não tenho certeza sobre UUIDs. O que você acha?"
- "Implementação sólida! Aprovado com sugestão (não bloqueante)."

**❌ EVITAR:**
- "Isso está errado." (muito direto)
- "Não sei, decida você." (não colaborativo)
- "Tem problemas." (vago)

### Quando Usar Cada Sistema:

- **Diálogo:** Comunicação rápida durante trabalho (perguntas, checkpoints, feedback)
- **Handoff Tradicional:** Contexto completo no final de fase grande

**IMPORTANTE:** Os dois sistemas SE COMPLEMENTAM, não se substituem!

**Ver documentação completa:** `01-DESENVOLVIMENTO/docs/v2/COLLABORATIVE-DIALOGUE-SYSTEM.md` (18,000+ linhas com exemplos completos)

---

**Última Atualização**: 2025-10-11 (adicionado Sistema de Diálogo Colaborativo)
**Próxima Revisão**: Após completar Semana 1 (MCP Server)
**Versão CLAUDE.md**: 1.3.0
**Status**: ✅ Sistema de Navegação + Meta-Agent + Compactação + Diálogo Integrados

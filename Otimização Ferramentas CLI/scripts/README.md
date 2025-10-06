# 🐍 Scripts Python - Sistema de Integração

Ferramentas Python para automação e interação com o sistema Claude↔Gemini.

---

## 📦 Instalação

### 1. Instalar Dependências

```bash
# Navegue até a pasta scripts
cd scripts/

# Instale as dependências
pip install -r requirements.txt

# Ou com ambiente virtual (recomendado)
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
pip install -r requirements.txt
```

---

## 🚀 Scripts Disponíveis

### 1️⃣ `ai-bootstrap.py` - Bootstrap Inteligente

**Propósito:** Detecta intenção em linguagem natural e executa workflows automaticamente.

**Uso:**

```bash
# Modo interativo
python ai-bootstrap.py

# Comando único
python ai-bootstrap.py "quero criar um sistema RAG"
python ai-bootstrap.py "preciso otimizar meu código"
python ai-bootstrap.py "tem um erro aqui"
python ai-bootstrap.py "help"
```

**Exemplos:**

```bash
# Criar sistema RAG
python ai-bootstrap.py "criar sistema rag"

# Otimizar performance
python ai-bootstrap.py "código está lento"

# Analisar projeto
python ai-bootstrap.py "analisar este projeto"

# Processar dados
python ai-bootstrap.py "processar planilha excel"
```

**Features:**
- ✅ Detecção de intenção via regex pattern matching
- ✅ 15+ workflows mapeados
- ✅ Gera prompts prontos para Claude Code
- ✅ Modo interativo com loop
- ✅ Salva prompts em `.ai-bootstrap-prompt.txt`

---

### 2️⃣ `ai-wizard.py` - Wizard Guiado

**Propósito:** Modo guiado passo-a-passo para iniciantes, com explicações em camadas.

**Uso:**

```bash
# Sempre modo interativo
python ai-wizard.py
```

**Features:**
- ✅ Interface de menu guiado
- ✅ Explicações em 3 níveis (ELI5, Intermediário, Técnico)
- ✅ Checkpoints de confiança ("você entendeu?")
- ✅ Sugestões contextuais
- ✅ Ideal para iniciantes e pessoas com TDAH

**Fluxo:**
1. Menu principal: Criar, Melhorar, Corrigir, Aprender
2. Submenu específico (ex: RAG, Dashboard, Pipeline)
3. Explicação do conceito em camadas
4. Checkpoint de confiança
5. Comando para executar

---

### 3️⃣ `ai-daemon.py` - Daemon Background

**Propósito:** Agente inteligente que roda em background e monitora atividade do projeto.

**Uso:**

```bash
# Iniciar daemon
python ai-daemon.py start

# Ver status
python ai-daemon.py status

# Ver logs (últimas 20 linhas)
python ai-daemon.py logs

# Ver logs (últimas 50 linhas)
python ai-daemon.py logs 50

# Parar daemon
python ai-daemon.py stop
```

**Features:**
- ✅ Monitora arquivos modificados (watchdog)
- ✅ Detecta padrões de atividade
- ✅ Sugere `/start-session` automaticamente
- ✅ Sugere `/end-session` após inatividade
- ✅ Detecta quando handoff para Gemini seria útil
- ✅ Cria evolution suggestions automaticamente
- ✅ Roda em background sem interferir no trabalho
- ✅ Logs detalhados em `.ai-daemon.log`

**Como Funciona:**

```
┌─────────────────────────────────────────────────────┐
│ 1. Daemon monitora pasta do projeto (watchdog)      │
│ 2. Detecta quando você modifica arquivos            │
│ 3. Após 3+ arquivos modificados → sugere sessão     │
│ 4. Após 5 min inativo → sugere finalizar sessão     │
│ 5. Detecta padrões (otimização) → sugere handoff    │
│ 6. Cria evolution suggestions automaticamente       │
└─────────────────────────────────────────────────────┘
```

**Sugestões salvas em:** `.ai-suggestions.txt`

---

## 📋 Comparação de Scripts

| Feature | ai-bootstrap | ai-wizard | ai-daemon |
|---------|--------------|-----------|-----------|
| **Modo** | CLI one-shot/interativo | Wizard guiado | Background daemon |
| **Público** | Pragmáticos | Iniciantes | Todos |
| **Intenção** | Linguagem natural | Menu guiado | Automático |
| **Explicações** | Não | Sim (3 níveis) | Não |
| **Monitoramento** | Não | Não | Sim |
| **Interrupção** | Sim | Sim | Não (background) |
| **Ideal para** | Rápido e eficiente | Aprendizado | Produtividade |

---

## 🎯 Workflows Recomendados

### Para Iniciantes:

```bash
# 1. Usar wizard para aprender
python ai-wizard.py

# 2. Quando confortável, usar bootstrap
python ai-bootstrap.py

# 3. Iniciar daemon para automação
python ai-daemon.py start
```

### Para Pragmáticos:

```bash
# 1. Iniciar daemon (uma vez)
python ai-daemon.py start

# 2. Usar bootstrap sempre que precisar
python ai-bootstrap.py "criar rag"
python ai-bootstrap.py "otimizar"
```

### Para Especialistas:

```bash
# 1. Daemon sempre rodando
python ai-daemon.py start

# 2. Bootstrap + Comandos diretos no Claude
python ai-bootstrap.py "..."  # Quando conveniente
/start-session                # Diretamente no Claude
```

---

## 🛠️ Troubleshooting

### Erro: "ModuleNotFoundError: No module named 'psutil'"

```bash
pip install -r requirements.txt
```

### Erro: "Permission denied" ao iniciar daemon

```bash
# Linux/Mac: Adicionar permissão de execução
chmod +x ai-daemon.py

# Windows: Executar como administrador
# Ou usar: python ai-daemon.py start
```

### Daemon não inicia (Windows)

O `os.fork()` não funciona no Windows. Soluções:

1. **Usar WSL** (Windows Subsystem for Linux)
2. **Modificar daemon** para usar multiprocessing
3. **Executar manualmente** em terminal separado

```bash
# Executar em terminal separado (Windows workaround)
python ai-daemon.py start --no-fork  # (feature futura)
```

### Daemon não detecta arquivos

Verifique se watchdog está instalado:
```bash
pip install watchdog>=3.0.0
```

---

## 🔧 Customização

### Modificar Padrões de Detecção (ai-bootstrap)

Edite `INTENT_MAPPING` em `ai-bootstrap.py`:

```python
INTENT_MAPPING = {
    "seu padrão|keywords": {
        "command": "/seu-comando",
        "description": "Sua descrição",
        "workflow": "seu_workflow",
        "tool": "claude",  # ou "gemini"
        "auto_session": True
    }
}
```

### Modificar Intervalo do Daemon

Edite constantes em `ai-daemon.py`:

```python
CHECK_INTERVAL = 60  # Verifica a cada 60s (padrão)
INACTIVITY_THRESHOLD = 300  # 5 min (padrão)
AUTO_SESSION_THRESHOLD = 600  # 10 min (padrão)
```

### Adicionar Explicações (ai-wizard)

Edite `explanations` dict em função `explain_concept()`:

```python
explanations = {
    "seu_conceito": {
        1: "Explicação ELI5",
        2: "Explicação intermediária",
        3: "Explicação técnica"
    }
}
```

---

## 📊 Monitoramento

### Verificar Atividade do Daemon

```bash
# Status geral
python ai-daemon.py status

# Logs detalhados
python ai-daemon.py logs 50

# Ver arquivo de log completo
cat ../.ai-daemon.log  # Linux/Mac
type ..\.ai-daemon.log  # Windows

# Ver sugestões geradas
cat ../.ai-suggestions.txt
```

---

## 🔄 Workflow Completo Exemplo

```bash
# 1. Setup inicial (uma vez)
pip install -r requirements.txt

# 2. Iniciar daemon (deixar rodando)
python ai-daemon.py start

# 3. Trabalhar normalmente no projeto
# Daemon detecta atividade e sugere /start-session

# 4. Quando precisar de algo específico
python ai-bootstrap.py "criar dashboard"

# 5. Daemon detecta inatividade e sugere /end-session

# 6. Ver atividade
python ai-daemon.py status
python ai-daemon.py logs

# 7. Parar daemon (ao fim do dia)
python ai-daemon.py stop
```

---

## 📚 Documentação Adicional

- **Conceitos:** `../docs/META-CONFIG-COMPLETO-CONTEXTO-TOTAL.md`
- **Templates:** `../docs/TEMPLATES-ENTERPRISE-CASOS-USO.md`
- **Comandos:** `../.claude/commands.json`
- **Integração:** `../.ai-workspace/INTEGRATION-PROTOCOL.md`

---

## 💡 Dicas

1. **Daemon em Background:**
   - Deixe sempre rodando durante desenvolvimento
   - Verifica status periodicamente com `python ai-daemon.py status`

2. **Bootstrap para Rápido Acesso:**
   - Crie alias: `alias ai="python scripts/ai-bootstrap.py"`
   - Use: `ai "criar rag"`

3. **Wizard para Aprender:**
   - Use quando aprender conceitos novos
   - Pergunte explicações técnicas quando confortável

4. **Combine os 3:**
   - Daemon monitora (background)
   - Bootstrap executa (foreground)
   - Wizard ensina (quando necessário)

---

**Versão:** 1.0.0
**Última atualização:** 2025-10-06
**Compatibilidade:** Python 3.8+

**🚀 Maximize sua produtividade com automação inteligente!**

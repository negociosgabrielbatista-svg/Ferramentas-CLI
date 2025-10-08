# GUIA DE INICIO RAPIDO - 5 MINUTOS

**Objetivo:** Ter o sistema rodando em 5 minutos

---

## PRE-REQUISITOS

- ✅ Python 3.10+
- ✅ pip
- ✅ Windows/Mac/Linux

---

## PASSO 1: SETUP (2 minutos)

```bash
# 1.1 Navegar para a raiz do projeto AI_DevTools_CLI_V2
cd "C:\Users\gabri\Desktop\AI_DevTools_CLI_V2"

# 1.2 Criar ambiente virtual
python -m venv venv

# 1.3 Ativar ambiente
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 1.4 Instalar o pacote em modo editável
# Isso instalará todas as dependências e os comandos do CLI.
pip install -e .
```

---

## PASSO 2: USAR (2 minutos)

```bash
# 2.1 Executar no seu projeto usando o comando com resiliência
ai-config ./seu-projeto

# 2.2 Responder perguntas
# - Nome do projeto: [seu nome]
# - Objetivo: [descrever em 1-2 frases]
# - (perguntas especificas por tipo)

# 2.3 Aguardar geracao (< 15 segundos)
```

---

## PASSO 3: RESULTADO (1 minuto)

```bash
# 3.1 Verificar arquivos gerados
ls ./seu-projeto/CLAUDE.md
ls ./seu-projeto/GEMINI.md

# 3.2 Revisar configs
cat ./seu-projeto/CLAUDE.md

# 3.3 Iniciar Claude Code
claude code ./seu-projeto
```

---

## PRONTO! 🎉

Seu projeto agora tem configs personalizadas.

**Proximos passos:**
1. Ver [ARQUITETURA.md](ARQUITETURA.md) para entender o sistema
2. Ver [../examples/](../examples/) para exemplos
3. Ver [../agents/README.md](../agents/README.md) para agentes

---

## TROUBLESHOOTING

### Erro: ModuleNotFoundError
```bash
# Solucao: Instalar dependencias
pip install -r requirements.txt
```

### Erro: Projeto nao encontrado
```bash
# Solucao: Verificar path
python -m cli.auto_configurador ./path/correto/projeto
```

### Erro: UnicodeEncodeError (Windows)
```bash
# Solucao: Encoding ja esta tratado no codigo
# Se persistir, use WSL ou Python 3.10+
```

---

**Versao:** 1.0.0
**Tempo estimado:** 5 minutos

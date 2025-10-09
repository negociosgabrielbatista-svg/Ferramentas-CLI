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
# (Você já deve estar aqui se clonou o repositório)

# 1.2 Criar e ativar ambiente virtual (opcional, mas recomendado)
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 1.3 Instalar o CLI em modo editável
# Isso instalará todas as dependências e os comandos 'ai-config'.
pip install -e .
```

---

## PASSO 2: USAR (2 minutos)

```bash
# 2.1 Executar no seu projeto usando o comando principal
# O sistema irá analisar seu projeto e propor uma reorganização.
# Você será perguntado se deseja aplicar as mudanças.
ai-config ./seu-projeto

# Para execução não-interativa (automatizada), use a flag --yes:
# ai-config ./seu-projeto --yes

# 2.2 Aguardar geração (< 15 segundos)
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

### Erro: EOFError: EOF when reading a line
```bash
# Solucao: Este erro ocorre em ambientes não-interativos (como scripts ou CI/CD)
# quando o sistema espera uma confirmação do usuário.
# Use a flag --yes para pular a confirmação:
ai-config ./seu-projeto --yes
```

### Erro: Projeto nao encontrado
```bash
# Solucao: Verificar path
ai-config ./path/correto/projeto
```

### Erro: UnicodeEncodeError (Windows)
```bash
# Solucao: Este erro foi corrigido internamente no código.
# Se persistir, verifique se está usando Python 3.10+ e um terminal compatível com UTF-8.
```

---

**Versao:** 1.0.0
**Tempo estimado:** 5 minutos

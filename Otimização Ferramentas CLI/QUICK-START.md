# ⚡ Quick Start Guide - 5 Minutos

Guia ultra-rápido para começar a usar o sistema de otimização de ferramentas CLI.

## 🚀 Em 3 Passos

### 1️⃣ Verifique que está tudo ok (30 segundos)

```bash
# Liste os arquivos principais
ls -la

# Deve ver:
# ✅ CLAUDE.md
# ✅ GEMINI.md
# ✅ .clauderc
# ✅ .claude/ (pasta)
# ✅ docs/ (pasta)
```

### 2️⃣ Teste com comando simples (2 minutos)

**No Claude Code, digite:**

```
Olá! Me explique o que este sistema faz e me mostre um exemplo simples.
```

O Claude deve:
- ✅ Ler automaticamente CLAUDE.md
- ✅ Explicar o sistema
- ✅ Oferecer exemplos práticos

### 3️⃣ Analise seu primeiro projeto (3 minutos)

**No Claude Code, use:**

```
/analyze-project

# Ou simplesmente:
Analise este projeto: [caminho/para/seu/projeto]
```

O sistema vai:
1. Detectar tecnologias automaticamente
2. Fazer perguntas contextuais
3. Criar CLAUDE.md e GEMINI.md personalizados
4. Gerar relatório completo

## 🎯 Comandos Mais Úteis

```bash
# Verificar qualidade do código
/check-quality

# Criar sistema RAG completo
/create-rag

# Corrigir erro específico
/fix-errors

# Otimizar performance
/optimize-performance
```

## 📚 Próximos Passos

**Para iniciantes:**
→ Leia `docs/GUIA-SUPER-SIMPLES-TDAH.md`

**Para intermediários:**
→ Leia `docs/META-CONFIG-COMPLETO-CONTEXTO-TOTAL.md`

**Para avançados:**
→ Leia `README.md` completo e customize tudo

## 🆘 Problemas Comuns

### Comando não funciona
```bash
# Verifique se existe:
cat .claude/commands.json
```

### Claude não lê configurações
```bash
# Verifique o .clauderc:
cat .clauderc
```

### Preciso de ajuda específica
```bash
# Use o prompt de debug:
# No Claude: "Execute o debug-expert prompt e me ajude com [seu problema]"
```

## ✅ Checklist de Validação

- [ ] Arquivos CLAUDE.md e GEMINI.md existem na raiz
- [ ] Pasta .claude/ tem 3 arquivos (settings, commands, prompts)
- [ ] Pasta docs/ tem 7 arquivos markdown
- [ ] Comando /analyze-project funciona
- [ ] Claude responde usando as configurações

Se todos ✅, está **100% pronto para usar!** 🎉

---

**Tempo total: ~5 minutos**
**Próximo passo:** Use em projeto real e veja a mágica acontecer! ✨

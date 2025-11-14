# 🤖 Configuração de Auto-Commit para Gemini CLI

Automação completa de Git para trabalhar com Gemini CLI e sincronizar mudanças com GitHub.

## 📋 Arquivos

- `config.json` - Configurações do Gemini CLI (branch, repositório, hooks)
- `auto-commit.sh` - Script principal de auto-commit (Bash)
- `README.md` - Este arquivo

## 🚀 Setup Rápido

### No seu computador local:

```bash
# 1. Copie a pasta .gemini para o seu diretório de trabalho
cp -r /caminho/deste/repo/.gemini ~/Área\ de\ Trabalho/Projetos/n8n-mcp-main/

# 2. Entre no diretório
cd ~/Área\ de\ Trabalho/Projetos/n8n-mcp-main

# 3. Teste o script
bash .gemini/auto-commit.sh
```

## 📖 Como Usar

### Opção 1: Comando Direto (Recomendado)

```bash
# Auto-commit com mensagem padrão
bash .gemini/auto-commit.sh

# Auto-commit com mensagem personalizada
bash .gemini/auto-commit.sh "Minha mensagem de commit"
```

### Opção 2: Criar Alias no Terminal

Adicione ao `~/.bashrc` ou `~/.zshrc`:

```bash
# Alias para Gemini auto-commit
alias gemini-commit='bash .gemini/auto-commit.sh'
alias gemini-sync='git pull origin claude/share-local-directories-01FAvuCQo7KEXAn8pjk99vxC --rebase'
```

Depois:

```bash
source ~/.bashrc  # ou source ~/.zshrc

# Use os aliases
gemini-commit
gemini-commit "Minhas mudanças"
gemini-sync
```

### Opção 3: Script Python (Alternativo)

```bash
python3 .claude/hooks/gemini-auto-commit.py
```

## 🔄 Workflow Automático

O script executa os seguintes passos:

1. **Pull**: Sincroniza com o repositório remoto
   ```bash
   git pull origin claude/share-local-directories-01FAvuCQo7KEXAn8pjk99vxC --rebase
   ```

2. **Add**: Adiciona todas as mudanças
   ```bash
   git add .
   ```

3. **Commit**: Cria commit com timestamp
   ```bash
   git commit -m "Auto-commit: Mudanças via Gemini CLI - 2025-11-14 10:30:45"
   ```

4. **Push**: Envia para GitHub
   ```bash
   git push -u origin claude/share-local-directories-01FAvuCQo7KEXAn8pjk99vxC
   ```

## ⚙️ Configuração

### Editar Branch ou Repositório

Edite `.gemini/config.json`:

```json
{
  "git": {
    "autoCommit": {
      "branch": "sua-branch-aqui",
      "repository": "https://github.com/usuario/repo.git"
    }
  }
}
```

### Personalizar Mensagens de Commit

Edite `.gemini/auto-commit.sh` na linha:

```bash
COMMIT_MSG="Auto-commit: Mudanças via Gemini CLI - $TIMESTAMP"
```

## 🔔 Notificações

O script exibe notificações coloridas:

- 🔵 **Azul (ℹ️)** - Informação
- 🟢 **Verde (✅)** - Sucesso
- 🔴 **Vermelho (❌)** - Erro
- 🟡 **Amarelo (⚠️)** - Aviso

## 🛠️ Troubleshooting

### Erro: "Não está em um repositório Git"

Verifique se você está no diretório correto:

```bash
cd ~/Área\ de\ Trabalho/Projetos/n8n-mcp-main
git status
```

### Erro: "Permission denied"

Torne o script executável:

```bash
chmod +x .gemini/auto-commit.sh
```

### Conflitos de Merge

Se houver conflitos durante o pull:

```bash
# Resolva os conflitos nos arquivos
git add .
git rebase --continue
git push -u origin claude/share-local-directories-01FAvuCQo7KEXAn8pjk99vxC
```

## 🔗 Integração com Gemini CLI

### Hook Automático

Para executar automaticamente após cada edição do Gemini, adicione ao seu script de chamada do Gemini:

```bash
#!/bin/bash
# Seu comando Gemini CLI aqui
gemini-cli "$@"

# Auto-commit após edições
if [ -f ".gemini/auto-commit.sh" ]; then
    bash .gemini/auto-commit.sh
fi
```

## 📊 Status e Logs

### Verificar Status

```bash
git status
git log --oneline -5
```

### Ver Últimos Commits

```bash
git log --graph --oneline --all -10
```

### Ver Mudanças

```bash
git diff
git diff --staged
```

## 🔐 Segurança

- Nunca commite arquivos com senhas ou tokens
- Use `.gitignore` para arquivos sensíveis
- Revise mudanças antes do commit em produção

### Exemplo .gitignore:

```
.env
.env.local
credentials.json
*.key
*.pem
secrets/
```

## 📝 Notas

- **Branch**: `claude/share-local-directories-01FAvuCQo7KEXAn8pjk99vxC`
- **Repositório**: `CATAP-V5.0-Compliant---Triple-MCP-Stack`
- **Commits**: Automáticos com timestamp
- **Rebase**: Habilitado por padrão para histórico limpo

---

**Última atualização**: 2025-11-14

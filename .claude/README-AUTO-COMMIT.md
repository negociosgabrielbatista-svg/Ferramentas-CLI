# 🤖 Configuração de Auto-Commit para Claude Code e Gemini CLI

Este diretório contém scripts e configurações para automatizar o processo de commit e push após edições feitas pelo Claude Code ou Gemini CLI.

## 📁 Estrutura

```
.claude/
├── settings.json                 # Configurações do Claude Code
├── hooks/
│   ├── auto-commit.sh           # Hook para Claude Code (Bash)
│   └── gemini-auto-commit.py    # Hook para Gemini CLI (Python)
├── setup-git-aliases.sh         # Script para configurar aliases do Git
└── README-AUTO-COMMIT.md        # Este arquivo
```

## 🚀 Setup Inicial

### 1. Configurar Aliases do Git (Recomendado)

Execute uma vez no seu terminal local:

```bash
cd ~/Área\ de\ Trabalho/Projetos/n8n-mcp-main
bash .claude/setup-git-aliases.sh
```

Isso criará aliases globais do Git que você pode usar em qualquer lugar.

### 2. Usar no Seu Diretório Local

Copie a pasta `.claude` para o seu diretório de trabalho:

```bash
# No seu terminal local
cp -r /caminho/deste/repo/.claude ~/Área\ de\ Trabalho/Projetos/n8n-mcp-main/
```

## 📋 Como Usar

### Opção 1: Aliases do Git (Mais Simples)

Após executar o setup, você pode usar:

```bash
# Sincronizar com GitHub (pull)
git sync-claude

# Add + Commit + Push
git push-claude "Descrição das mudanças"

# Workflow completo: Sync + Add + Commit + Push
git auto-sync "Minhas mudanças"
```

### Opção 2: Scripts Manuais

**Para Claude Code:**
```bash
bash .claude/hooks/auto-commit.sh
```

**Para Gemini CLI:**
```bash
python3 .claude/hooks/gemini-auto-commit.py
```

### Opção 3: Automático (Avançado)

Para executar automaticamente após cada edição, configure um hook no seu editor ou shell.

#### Para VSCode:

Adicione ao `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Auto Commit",
      "type": "shell",
      "command": "bash .claude/hooks/auto-commit.sh",
      "problemMatcher": []
    }
  ]
}
```

#### Para Bash/Zsh:

Adicione ao `~/.bashrc` ou `~/.zshrc`:

```bash
# Função para auto-commit após edições
auto-commit() {
    if [ -f ".claude/hooks/auto-commit.sh" ]; then
        bash .claude/hooks/auto-commit.sh
    fi
}
```

## 🔄 Fluxo de Trabalho

### Quando Claude Code/Gemini CLI fizer mudanças:

1. As edições são salvas nos arquivos
2. Execute o script de auto-commit (manual ou automático)
3. O script:
   - Faz `git pull` para sincronizar
   - Adiciona todas as mudanças (`git add .`)
   - Cria um commit com timestamp
   - Faz push para o GitHub

### No seu computador local:

```bash
# Sincronizar mudanças feitas pelo Claude
cd ~/Área\ de\ Trabalho/Projetos/n8n-mcp-main
git sync-claude
```

ou

```bash
git pull origin claude/share-local-directories-01FAvuCQo7KEXAn8pjk99vxC
```

## ⚙️ Personalização

### Mudar a Branch

Edite os arquivos e substitua a branch:

- `.claude/settings.json`
- `.claude/hooks/auto-commit.sh`
- `.claude/hooks/gemini-auto-commit.py`
- `.claude/setup-git-aliases.sh`

### Personalizar Mensagens de Commit

Edite a linha `TIMESTAMP` nos scripts para mudar o formato da mensagem.

## 🛠️ Troubleshooting

### Erro: "fatal: could not read Username"

Configure credenciais Git:

```bash
git config --global user.name "Seu Nome"
git config --global user.email "seu@email.com"
```

### Erro: "Permission denied"

Torne os scripts executáveis:

```bash
chmod +x .claude/hooks/*.sh
chmod +x .claude/hooks/*.py
```

### Conflitos de Merge

Se houver conflitos:

```bash
git pull origin claude/share-local-directories-01FAvuCQo7KEXAn8pjk99vxC --rebase
# Resolva os conflitos
git add .
git rebase --continue
git push -u origin claude/share-local-directories-01FAvuCQo7KEXAn8pjk99vxC
```

## 📝 Notas Importantes

1. **Arquivo Grande**: O aviso sobre `data/nodes.db` (59.72 MB) pode ser resolvido adicionando ao `.gitignore` se necessário
2. **Commits Automáticos**: Os commits terão timestamps para rastreabilidade
3. **Segurança**: Nunca commite arquivos com senhas ou tokens. Use `.gitignore`

## 🔗 Links Úteis

- [Documentação Git](https://git-scm.com/doc)
- [GitHub - Git Large File Storage](https://git-lfs.github.com/)
- [VSCode Tasks](https://code.visualstudio.com/docs/editor/tasks)

---

**Branch Atual:** `claude/share-local-directories-01FAvuCQo7KEXAn8pjk99vxC`

**Repositório:** `https://github.com/negociosgabrielbatista-svg/CATAP-V5.0-Compliant---Triple-MCP-Stack.git`

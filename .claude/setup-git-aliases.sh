#!/bin/bash

# Script para configurar aliases do Git para auto-commit
# Execute apenas uma vez: bash .claude/setup-git-aliases.sh

BRANCH="claude/share-local-directories-01FAvuCQo7KEXAn8pjk99vxC"

echo "🔧 Configurando aliases do Git..."

# Alias para sync (pull)
git config --global alias.sync-claude "!git pull origin $BRANCH --rebase"

# Alias para push completo (add + commit + push)
git config --global alias.push-claude "!f() { \
    git add . && \
    git commit -m \"\${1:-Auto-commit: $(date '+%Y-%m-%d %H:%M:%S')}\" && \
    git push -u origin $BRANCH; \
}; f"

# Alias para workflow completo (sync + add + commit + push)
git config --global alias.auto-sync "!f() { \
    git pull origin $BRANCH --rebase && \
    git add . && \
    git commit -m \"\${1:-Auto-commit: $(date '+%Y-%m-%d %H:%M:%S')}\" && \
    git push -u origin $BRANCH; \
}; f"

echo "✅ Aliases configurados com sucesso!"
echo ""
echo "📋 Comandos disponíveis:"
echo "   git sync-claude          → Sincroniza com o GitHub (pull)"
echo "   git push-claude [msg]    → Add + Commit + Push"
echo "   git auto-sync [msg]      → Sync + Add + Commit + Push (completo)"
echo ""
echo "Exemplo de uso:"
echo "   git auto-sync \"Minhas mudanças\""

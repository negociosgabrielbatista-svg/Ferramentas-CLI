#!/bin/bash

# Script de auto-commit para Claude Code
# Executa automaticamente após edições

BRANCH="claude/share-local-directories-01FAvuCQo7KEXAn8pjk99vxC"
REPO_DIR="$(git rev-parse --show-toplevel 2>/dev/null)"

# Verifica se estamos em um repositório git
if [ -z "$REPO_DIR" ]; then
    echo "⚠️  Não está em um repositório Git"
    exit 0
fi

cd "$REPO_DIR"

# Verifica se há mudanças
if [[ -z $(git status -s) ]]; then
    echo "✅ Nenhuma mudança para commitar"
    exit 0
fi

echo "🔄 Sincronizando com o repositório remoto..."
git pull origin "$BRANCH" --rebase

echo "📝 Adicionando mudanças..."
git add .

echo "💾 Criando commit..."
TIMESTAMP=$(date '+%Y-%m-%d %H:%M:%S')
git commit -m "Auto-commit: Mudanças via Claude Code - $TIMESTAMP"

echo "🚀 Enviando para o GitHub..."
git push -u origin "$BRANCH"

if [ $? -eq 0 ]; then
    echo "✅ Commit e push realizados com sucesso!"
else
    echo "❌ Erro ao fazer push. Execute manualmente: git push -u origin $BRANCH"
fi

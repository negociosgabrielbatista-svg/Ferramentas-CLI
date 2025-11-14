#!/bin/bash

# Script de auto-commit para Gemini CLI
# Lê configurações de .gemini/config.json

CONFIG_FILE=".gemini/config.json"
BRANCH="claude/share-local-directories-01FAvuCQo7KEXAn8pjk99vxC"

# Cores para output
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Função para exibir mensagens coloridas
log_info() {
    echo -e "${BLUE}ℹ️  $1${NC}"
}

log_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

log_error() {
    echo -e "${RED}❌ $1${NC}"
}

log_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

# Verifica se está em um repositório Git
if ! git rev-parse --show-toplevel >/dev/null 2>&1; then
    log_warning "Não está em um repositório Git"
    exit 0
fi

# Verifica se há mudanças
if [[ -z $(git status -s) ]]; then
    log_success "Nenhuma mudança para commitar"
    exit 0
fi

# Executa workflow
log_info "Iniciando workflow de auto-commit..."

# 1. Pull (sincronizar)
log_info "Sincronizando com repositório remoto..."
if git pull origin "$BRANCH" --rebase; then
    log_success "Sincronização concluída"
else
    log_error "Erro ao sincronizar. Verifique conflitos."
    exit 1
fi

# 2. Add (adicionar mudanças)
log_info "Adicionando mudanças..."
git add .

# 3. Commit
log_info "Criando commit..."
TIMESTAMP=$(date '+%Y-%m-%d %H:%M:%S')
COMMIT_MSG="Auto-commit: Mudanças via Gemini CLI - $TIMESTAMP"

if [ -n "$1" ]; then
    COMMIT_MSG="$1"
fi

if git commit -m "$COMMIT_MSG"; then
    log_success "Commit criado: $COMMIT_MSG"
else
    log_error "Erro ao criar commit"
    exit 1
fi

# 4. Push
log_info "Enviando para GitHub..."
if git push -u origin "$BRANCH"; then
    log_success "Commit e push realizados com sucesso!"
    log_info "Branch: $BRANCH"
else
    log_error "Erro ao fazer push"
    log_warning "Execute manualmente: git push -u origin $BRANCH"
    exit 1
fi

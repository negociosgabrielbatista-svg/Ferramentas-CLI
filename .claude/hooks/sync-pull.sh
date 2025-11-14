#!/bin/bash

# Script de sincronização automática (PULL)
# Executado SEMPRE ao iniciar sessão do Claude Code

BRANCH="claude/share-local-directories-01FAvuCQo7KEXAn8pjk99vxC"
REPO_DIR="$(git rev-parse --show-toplevel 2>/dev/null)"

# Cores
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${BLUE}🔄 AUTO-SYNC: Iniciando sessão Claude Code${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"

# Verifica se estamos em um repositório git
if [ -z "$REPO_DIR" ]; then
    echo -e "${YELLOW}⚠️  Não está em um repositório Git - pulando sync${NC}"
    exit 0
fi

cd "$REPO_DIR"

echo -e "${BLUE}📂 Repositório: $REPO_DIR${NC}"
echo -e "${BLUE}🌿 Branch: $BRANCH${NC}"
echo ""

# Sincronizar com o remoto
echo -e "${BLUE}🔽 Sincronizando com GitHub...${NC}"
if git pull origin "$BRANCH" --rebase 2>&1; then
    echo -e "${GREEN}✅ Sincronização concluída com sucesso!${NC}"
else
    echo -e "${RED}⚠️  Aviso: Não foi possível sincronizar (pode ser primeira vez)${NC}"
    echo -e "${YELLOW}   Continuando normalmente...${NC}"
fi

echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${GREEN}✅ Sessão iniciada - pronto para trabalhar!${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""

#!/bin/bash

# Script de instalação para Auto-Commit (Claude Code + Gemini CLI)
# Execute: bash install-auto-commit.sh

YELLOW='\033[1;33m'
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m'

echo -e "${BLUE}╔════════════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║  Auto-Commit Setup - Claude Code & Gemini CLI ║${NC}"
echo -e "${BLUE}╚════════════════════════════════════════════════╝${NC}"
echo ""

# Detectar diretório de destino
echo -e "${YELLOW}📁 Onde está o seu projeto n8n-mcp?${NC}"
echo "   Exemplo: /home/gabrielbatista/Área de Trabalho/Projetos/n8n-mcp-main"
echo ""
read -p "Caminho completo: " TARGET_DIR

# Validar diretório
if [ ! -d "$TARGET_DIR" ]; then
    echo -e "${RED}❌ Diretório não encontrado: $TARGET_DIR${NC}"
    exit 1
fi

echo ""
echo -e "${BLUE}🚀 Instalando configurações...${NC}"

# Copiar .claude
echo -e "${YELLOW}📋 Copiando configurações do Claude Code...${NC}"
cp -r .claude "$TARGET_DIR/"
chmod +x "$TARGET_DIR/.claude/hooks/"*.sh
chmod +x "$TARGET_DIR/.claude/hooks/"*.py
chmod +x "$TARGET_DIR/.claude/setup-git-aliases.sh"
echo -e "${GREEN}✅ .claude/ copiado${NC}"

# Copiar .gemini
echo -e "${YELLOW}📋 Copiando configurações do Gemini CLI...${NC}"
cp -r .gemini "$TARGET_DIR/"
chmod +x "$TARGET_DIR/.gemini/auto-commit.sh"
echo -e "${GREEN}✅ .gemini/ copiado${NC}"

# Configurar aliases
echo ""
echo -e "${YELLOW}⚙️  Deseja configurar aliases globais do Git? (s/n)${NC}"
read -p "Resposta: " SETUP_ALIASES

if [[ "$SETUP_ALIASES" =~ ^[Ss]$ ]]; then
    cd "$TARGET_DIR"
    bash .claude/setup-git-aliases.sh
fi

# Adicionar aliases ao shell
echo ""
echo -e "${YELLOW}⚙️  Deseja adicionar aliases ao seu terminal? (s/n)${NC}"
read -p "Resposta: " SETUP_SHELL

if [[ "$SETUP_SHELL" =~ ^[Ss]$ ]]; then
    SHELL_RC=""
    if [ -f "$HOME/.bashrc" ]; then
        SHELL_RC="$HOME/.bashrc"
    elif [ -f "$HOME/.zshrc" ]; then
        SHELL_RC="$HOME/.zshrc"
    fi

    if [ -n "$SHELL_RC" ]; then
        echo "" >> "$SHELL_RC"
        echo "# Auto-commit aliases - Claude Code & Gemini CLI" >> "$SHELL_RC"
        echo "alias gemini-commit='bash .gemini/auto-commit.sh'" >> "$SHELL_RC"
        echo "alias gemini-sync='git pull origin claude/share-local-directories-01FAvuCQo7KEXAn8pjk99vxC --rebase'" >> "$SHELL_RC"
        echo "alias claude-commit='bash .claude/hooks/auto-commit.sh'" >> "$SHELL_RC"

        echo -e "${GREEN}✅ Aliases adicionados a $SHELL_RC${NC}"
        echo -e "${YELLOW}Execute: source $SHELL_RC${NC}"
    fi
fi

echo ""
echo -e "${GREEN}╔════════════════════════════════════════════════╗${NC}"
echo -e "${GREEN}║           ✅ Instalação Concluída!             ║${NC}"
echo -e "${GREEN}╚════════════════════════════════════════════════╝${NC}"
echo ""
echo -e "${BLUE}📖 Próximos passos:${NC}"
echo ""
echo "1. Entre no seu diretório:"
echo "   cd $TARGET_DIR"
echo ""
echo "2. Para Claude Code, execute:"
echo "   bash .claude/hooks/auto-commit.sh"
echo ""
echo "3. Para Gemini CLI, execute:"
echo "   bash .gemini/auto-commit.sh"
echo ""
echo "4. Ou use os aliases (se configurou):"
echo "   gemini-commit"
echo "   claude-commit"
echo ""
echo -e "${BLUE}📚 Documentação:${NC}"
echo "   - Claude Code: .claude/README-AUTO-COMMIT.md"
echo "   - Gemini CLI:  .gemini/README.md"
echo ""

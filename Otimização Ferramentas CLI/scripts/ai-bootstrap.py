#!/usr/bin/env python3
"""
🤖 AI Bootstrap - Inicializador Inteligente do Sistema Claude↔Gemini

Este script detecta intenção do usuário em linguagem natural e inicia
automaticamente o workflow apropriado.

Uso:
    python ai-bootstrap.py "quero criar um sistema RAG"
    python ai-bootstrap.py "preciso otimizar meu código"
    python ai-bootstrap.py "help"

    # Ou modo interativo:
    python ai-bootstrap.py
"""

import os
import sys
import json
import subprocess
from pathlib import Path
from datetime import datetime

# ============================================================================
# CONFIGURAÇÃO
# ============================================================================

SYSTEM_ROOT = Path(__file__).parent.absolute()
CLAUDE_COMMANDS = SYSTEM_ROOT / ".claude" / "commands.json"
SESSION_DIR = SYSTEM_ROOT / ".ai-workspace" / "sessions"
HANDOFF_DIR = SYSTEM_ROOT / ".ai-workspace" / "handoffs"

# ============================================================================
# MAPEAMENTO DE INTENÇÕES → WORKFLOWS
# ============================================================================

INTENT_MAPPING = {
    # Análise e Setup
    "análise|analisar|revisar|avaliar|projeto novo|novo projeto": {
        "command": "/analyze-project",
        "description": "🔍 Análise completa do projeto",
        "workflow": "analyze",
        "tool": "claude",
        "auto_session": True
    },

    # Qualidade
    "qualidade|score|pontos|avaliação|quanto vale": {
        "command": "/check-quality",
        "description": "📊 Verificação de qualidade (0-100)",
        "workflow": "quality",
        "tool": "claude",
        "auto_session": False
    },

    # RAG System
    "rag|sistema rag|retrieval|embedding|vector|chroma|busca semântica": {
        "command": "/create-rag",
        "description": "🤖 Criar Sistema RAG Enterprise",
        "workflow": "create_rag",
        "tool": "claude",
        "auto_session": True
    },

    # Data Pipeline
    "dados|pipeline|etl|processar|excel|csv|planilha|tabela": {
        "command": "/create-pipeline",
        "description": "📊 Criar Pipeline de Dados",
        "workflow": "create_pipeline",
        "tool": "claude",
        "auto_session": True
    },

    # Dashboard
    "dashboard|gráfico|visualização|relatório|streamlit|plotly": {
        "command": "/create-dashboard",
        "description": "📈 Criar Dashboard Analytics",
        "workflow": "create_dashboard",
        "tool": "claude",
        "auto_session": True
    },

    # Performance
    "otimizar|performance|lento|rápido|velocidade|melhorar|otimização": {
        "command": "/optimize-performance",
        "description": "⚡ Otimizar Performance",
        "workflow": "optimize",
        "tool": "gemini",  # Gemini é melhor para otimização
        "auto_session": True,
        "handoff_reason": "Análise profunda de performance necessária"
    },

    # Debug e Erros
    "erro|bug|problema|não funciona|falha|corrigir|debug": {
        "command": "/fix-errors",
        "description": "🐛 Corrigir Erros",
        "workflow": "debug",
        "tool": "claude",
        "auto_session": True
    },

    # Sessões
    "começar|iniciar|start|começando": {
        "command": "/start-session",
        "description": "▶️ Iniciar Sessão",
        "workflow": "session_start",
        "tool": "claude",
        "auto_session": False  # Já é o comando de sessão
    },

    "terminar|finalizar|acabar|concluir|end": {
        "command": "/end-session",
        "description": "⏹️ Finalizar Sessão",
        "workflow": "session_end",
        "tool": "claude",
        "auto_session": False
    },

    # Integração
    "handoff|passar|gemini|integração|colaboração": {
        "command": "/create-handoff",
        "description": "🔄 Criar Handoff para Gemini",
        "workflow": "handoff",
        "tool": "claude",
        "auto_session": False
    },

    "contexto|histórico|sessões|o que foi feito": {
        "command": "/sync-context",
        "description": "🔄 Sincronizar Contexto",
        "workflow": "sync",
        "tool": "claude",
        "auto_session": False
    },

    # Evolução
    "evoluir|melhorar sistema|atualizar|upgrade|evolution": {
        "command": "/apply-evolution",
        "description": "🔄 Aplicar Evoluções",
        "workflow": "evolution",
        "tool": "claude",
        "auto_session": False
    },

    # Backup
    "restaurar|voltar|backup|restore|recuperar": {
        "command": "/restore-backup",
        "description": "💾 Restaurar Backup",
        "workflow": "restore",
        "tool": "claude",
        "auto_session": False
    },

    # Help
    "help|ajuda|comando|o que posso fazer|options": {
        "command": None,
        "description": "❓ Mostrar Ajuda",
        "workflow": "help",
        "tool": None,
        "auto_session": False
    }
}

# ============================================================================
# FUNÇÕES PRINCIPAIS
# ============================================================================

def detect_intent(user_input: str) -> dict:
    """
    Detecta a intenção do usuário usando pattern matching.

    Args:
        user_input: Texto do usuário em linguagem natural

    Returns:
        dict com workflow detectado ou None
    """
    import re

    user_input_lower = user_input.lower()

    for pattern, workflow in INTENT_MAPPING.items():
        # Usar regex para match flexível
        if re.search(pattern, user_input_lower):
            return workflow

    return None


def show_help():
    """Mostra ajuda com todos os comandos disponíveis."""
    print("\n" + "="*70)
    print("🦸 AI BOOTSTRAP - SISTEMA INTELIGENTE CLAUDE↔GEMINI")
    print("="*70 + "\n")

    print("💬 FALE NATURALMENTE - O SISTEMA ENTENDE!\n")

    print("📋 EXEMPLOS DE USO:\n")

    examples = [
        ("'quero criar um sistema RAG'", "→ Cria sistema RAG completo"),
        ("'meu código está lento'", "→ Otimiza performance"),
        ("'preciso analisar este projeto'", "→ Análise completa"),
        ("'tem um erro aqui'", "→ Debug e correção"),
        ("'criar dashboard'", "→ Dashboard analytics"),
        ("'processar planilha excel'", "→ Pipeline de dados"),
        ("'quanto vale meu código?'", "→ Score de qualidade"),
    ]

    for example, result in examples:
        print(f"   {example:40} {result}")

    print("\n" + "="*70)
    print("🎯 COMANDOS DISPONÍVEIS:\n")

    # Agrupar por categoria
    categories = {
        "Análise e Setup": ["análise", "qualidade"],
        "Criação": ["rag", "dados", "dashboard"],
        "Otimização": ["otimizar", "erro"],
        "Sessões": ["começar", "terminar"],
        "Integração": ["handoff", "contexto"],
        "Manutenção": ["evoluir", "restaurar"]
    }

    for category, keywords in categories.items():
        print(f"📂 {category}:")
        for keyword in keywords:
            for pattern, workflow in INTENT_MAPPING.items():
                if keyword in pattern.split("|")[0]:
                    print(f"   • {workflow['description']}")
                    break
        print()

    print("="*70)
    print("💡 DICA: Apenas descreva o que você quer fazer!")
    print("="*70 + "\n")


def create_claude_prompt(workflow: dict, user_input: str) -> str:
    """
    Cria o prompt completo para passar ao Claude Code.

    Args:
        workflow: Workflow detectado
        user_input: Input original do usuário

    Returns:
        Prompt formatado para Claude
    """
    prompt_parts = []

    # Auto-start session se necessário
    if workflow.get("auto_session"):
        prompt_parts.append("/start-session")
        prompt_parts.append("")  # Linha em branco

    # Comando principal
    if workflow.get("command"):
        prompt_parts.append(workflow["command"])
        prompt_parts.append("")

    # Contexto adicional do usuário
    prompt_parts.append(f"Contexto do usuário: {user_input}")

    # Se for handoff para Gemini, adicionar instruções
    if workflow.get("tool") == "gemini" and workflow.get("handoff_reason"):
        prompt_parts.append("")
        prompt_parts.append(f"Razão para handoff: {workflow['handoff_reason']}")
        prompt_parts.append("Após completar, criar handoff para Gemini CLI.")

    return "\n".join(prompt_parts)


def execute_workflow(workflow: dict, user_input: str):
    """
    Executa o workflow detectado.

    Args:
        workflow: Workflow a executar
        user_input: Input do usuário
    """
    print("\n" + "🎯" + "="*68)
    print(f"   WORKFLOW DETECTADO: {workflow['description']}")
    print("="*70 + "\n")

    if workflow["workflow"] == "help":
        show_help()
        return

    # Criar prompt para Claude
    claude_prompt = create_claude_prompt(workflow, user_input)

    print("📝 PROMPT GERADO PARA CLAUDE:\n")
    print("-" * 70)
    print(claude_prompt)
    print("-" * 70 + "\n")

    # Salvar em arquivo temporário para Claude ler
    temp_file = SYSTEM_ROOT / ".ai-bootstrap-prompt.txt"
    with open(temp_file, "w", encoding="utf-8") as f:
        f.write(claude_prompt)

    print("✅ Prompt salvo em: .ai-bootstrap-prompt.txt\n")

    # Instruções para o usuário
    print("=" * 70)
    print("🚀 PRÓXIMOS PASSOS:")
    print("=" * 70 + "\n")

    print("1. No Claude Code, execute:")
    print(f"   {workflow['description']}\n")

    print("2. Ou copie e cole o prompt acima diretamente no Claude\n")

    if workflow.get("auto_session"):
        print("✅ Sessão será iniciada automaticamente")

    if workflow.get("tool") == "gemini":
        print(f"⚠️  Este workflow será passado para GEMINI CLI")
        print(f"   Razão: {workflow.get('handoff_reason', 'Análise especializada')}\n")

    print("=" * 70 + "\n")


def interactive_mode():
    """Modo interativo - conversa com o usuário."""
    print("\n" + "🤖" + "="*68)
    print("   MODO INTERATIVO - AI BOOTSTRAP")
    print("="*70 + "\n")
    print("💬 Digite o que você quer fazer (ou 'sair' para encerrar):\n")

    while True:
        try:
            user_input = input("Você: ").strip()

            if not user_input:
                continue

            if user_input.lower() in ["sair", "exit", "quit", "q"]:
                print("\n👋 Até logo! Use com orgulho! 🦸\n")
                break

            # Detectar intenção
            workflow = detect_intent(user_input)

            if workflow:
                execute_workflow(workflow, user_input)
            else:
                print("\n❌ Não entendi. Tente:\n")
                print("   • 'quero criar um sistema RAG'")
                print("   • 'preciso otimizar meu código'")
                print("   • 'help' para ver todos os comandos\n")

        except KeyboardInterrupt:
            print("\n\n👋 Até logo! Use com orgulho! 🦸\n")
            break
        except Exception as e:
            print(f"\n❌ Erro: {e}\n")


def main():
    """Função principal."""
    print("\n" + "🦸" + "="*68)
    print("   AI BOOTSTRAP - SISTEMA INTELIGENTE")
    print("="*70 + "\n")

    # Se não tem argumentos, modo interativo
    if len(sys.argv) == 1:
        interactive_mode()
        return

    # Se tem argumentos, processar como comando único
    user_input = " ".join(sys.argv[1:])

    # Detectar intenção
    workflow = detect_intent(user_input)

    if workflow:
        execute_workflow(workflow, user_input)
    else:
        print("❌ Não entendi sua intenção.\n")
        print("💡 Tente comandos como:\n")
        print("   • 'quero criar um sistema RAG'")
        print("   • 'preciso otimizar meu código'")
        print("   • 'help' para ver todos os comandos\n")
        sys.exit(1)


# ============================================================================
# EXECUÇÃO
# ============================================================================

if __name__ == "__main__":
    main()

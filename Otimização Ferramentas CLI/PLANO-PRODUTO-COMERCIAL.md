#!/usr/bin/env python3
"""
🧙 AI Wizard - Modo Guiado Interativo para Iniciantes

Este wizard guia o usuário passo-a-passo com linguagem simples,
explicações em camadas e checkpoints de confiança.

Uso:
    python ai-wizard.py
"""

import os
import sys
from pathlib import Path
from typing import Optional, List, Tuple

# ============================================================================
# CONFIGURAÇÃO
# ============================================================================

# Emojis para status
EMOJI = {
    "success": "✅",
    "progress": "🔄",
    "pending": "⏳",
    "error": "❌",
    "info": "💡",
    "question": "❓",
    "rocket": "🚀",
    "thinking": "🤔",
    "celebrate": "🎉",
    "warning": "⚠️"
}

# ============================================================================
# FUNÇÕES DE INTERFACE
# ============================================================================

def clear_screen():
    """Limpa a tela (cross-platform)."""
    os.system('cls' if os.name == 'nt' else 'clear')


def print_header(title: str):
    """Imprime cabeçalho bonito."""
    print("\n" + "="*70)
    print(f"  🧙 {title}")
    print("="*70 + "\n")


def print_box(text: str, emoji: str = "info"):
    """Imprime texto em uma caixa."""
    lines = text.split("\n")
    max_len = max(len(line) for line in lines)

    print("╔" + "═"*(max_len + 4) + "╗")
    for line in lines:
        padding = " " * (max_len - len(line))
        print(f"║  {line}{padding}  ║")
    print("╚" + "═"*(max_len + 4) + "╝")
    print()


def ask_choice(question: str, options: List[Tuple[str, str]],
               allow_back: bool = True) -> Optional[int]:
    """
    Faz uma pergunta de múltipla escolha.

    Args:
        question: Pergunta a fazer
        options: Lista de (label, description)
        allow_back: Se permite voltar

    Returns:
        Índice da opção escolhida (0-based) ou None se voltar
    """
    print(f"\n{EMOJI['question']} {question}\n")

    for i, (label, desc) in enumerate(options, 1):
        print(f"  [{i}] {label}")
        if desc:
            print(f"      {EMOJI['info']} {desc}\n")

    if allow_back:
        print(f"  [0] ← Voltar\n")

    while True:
        try:
            choice = input("👉 Escolha: ").strip()
            choice_num = int(choice)

            if choice_num == 0 and allow_back:
                return None

            if 1 <= choice_num <= len(options):
                return choice_num - 1
            else:
                print(f"\n{EMOJI['warning']} Escolha entre 1 e {len(options)}\n")
        except ValueError:
            print(f"\n{EMOJI['warning']} Digite um número!\n")
        except KeyboardInterrupt:
            print("\n\n👋 Até logo!\n")
            sys.exit(0)


def ask_confidence() -> str:
    """
    Checkpoint de confiança.

    Returns:
        'continue', 'explain', ou 'help'
    """
    print("\n" + "─"*70)
    print(f"\n{EMOJI['thinking']} Antes de continuar...\n")
    print("Você está confortável com o que fizemos até agora?\n")

    options = [
        ("😊 Sim, bora continuar!", ""),
        ("🤔 Mais ou menos, explica de novo?", ""),
        ("😰 Não entendi, preciso de ajuda", "")
    ]

    choice = ask_choice("", options, allow_back=False)

    if choice == 0:
        return "continue"
    elif choice == 1:
        return "explain"
    else:
        return "help"


def explain_concept(concept: str, level: int = 1):
    """
    Explica um conceito em múltiplos níveis.

    Args:
        concept: Nome do conceito
        level: Nível de detalhe (1=ELI5, 2=Intermediário, 3=Técnico)
    """
    explanations = {
        "rag": {
            1: """
RAG é como ter um assistente super inteligente que:
1. Lê todos os seus documentos (PDFs, textos, etc)
2. Quando você faz uma pergunta, ele procura a resposta
3. Te dá uma resposta baseada no que encontrou

É tipo um Google só para os SEUS documentos!
            """,
            2: """
RAG = Retrieval Augmented Generation

Como funciona:
1. Seus documentos são divididos em pedaços pequenos
2. Cada pedaço vira um "número especial" (embedding)
3. Quando você pergunta algo, sistema acha pedaços relevantes
4. IA lê esses pedaços e monta uma resposta

Exemplo: "Qual o prazo do projeto X?"
→ Sistema acha documento que fala do projeto X
→ Claude lê e responde: "Prazo é 30/11/2025"
            """,
            3: """
RAG Architecture (Technical):

Components:
• Document Loader: Carrega PDF/TXT/MD
• Chunker: Divide em chunks (500-1000 tokens)
• Embedding Model: text-embedding-3-small (OpenAI)
• Vector Store: ChromaDB (local) ou Pinecone (cloud)
• Retrieval: Similarity search (cosine distance)
• Generation: Claude 3 Sonnet/Opus

Flow:
1. Document → Chunks → Embeddings → Vector DB
2. Query → Embedding → Similarity Search → Top-K chunks
3. Chunks + Query → Claude → Response

Performance:
• Indexing: ~100 docs/min
• Query: <2s (p95)
• Accuracy: 85%+ with good chunking
            """
        },
        "pipeline": {
            1: """
Pipeline de Dados é como uma linha de montagem:

1. Pega dados bagunçados (Excel, CSV)
2. Limpa e organiza
3. Valida se está tudo certo
4. Salva arrumadinho no banco de dados

É tipo arrumar seu quarto, mas com dados!
            """,
            2: """
Data Pipeline - Processamento Automatizado:

Etapas:
1. EXTRACT: Lê dados de fontes (Excel, CSV, APIs)
2. TRANSFORM: Limpa, valida, enriquece
3. LOAD: Salva em banco de dados

Exemplo:
• Você tem 1000 planilhas de vendas
• Pipeline lê todas, valida dados, calcula totais
• Salva tudo organizado no PostgreSQL
• Tempo: 10 min vs 8 horas manual
            """,
            3: """
ETL Pipeline Architecture:

Stack:
• Extract: Pandas, Openpyxl, Requests
• Transform: Pydantic validation, custom business logic
• Load: SQLAlchemy, PostgreSQL

Features:
• Incremental processing (só novos dados)
• Error handling (logs + retry)
• Data quality checks (Pydantic models)
• Performance: Chunked processing (1000 rows/batch)

Monitoring:
• Prometheus metrics
• Grafana dashboards
• Alerts on failures
            """
        }
    }

    if concept not in explanations:
        print(f"\n{EMOJI['error']} Conceito '{concept}' não tem explicação ainda.\n")
        return

    print(f"\n{EMOJI['info']} Explicando: {concept.upper()}\n")

    if level == 1:
        print("═" * 70)
        print("  NÍVEL 1 - SUPER SIMPLES (ELI5)")
        print("═" * 70)
    elif level == 2:
        print("═" * 70)
        print("  NÍVEL 2 - INTERMEDIÁRIO")
        print("═" * 70)
    else:
        print("═" * 70)
        print("  NÍVEL 3 - TÉCNICO")
        print("═" * 70)

    print(explanations[concept][level])

    if level < 3:
        print("─" * 70)
        print(f"\n{EMOJI['question']} Quer mais detalhes?\n")
        options = [
            ("👍 Entendi, pode continuar", ""),
            (f"🔍 Quero nível {level + 1} (mais técnico)", ""),
        ]
        choice = ask_choice("", options, allow_back=False)

        if choice == 1:
            explain_concept(concept, level + 1)


# ============================================================================
# WIZARDS
# ============================================================================

def wizard_main():
    """Wizard principal - escolhe o que fazer."""
    clear_screen()
    print_header("BEM-VINDO AO AI WIZARD!")

    print(f"{EMOJI['celebrate']} Olá! Vou te ajudar passo-a-passo.\n")
    print("Vamos começar?\n")

    input("Pressione ENTER para continuar...")

    while True:
        clear_screen()
        print_header("O QUE VOCÊ QUER FAZER HOJE?")

        options = [
            ("🚀 Criar algo novo", "Sistema RAG, Dashboard, Pipeline de Dados"),
            ("🔧 Melhorar código existente", "Otimizar, refatorar, adicionar testes"),
            ("🐛 Corrigir um problema", "Debug, resolver erros"),
            ("📚 Aprender sobre o sistema", "Tutoriais, exemplos, explicações")
        ]

        choice = ask_choice("", options, allow_back=False)

        if choice == 0:
            wizard_create()
        elif choice == 1:
            wizard_improve()
        elif choice == 2:
            wizard_debug()
        else:
            wizard_learn()


def wizard_create():
    """Wizard para criar algo novo."""
    clear_screen()
    print_header("CRIAR ALGO NOVO")

    print(f"{EMOJI['rocket']} Vamos criar algo incrível!\n")

    options = [
        ("🤖 Sistema RAG", "Busca inteligente em documentos"),
        ("📊 Dashboard", "Gráficos e visualizações"),
        ("⚙️ Pipeline de Dados", "Processar Excel, CSV automaticamente"),
        ("🌐 API Full-Stack", "Backend + Frontend completo")
    ]

    choice = ask_choice("O que quer criar?", options)

    if choice is None:
        return  # Voltar

    # Explicar o conceito
    concepts = ["rag", "dashboard", "pipeline", "api"]
    concept = concepts[choice]

    print(f"\n{EMOJI['thinking']} Antes de começar, deixa eu explicar o que é isso...\n")
    input("Pressione ENTER...")

    explain_concept(concept, level=1)

    # Checkpoint de confiança
    confidence = ask_confidence()

    if confidence == "help":
        print(f"\n{EMOJI['info']} Vou conectar você com a documentação completa!\n")
        print("Leia: README.md ou QUICK-START.md\n")
        input("Pressione ENTER quando estiver pronto...")
        return
    elif confidence == "explain":
        explain_concept(concept, level=2)

    # Continuar com criação
    print(f"\n{EMOJI['rocket']} Perfeito! Vamos criar!\n")
    print(f"Execute no Claude Code:\n")
    print(f"  /create-{concept}\n")
    print(f"Ou use:\n")
    print(f"  python ai-bootstrap.py \"criar {concepts[choice]}\"\n")

    input("\nPressione ENTER para voltar ao menu...")


def wizard_improve():
    """Wizard para melhorar código."""
    clear_screen()
    print_header("MELHORAR CÓDIGO")

    print(f"{EMOJI['thinking']} O que você quer melhorar?\n")

    options = [
        ("⚡ Performance (está lento)", "Otimizar velocidade"),
        ("📝 Qualidade do código", "Refatorar, organizar melhor"),
        ("🧪 Adicionar testes", "Criar testes automáticos"),
        ("📚 Documentação", "README, comentários")
    ]

    choice = ask_choice("", options)

    if choice is None:
        return

    commands = [
        "/optimize-performance",
        "/check-quality",
        "criar testes para o projeto",
        "melhorar documentação"
    ]

    print(f"\n{EMOJI['rocket']} Execute no Claude:\n")
    print(f"  {commands[choice]}\n")

    input("Pressione ENTER para voltar...")


def wizard_debug():
    """Wizard para debug."""
    clear_screen()
    print_header("CORRIGIR PROBLEMA")

    print(f"{EMOJI['thinking']} Que tipo de problema?\n")

    options = [
        ("❌ Erro ao executar", "Código quebra, exception"),
        ("🐌 Muito lento", "Performance ruim"),
        ("🤷 Não faz o que deveria", "Lógica errada"),
        ("📦 Problema de dependência", "ImportError, ModuleNotFound")
    ]

    choice = ask_choice("", options)

    if choice is None:
        return

    print(f"\n{EMOJI['info']} Dica:\n")

    tips = [
        "Copie a mensagem de erro completa e cole no Claude com '/fix-errors'",
        "Use '/optimize-performance' e descreva onde está lento",
        "Explique o comportamento esperado vs atual para o Claude",
        "Liste as dependências que faltam e use '/fix-errors'"
    ]

    print(f"  {tips[choice]}\n")

    input("Pressione ENTER para voltar...")


def wizard_learn():
    """Wizard para aprender."""
    clear_screen()
    print_header("APRENDER SOBRE O SISTEMA")

    print(f"{EMOJI['info']} O que quer aprender?\n")

    options = [
        ("🤖 O que é RAG?", "Sistema de busca inteligente"),
        ("⚙️ O que é Pipeline de Dados?", "Processamento automatizado"),
        ("📊 Como funciona o sistema?", "Arquitetura geral"),
        ("🎯 Ver todos os comandos", "Lista completa")
    ]

    choice = ask_choice("", options)

    if choice is None:
        return

    if choice == 0:
        explain_concept("rag", level=1)
    elif choice == 1:
        explain_concept("pipeline", level=1)
    elif choice == 2:
        print_box("""
COMO O SISTEMA FUNCIONA:

1. VOCÊ FAZ UMA PERGUNTA EM LINGUAGEM NATURAL
   Ex: "quero criar um sistema RAG"

2. AI-BOOTSTRAP DETECTA SUA INTENÇÃO
   Entende que você quer criar RAG

3. GERA PROMPT PARA CLAUDE CODE
   Cria o comando correto automaticamente

4. CLAUDE EXECUTA O WORKFLOW
   Cria tudo que você precisa

5. SISTEMA APRENDE E EVOLUI
   Próxima vez será ainda melhor!
        """)
    else:
        print("\n📋 COMANDOS DISPONÍVEIS:\n")
        print("  • /analyze-project - Analisar projeto")
        print("  • /create-rag - Criar sistema RAG")
        print("  • /create-pipeline - Pipeline de dados")
        print("  • /create-dashboard - Dashboard")
        print("  • /optimize-performance - Otimizar")
        print("  • /fix-errors - Corrigir erros")
        print("  • /check-quality - Ver score 0-100\n")
        print("Ou use linguagem natural:\n")
        print('  python ai-bootstrap.py "quero criar um RAG"\n')

    input("\nPressione ENTER para voltar...")


# ============================================================================
# MAIN
# ============================================================================

def main():
    """Função principal."""
    try:
        wizard_main()
    except KeyboardInterrupt:
        print("\n\n👋 Até logo! Use com orgulho! 🦸\n")
        sys.exit(0)


if __name__ == "__main__":
    main()

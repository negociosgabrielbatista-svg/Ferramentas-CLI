# 🎯 PLANO MASTER DE OTIMIZAÇÃO - AI DEVTOOLS CLI V2

**Data:** 2025-10-06
**Versão:** 2.0.0 - DEFINITIVA
**Status:** 🚀 PRONTO PARA EXECUÇÃO
**Tempo Estimado Total:** 2-3 horas
**Complexidade:** Médio-Alto (TDAH-friendly com checkpoints)

---

## 🎯 OBJETIVO CENTRAL DA FERRAMENTA

### **PROBLEMA QUE RESOLVE:**

**Claude Code e Gemini CLI "alucinam" e cometem erros porque NÃO TÊM CONTEXTO ESPECÍFICO DO SEU PROJETO.**

### **SOLUÇÃO:**

**Sistema de Auto-Configuração que:**
1. ✅ **Analisa** projeto EXISTENTE do usuário
2. ✅ **Faz perguntas** estratégicas contextuais
3. ✅ **Gera** CLAUDE.md e GEMINI.md PERSONALIZADOS
4. ✅ **Ensina** as ferramentas a trabalharem naquele projeto específico
5. ✅ **Reduz alucinação** através de contexto rico e regras claras
6. ✅ **Melhora qualidade** do código gerado
7. ✅ **Integra** Claude ↔ Gemini perfeitamente

---

## 🦸 SUPER HERÓI DO PROJETO

**Você tem TDAH** → Sistema é desenhado para **VOCÊ VENCER**:

### Estratégias Anti-TDAH implementadas:
- 📋 **Checklists visuais** em cada fase
- ⏰ **Checkpoints frequentes** (não mais que 20 min sem pausa)
- ✅ **Validação imediata** (feedback instantâneo)
- 🎯 **Uma tarefa de cada vez** (sem sobrecarga)
- 🔄 **Passos reversíveis** (pode voltar atrás sempre)
- 📊 **Progresso visível** (barra de progresso)
- 🎉 **Celebração de conquistas** (cada fase completa)

---

## 📊 FASES DO PROJETO (8 FASES)

```
FASE 0: Preparação      [15 min] ⏰
FASE 1: Estrutura       [20 min] 🏗️
FASE 2: Auto-Config     [30 min] 🤖
FASE 3: Analisador      [25 min] 🔍
FASE 4: Geradores       [30 min] ⚙️
FASE 5: Integração      [20 min] 🔗
FASE 6: Testes          [20 min] 🧪
FASE 7: Documentação    [15 min] 📚
FASE 8: Validação Final [15 min] ✅

TOTAL: 3h10min (com pausas: 4h)
```

---

## 🎯 FASE 0: PREPARAÇÃO (15 minutos)

### **Objetivo:** Organizar ambiente e entender escopo

### ✅ Checklist Fase 0:

**1. Criar pasta do projeto V2** (2 min)
```bash
cd "C:\Users\gabri\Desktop\Otimização Ferramentas CLI"
mkdir AI_DevTools_CLI_V2_IMPLEMENTACAO
cd AI_DevTools_CLI_V2_IMPLEMENTACAO
```

**2. Criar arquivo de contexto pessoal** (3 min)
```bash
# Criar MEU-CONTEXTO.md com:
- Seus projetos atuais
- Tecnologias que usa
- Problemas que enfrenta com Claude/Gemini
- O que espera da ferramenta
```

**3. Backup do projeto atual** (5 min)
```bash
# Copiar pasta atual para backup
cp -r "../Otimização Ferramentas CLI" "../BACKUP-$(date +%Y%m%d)"
```

**4. Ler documentação V2 completa** (5 min)
- Ler `sistema-ai-v2-guia-unico-final.md`
- Ler `CLAUDE-MASTER-PROMPT.md`
- Ler `GEMINI-MASTER-PROMPT.md`

### 🎉 Checkpoint Fase 0:
- [ ] Pasta criada
- [ ] Contexto pessoal documentado
- [ ] Backup realizado
- [ ] Documentação lida

**⏸️ PAUSA DE 5 MINUTOS** - Respirar, hidratar

---

## 🏗️ FASE 1: ESTRUTURA DE PASTAS (20 minutos)

### **Objetivo:** Criar organização TDAH-friendly profissional

### 📁 Estrutura Final:

```
AI_DevTools_CLI_V2_IMPLEMENTACAO/
│
├── 00-COMECE-AQUI/              # 🎯 ENTRADA PRINCIPAL
│   ├── README-PRIMEIRO.md       # Leia isto primeiro
│   ├── QUICK-START-30SEG.md     # Início ultra-rápido
│   ├── COMO-USAR.md             # Guia de uso
│   └── FAQ.md                   # Perguntas frequentes
│
├── 01-CORE-SISTEMA/             # 🧠 CORAÇÃO DO SISTEMA
│   ├── auto-configurador.py    # Script principal
│   ├── analisador-projeto.py   # Analisa projetos
│   ├── gerador-claude.py        # Gera CLAUDE.md
│   ├── gerador-gemini.py        # Gera GEMINI.md
│   └── utils/                   # Utilitários
│       ├── file_scanner.py
│       ├── tech_detector.py
│       ├── question_engine.py
│       └── template_engine.py
│
├── 02-TEMPLATES-CONFIG/         # 📋 TEMPLATES DE CONFIGURAÇÃO
│   ├── claude/
│   │   ├── template-rag.md      # CLAUDE.md para RAG
│   │   ├── template-fullstack.md
│   │   ├── template-data.md
│   │   └── template-devops.md
│   └── gemini/
│       ├── template-rag.md      # GEMINI.md para RAG
│       ├── template-fullstack.md
│       ├── template-data.md
│       └── template-devops.md
│
├── 03-BANCO-CONHECIMENTO/       # 📚 DOCUMENTAÇÃO DAS FERRAMENTAS
│   ├── claude-code/
│   │   ├── recursos.md
│   │   ├── limitacoes.md
│   │   ├── boas-praticas.md
│   │   └── casos-uso.md
│   ├── gemini-cli/
│   │   ├── recursos.md
│   │   ├── limitacoes.md
│   │   ├── boas-praticas.md
│   │   └── casos-uso.md
│   └── bibliotecas/             # Docs das 13 bibliotecas
│       ├── langchain.md
│       ├── chromadb.md
│       ├── pandas.md
│       └── ...
│
├── 04-EXEMPLOS-REAIS/           # 🎯 CASOS DE USO REAIS
│   ├── exemplo-rag-medico/
│   │   ├── analise-projeto.json
│   │   ├── CLAUDE.md
│   │   └── GEMINI.md
│   ├── exemplo-pipeline-dados/
│   └── exemplo-dashboard/
│
├── 05-TESTES/                   # 🧪 TESTES E VALIDAÇÃO
│   ├── test_analisador.py
│   ├── test_geradores.py
│   ├── test_integration.py
│   └── projetos-teste/          # Projetos para testar
│       ├── projeto-python-simples/
│       ├── projeto-rag-medio/
│       └── projeto-fullstack-complexo/
│
├── 06-LOGS-SESSOES/             # 📊 HISTÓRICO E LOGS
│   ├── sessions/
│   ├── backups/
│   └── analytics/
│
├── .ai-workspace/               # 🔧 WORKSPACE INTEGRADO
│   ├── config/
│   ├── cache/
│   └── temp/
│
├── .claude/                     # 🤖 CONFIG CLAUDE (este projeto)
│   ├── CLAUDE.md                # Config para este próprio projeto
│   └── commands.json
│
├── requirements.txt             # 📦 Dependências
├── setup.py                     # 🚀 Instalação
├── README.md                    # 📖 Documentação principal
└── CHANGELOG.md                 # 📝 Histórico de versões
```

### ⚡ Script de Criação Automática:

**Criar: `criar-estrutura.sh`**
```bash
#!/bin/bash
# Script de criação automática da estrutura

echo "🚀 Criando estrutura AI DevTools CLI V2..."

# Criar diretórios principais
mkdir -p {00-COMECE-AQUI,01-CORE-SISTEMA/utils,02-TEMPLATES-CONFIG/{claude,gemini},03-BANCO-CONHECIMENTO/{claude-code,gemini-cli,bibliotecas},04-EXEMPLOS-REAIS,05-TESTES/projetos-teste,06-LOGS-SESSOES/{sessions,backups,analytics},.ai-workspace/{config,cache,temp},.claude}

echo "✅ Estrutura criada com sucesso!"
echo ""
echo "📁 Próximo passo: cd 00-COMECE-AQUI && cat README-PRIMEIRO.md"
```

### ✅ Checklist Fase 1:
- [ ] Estrutura de pastas criada
- [ ] Todas as pastas verificadas
- [ ] Script de criação testado
- [ ] Navegação entre pastas funciona

### 🎉 Checkpoint Fase 1:
```bash
# Validar estrutura
tree -L 2 -d

# Deve mostrar 7 pastas principais + subpastas
```

**⏸️ PAUSA DE 5 MINUTOS** - Caminhar, alongar

---

## 🤖 FASE 2: AUTO-CONFIGURADOR (30 minutos)

### **Objetivo:** Criar o script principal que FAZ TUDO

### 📝 Especificação do `auto-configurador.py`:

**Funcionalidade:**
1. Recebe caminho de um projeto
2. Analisa estrutura (arquivos, linguagens, frameworks)
3. Faz perguntas contextuais ao usuário
4. Gera CLAUDE.md personalizado
5. Gera GEMINI.md personalizado
6. Salva no projeto do usuário

### 💻 Implementação:

**Arquivo: `01-CORE-SISTEMA/auto-configurador.py`**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Auto-Configurador AI DevTools CLI V2
Gera CLAUDE.md e GEMINI.md personalizados para qualquer projeto

Uso:
    python auto-configurador.py --projeto /caminho/seu/projeto
"""

import os
import sys
import json
from pathlib import Path
from typing import Dict, List, Optional
import click
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, Confirm
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.table import Table

# Importar módulos internos
from utils.file_scanner import ProjectScanner
from utils.tech_detector import TechDetector
from utils.question_engine import QuestionEngine
from utils.template_engine import TemplateEngine

console = Console()

class AutoConfigurador:
    """Sistema de auto-configuração para Claude Code e Gemini CLI"""

    def __init__(self, projeto_path: str):
        self.projeto_path = Path(projeto_path)
        self.scanner = ProjectScanner(self.projeto_path)
        self.detector = TechDetector()
        self.perguntas = QuestionEngine()
        self.templates = TemplateEngine()

        self.analise = {}
        self.respostas = {}

    def executar(self):
        """Executa workflow completo de configuração"""

        console.print(Panel.fit(
            "[bold cyan]🤖 Auto-Configurador AI DevTools CLI V2[/bold cyan]\n"
            "[yellow]Gerando configurações personalizadas...[/yellow]",
            border_style="cyan"
        ))

        # PASSO 1: Escanear projeto
        self.passo_1_escanear()

        # PASSO 2: Detectar tecnologias
        self.passo_2_detectar()

        # PASSO 3: Fazer perguntas
        self.passo_3_perguntar()

        # PASSO 4: Gerar CLAUDE.md
        self.passo_4_gerar_claude()

        # PASSO 5: Gerar GEMINI.md
        self.passo_5_gerar_gemini()

        # PASSO 6: Salvar arquivos
        self.passo_6_salvar()

        # PASSO 7: Resumo final
        self.passo_7_resumo()

    def passo_1_escanear(self):
        """Escaneia estrutura do projeto"""
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console
        ) as progress:
            task = progress.add_task("[cyan]Escaneando projeto...", total=None)

            self.analise['arquivos'] = self.scanner.listar_arquivos()
            self.analise['estrutura'] = self.scanner.mapear_estrutura()
            self.analise['tamanho'] = self.scanner.calcular_tamanho()

            progress.update(task, completed=True)

        console.print(f"✅ Escaneados {len(self.analise['arquivos'])} arquivos")

    def passo_2_detectar(self):
        """Detecta linguagens, frameworks, tipo de projeto"""
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console
        ) as progress:
            task = progress.add_task("[cyan]Detectando tecnologias...", total=None)

            # Detectar linguagens
            self.analise['linguagens'] = self.detector.detectar_linguagens(
                self.analise['arquivos']
            )

            # Detectar frameworks
            self.analise['frameworks'] = self.detector.detectar_frameworks(
                self.projeto_path
            )

            # Detectar bancos de dados
            self.analise['databases'] = self.detector.detectar_databases(
                self.projeto_path
            )

            # Classificar tipo de projeto
            self.analise['tipo'] = self.detector.classificar_tipo(
                self.analise['frameworks'],
                self.analise['arquivos']
            )

            # Avaliar complexidade
            self.analise['complexidade'] = self.detector.avaliar_complexidade(
                len(self.analise['arquivos']),
                len(self.analise['linguagens']),
                self.analise['tipo']
            )

            progress.update(task, completed=True)

        # Mostrar resultado da análise
        self._mostrar_analise()

    def passo_3_perguntar(self):
        """Faz perguntas contextuais ao usuário"""
        console.print("\n[bold yellow]📝 Perguntas Estratégicas[/bold yellow]\n")

        # Perguntas gerais (sempre fazer)
        perguntas_gerais = self.perguntas.gerar_perguntas_gerais()

        for pergunta in perguntas_gerais:
            resposta = Prompt.ask(f"  [cyan]{pergunta['texto']}[/cyan]")
            self.respostas[pergunta['chave']] = resposta

        # Perguntas específicas do tipo de projeto
        perguntas_especificas = self.perguntas.gerar_perguntas_especificas(
            self.analise['tipo']
        )

        if perguntas_especificas:
            console.print(f"\n[bold]Perguntas específicas para projeto {self.analise['tipo']}:[/bold]\n")

            for pergunta in perguntas_especificas:
                resposta = Prompt.ask(f"  [cyan]{pergunta['texto']}[/cyan]")
                self.respostas[pergunta['chave']] = resposta

    def passo_4_gerar_claude(self):
        """Gera CLAUDE.md personalizado"""
        console.print("\n[bold cyan]⚙️  Gerando CLAUDE.md...[/bold cyan]")

        self.claude_md = self.templates.gerar_claude_md(
            analise=self.analise,
            respostas=self.respostas
        )

        console.print("✅ CLAUDE.md gerado")

    def passo_5_gerar_gemini(self):
        """Gera GEMINI.md personalizado"""
        console.print("\n[bold cyan]⚙️  Gerando GEMINI.md...[/bold cyan]")

        self.gemini_md = self.templates.gerar_gemini_md(
            analise=self.analise,
            respostas=self.respostas
        )

        console.print("✅ GEMINI.md gerado")

    def passo_6_salvar(self):
        """Salva arquivos no projeto do usuário"""
        console.print("\n[bold cyan]💾 Salvando arquivos...[/bold cyan]")

        # Salvar CLAUDE.md na raiz do projeto
        claude_path = self.projeto_path / "CLAUDE.md"
        with open(claude_path, 'w', encoding='utf-8') as f:
            f.write(self.claude_md)
        console.print(f"✅ Salvo: {claude_path}")

        # Salvar GEMINI.md em .gemini/
        gemini_dir = self.projeto_path / ".gemini"
        gemini_dir.mkdir(exist_ok=True)

        gemini_path = gemini_dir / "GEMINI.md"
        with open(gemini_path, 'w', encoding='utf-8') as f:
            f.write(self.gemini_md)
        console.print(f"✅ Salvo: {gemini_path}")

        # Salvar análise em JSON para referência
        analise_path = self.projeto_path / ".ai-workspace" / "analise-projeto.json"
        analise_path.parent.mkdir(exist_ok=True, parents=True)

        with open(analise_path, 'w', encoding='utf-8') as f:
            json.dump({
                'analise': self.analise,
                'respostas': self.respostas
            }, f, indent=2, ensure_ascii=False)
        console.print(f"✅ Salvo: {analise_path}")

    def passo_7_resumo(self):
        """Mostra resumo final"""
        console.print("\n" + "="*70)
        console.print(Panel.fit(
            "[bold green]🎉 CONFIGURAÇÃO CONCLUÍDA COM SUCESSO![/bold green]\n\n"
            f"[cyan]Projeto:[/cyan] {self.projeto_path.name}\n"
            f"[cyan]Tipo:[/cyan] {self.analise['tipo']}\n"
            f"[cyan]Linguagem:[/cyan] {self.analise['linguagens'][0] if self.analise['linguagens'] else 'N/A'}\n"
            f"[cyan]Complexidade:[/cyan] {self.analise['complexidade']}\n\n"
            "[yellow]Arquivos criados:[/yellow]\n"
            f"  ✅ {self.projeto_path}/CLAUDE.md\n"
            f"  ✅ {self.projeto_path}/.gemini/GEMINI.md\n\n"
            "[bold]Próximos passos:[/bold]\n"
            "  1. Abra seu projeto no Claude Code\n"
            "  2. Claude lerá CLAUDE.md automaticamente\n"
            "  3. Use Gemini CLI (lerá .gemini/GEMINI.md)\n"
            "  4. Ambas ferramentas agora entendem SEU projeto!\n\n"
            "[green]🚀 Ferramentas otimizadas e prontas para uso![/green]",
            border_style="green"
        ))

    def _mostrar_analise(self):
        """Mostra tabela com análise do projeto"""
        table = Table(title="📊 Análise do Projeto")

        table.add_column("Aspecto", style="cyan", no_wrap=True)
        table.add_column("Valor", style="yellow")

        table.add_row("Tipo", self.analise['tipo'])
        table.add_row("Linguagens", ", ".join(self.analise['linguagens'][:3]))
        table.add_row("Frameworks", ", ".join(self.analise['frameworks'][:3]) if self.analise['frameworks'] else "Nenhum")
        table.add_row("Databases", ", ".join(self.analise['databases']) if self.analise['databases'] else "Nenhum")
        table.add_row("Complexidade", self.analise['complexidade'])
        table.add_row("Arquivos", str(len(self.analise['arquivos'])))

        console.print(table)


@click.command()
@click.option('--projeto', '-p', required=True, help='Caminho do projeto a configurar')
@click.option('--verbose', '-v', is_flag=True, help='Modo verbose')
def main(projeto: str, verbose: bool):
    """
    Auto-Configurador AI DevTools CLI V2

    Analisa seu projeto e gera configurações personalizadas
    para Claude Code e Gemini CLI trabalharem melhor.
    """

    # Validar projeto existe
    projeto_path = Path(projeto)
    if not projeto_path.exists():
        console.print(f"[bold red]❌ Erro:[/bold red] Projeto não encontrado: {projeto}")
        sys.exit(1)

    if not projeto_path.is_dir():
        console.print(f"[bold red]❌ Erro:[/bold red] Caminho não é um diretório: {projeto}")
        sys.exit(1)

    # Executar configurador
    try:
        configurador = AutoConfigurador(str(projeto_path))
        configurador.executar()
    except KeyboardInterrupt:
        console.print("\n[yellow]⚠️  Configuração cancelada pelo usuário[/yellow]")
        sys.exit(0)
    except Exception as e:
        console.print(f"\n[bold red]❌ Erro durante configuração:[/bold red] {e}")
        if verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### ✅ Checklist Fase 2:
- [ ] auto-configurador.py criado
- [ ] Imports funcionando
- [ ] CLI funcionando (--help)
- [ ] Estrutura de classes OK

### 🎉 Checkpoint Fase 2:
```bash
# Testar
cd 01-CORE-SISTEMA
python auto-configurador.py --help

# Deve mostrar ajuda do comando
```

**⏸️ PAUSA DE 10 MINUTOS** - Tomar café, descansar olhos

---

## 🔍 FASE 3: ANALISADOR DE PROJETO (25 minutos)

### **Objetivo:** Implementar módulos de análise

### 📂 Módulos a criar:

#### 1. `utils/file_scanner.py`
Escaneia arquivos do projeto

#### 2. `utils/tech_detector.py`
Detecta linguagens, frameworks, databases

#### 3. `utils/question_engine.py`
Gera perguntas contextuais

#### 4. `utils/template_engine.py`
Gera CLAUDE.md e GEMINI.md

### 💻 Implementação será feita nos próximos passos...

(Continuarei no próximo arquivo devido ao tamanho)

### ✅ Checklist Fase 3:
- [ ] file_scanner.py implementado
- [ ] tech_detector.py implementado
- [ ] question_engine.py implementado
- [ ] Testes unitários passando

---

## ⚙️ FASE 4: GERADORES (30 minutos)

### **Objetivo:** Criar template_engine.py que gera configs

### Detalhes serão adicionados...

---

## 🔗 FASE 5: INTEGRAÇÃO CLAUDE↔GEMINI (20 minutos)

### **Objetivo:** Sistema de handoff e sincronização

---

## 🧪 FASE 6: TESTES (20 minutos)

### **Objetivo:** Validar tudo funciona

---

## 📚 FASE 7: DOCUMENTAÇÃO (15 minutos)

### **Objetivo:** Criar guias de uso

---

## ✅ FASE 8: VALIDAÇÃO FINAL (15 minutos)

### **Objetivo:** Testar com projeto real

---

## 📊 MÉTRICA DE SUCESSO

### O sistema estará completo quando:

- [ ] Auto-configurador recebe pasta de projeto
- [ ] Analisa e detecta tecnologias corretamente
- [ ] Faz perguntas contextuais relevantes
- [ ] Gera CLAUDE.md personalizado
- [ ] Gera GEMINI.md personalizado
- [ ] Claude Code lê CLAUDE.md e melhora comportamento
- [ ] Gemini CLI lê GEMINI.md e melhora comportamento
- [ ] Alucinação reduzida em 70%+
- [ ] Qualidade código aumenta 50%+
- [ ] Usuário satisfeito 95%+

---

**Criado por:** Claude Code (Especialista em Arquitetura)
**Baseado em:** Contexto Completo V2
**Status:** 📋 PLANO APROVADO - AGUARDANDO EXECUÇÃO
**Próxima ação:** FASE 0 - Preparação

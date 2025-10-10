# FEATURE: Auto-Documentation Generator

**Versão:** 1.0.0
**Data:** 2025-10-09
**Tipo:** Feature Specification
**Prioridade:** 🔴 ALTA (Essential for professional projects)
**Target:** V2.0 (ou V1.5)

---

## 🎯 VISÃO GERAL

### O Que É?

Feature que **gera automaticamente documentos essenciais de desenvolvimento** quando o usuário inicializa um projeto com o AI DevTools CLI.

### Por Que É Importante?

Esses documentos são **fundamentais para qualquer projeto profissional**, mas são:
- ❌ Trabalhosos para criar manualmente (4-6 horas)
- ❌ Frequentemente esquecidos
- ❌ Inconsistentes entre projetos
- ❌ Não padronizados

Com esta feature:
- ✅ **Criação automática** (< 1 minuto)
- ✅ **Sempre completos** (template garantido)
- ✅ **Padronizados** (mesma estrutura)
- ✅ **Personalizados** (baseado no projeto)

---

## 📋 DOCUMENTOS GERADOS

### 1. ROADMAP.md
**Propósito:** Visão geral e planejamento de longo prazo

**Conteúdo:**
- Visão do projeto
- Fases de desenvolvimento
- Timeline e milestones
- Features planejadas
- Critérios de sucesso

**Template:** Baseado em tipo de projeto (RAG, Full-Stack, Data Pipeline)

---

### 2. MAPA-EXECUCAO.md
**Propósito:** Checklist executável fase por fase

**Conteúdo:**
- Checklist por fase
- Comandos copy/paste
- Critérios de validação
- Estimativas de esforço
- Delegação de tarefas

**Template:** Dinâmico baseado no roadmap

---

### 3. GIT-WORKFLOW.md
**Propósito:** Padrões de Git e workflow

**Conteúdo:**
- Branch strategy (GitFlow ou GitHub Flow)
- Commit conventions (Conventional Commits)
- PR process
- Release process
- Merge rules

**Template:** GitFlow para projetos complexos, GitHub Flow para simples

---

### 4. .github/PULL_REQUEST_TEMPLATE.md
**Propósito:** Template de Pull Request padronizado

**Conteúdo:**
- Descrição do PR
- Checklist de testing
- Checklist de documentação
- Performance metrics
- Security validation

**Template:** Enterprise-grade completo

---

### 5. RELATORIO-EXECUTIVO.md (Opcional)
**Propósito:** Sumário executivo do planejamento

**Conteúdo:**
- Sumário do projeto
- Arquitetura
- Delegação
- Métricas de sucesso
- Próximos passos

**Template:** Gerado após análise completa

---

### 6. plans/SIDEBAR-NAVEGACAO.md
**Propósito:** Sistema de navegação do projeto

**Conteúdo:**
- Estrutura de diretórios
- Links rápidos
- Navegação por módulo
- Quick reference

**Template:** Baseado na estrutura detectada

---

### 7. CONTRIBUTING.md (Opcional)
**Propósito:** Guia para contribuidores

**Conteúdo:**
- Como contribuir
- Setup de ambiente
- Padrões de código
- Processo de PR

**Template:** Padrão open-source

---

## 🚀 USO

### Modo 1: Inicialização Completa (Novo)
```bash
# Criar projeto do zero com todos os docs
ai-config --init ./meu-novo-projeto

# Output:
# ✅ Criando estrutura de diretórios...
# ✅ Gerando documentação essencial...
#    - ROADMAP.md
#    - MAPA-EXECUCAO.md
#    - GIT-WORKFLOW.md
#    - .github/PULL_REQUEST_TEMPLATE.md
#    - plans/SIDEBAR-NAVEGACAO.md
# ✅ Gerando CLAUDE.md...
# ✅ Gerando GEMINI.md...
# ✅ Projeto inicializado em 45 segundos!
```

---

### Modo 2: Adicionar a Projeto Existente
```bash
# Adicionar docs a projeto existente
ai-config --add-docs ./projeto-existente

# Output:
# ✅ Analisando projeto...
# ✅ Gerando documentação essencial...
#    - ROADMAP.md (novo)
#    - MAPA-EXECUCAO.md (novo)
#    - GIT-WORKFLOW.md (novo)
# ⚠️  CLAUDE.md já existe (pulado)
# ⚠️  GEMINI.md já existe (pulado)
# ✅ Documentação adicionada!
```

---

### Modo 3: Regenerar Docs Específicos
```bash
# Regenerar apenas ROADMAP
ai-config --regen roadmap ./meu-projeto

# Regenerar múltiplos docs
ai-config --regen roadmap,mapa,git-workflow ./meu-projeto

# Regenerar todos
ai-config --regen all ./meu-projeto
```

---

### Modo 4: Personalização Interativa
```bash
# Modo interativo para customização
ai-config --init ./meu-projeto --interactive

# Perguntas:
# ? Tipo de projeto: [RAG System]
# ? Git workflow: [GitFlow / GitHub Flow] → GitFlow
# ? Gerar CONTRIBUTING.md? [Y/n] → Y
# ? Incluir CI/CD examples? [Y/n] → Y
# ? Número de fases esperadas: [6]
# ? Equipe estimada: [5 devs]
#
# ✅ Gerando documentação personalizada...
```

---

## 🏗️ ARQUITETURA

### Novo Módulo: `src/core/gerador_docs.py`

```python
"""
Gerador de Documentação Automática
Gera documentos essenciais de desenvolvimento.
"""

from typing import Dict, List, Optional
from pathlib import Path
from pydantic import BaseModel

class DocConfig(BaseModel):
    """Configuração para geração de documentos."""
    project_type: str  # "rag-system", "full-stack", etc
    project_name: str
    git_workflow: str  # "gitflow", "github-flow"
    num_phases: int = 6
    team_size: int = 5
    include_contributing: bool = False
    include_ci_examples: bool = False


class GeradorDocs:
    """Gerador de documentação automática."""

    def __init__(self, config: DocConfig):
        self.config = config
        self.templates_path = Path("templates/docs")

    def gerar_roadmap(self, output_path: Path) -> None:
        """Gera ROADMAP.md personalizado."""
        template = self._load_template("roadmap.md.jinja2")

        context = {
            "project_name": self.config.project_name,
            "project_type": self.config.project_type,
            "phases": self._generate_phases(),
            "timeline": self._generate_timeline(),
            "features": self._generate_features(),
        }

        rendered = template.render(context)
        output_path.write_text(rendered)

    def gerar_mapa_execucao(self, output_path: Path) -> None:
        """Gera MAPA-EXECUCAO.md com checklists."""
        template = self._load_template("mapa-execucao.md.jinja2")

        context = {
            "project_name": self.config.project_name,
            "phases": self._generate_phases_with_checklists(),
            "commands": self._generate_commands(),
        }

        rendered = template.render(context)
        output_path.write_text(rendered)

    def gerar_git_workflow(self, output_path: Path) -> None:
        """Gera GIT-WORKFLOW.md."""
        if self.config.git_workflow == "gitflow":
            template = self._load_template("git-workflow-gitflow.md.jinja2")
        else:
            template = self._load_template("git-workflow-github.md.jinja2")

        context = {
            "project_name": self.config.project_name,
            "team_size": self.config.team_size,
        }

        rendered = template.render(context)
        output_path.write_text(rendered)

    def gerar_pr_template(self, output_path: Path) -> None:
        """Gera .github/PULL_REQUEST_TEMPLATE.md."""
        template = self._load_template("pr-template.md.jinja2")

        context = {
            "project_name": self.config.project_name,
        }

        rendered = template.render(context)
        output_path.write_text(rendered)

    def gerar_sidebar(self, output_path: Path, project_structure: Dict) -> None:
        """Gera plans/SIDEBAR-NAVEGACAO.md."""
        template = self._load_template("sidebar.md.jinja2")

        context = {
            "project_name": self.config.project_name,
            "structure": project_structure,
            "modules": self._detect_modules(project_structure),
        }

        rendered = template.render(context)
        output_path.write_text(rendered)

    def gerar_relatorio_executivo(self, output_path: Path) -> None:
        """Gera RELATORIO-EXECUTIVO.md."""
        template = self._load_template("relatorio-executivo.md.jinja2")

        context = {
            "project_name": self.config.project_name,
            "summary": self._generate_summary(),
            "architecture": self._generate_architecture(),
            "delegation": self._generate_delegation(),
        }

        rendered = template.render(context)
        output_path.write_text(rendered)

    def gerar_todos(self, project_path: Path) -> List[str]:
        """Gera todos os documentos."""
        generated = []

        # ROADMAP
        self.gerar_roadmap(project_path / "ROADMAP.md")
        generated.append("ROADMAP.md")

        # MAPA-EXECUCAO
        self.gerar_mapa_execucao(project_path / "MAPA-EXECUCAO.md")
        generated.append("MAPA-EXECUCAO.md")

        # GIT-WORKFLOW
        self.gerar_git_workflow(project_path / "GIT-WORKFLOW.md")
        generated.append("GIT-WORKFLOW.md")

        # PR Template
        pr_path = project_path / ".github" / "PULL_REQUEST_TEMPLATE.md"
        pr_path.parent.mkdir(exist_ok=True)
        self.gerar_pr_template(pr_path)
        generated.append(".github/PULL_REQUEST_TEMPLATE.md")

        # SIDEBAR
        sidebar_path = project_path / "plans" / "SIDEBAR-NAVEGACAO.md"
        sidebar_path.parent.mkdir(exist_ok=True)
        project_structure = self._analyze_structure(project_path)
        self.gerar_sidebar(sidebar_path, project_structure)
        generated.append("plans/SIDEBAR-NAVEGACAO.md")

        # RELATORIO (opcional)
        self.gerar_relatorio_executivo(project_path / "RELATORIO-EXECUTIVO.md")
        generated.append("RELATORIO-EXECUTIVO.md")

        return generated

    # Helper methods
    def _load_template(self, name: str):
        """Carrega template Jinja2."""
        # Implementação
        pass

    def _generate_phases(self) -> List[Dict]:
        """Gera fases baseado no tipo de projeto."""
        # Implementação baseada em project_type
        pass

    def _generate_timeline(self) -> Dict:
        """Gera timeline baseado em número de fases."""
        pass

    # ... mais métodos helper
```

---

### Templates Jinja2

**Estrutura:**
```
templates/docs/
├── roadmap.md.jinja2
├── mapa-execucao.md.jinja2
├── git-workflow-gitflow.md.jinja2
├── git-workflow-github.md.jinja2
├── pr-template.md.jinja2
├── sidebar.md.jinja2
├── relatorio-executivo.md.jinja2
└── contributing.md.jinja2
```

**Exemplo: roadmap.md.jinja2**
```jinja2
# ROADMAP - {{ project_name }}

**Tipo:** {{ project_type }}
**Versão:** 1.0.0
**Data:** {{ current_date }}

---

## 🎯 VISÃO GERAL

### O Que É?

[Descrição automática baseado no tipo de projeto]

{% if project_type == "rag-system" %}
Sistema RAG (Retrieval-Augmented Generation) para...
{% elif project_type == "full-stack" %}
Aplicação Full-Stack com...
{% endif %}

---

## 📊 FASES DE DESENVOLVIMENTO

{% for phase in phases %}
### FASE {{ phase.number }}: {{ phase.name }}
**Duração:** {{ phase.duration }}
**Esforço:** {{ phase.effort }}h

#### Objetivo:
{{ phase.objective }}

#### Entregáveis:
{% for deliverable in phase.deliverables %}
- {{ deliverable }}
{% endfor %}

---
{% endfor %}

## 🎯 TIMELINE

{{ timeline_chart }}

---

## 📈 MÉTRICAS DE SUCESSO

| Métrica | Target | Status |
|---------|--------|--------|
{% for metric in success_metrics %}
| {{ metric.name }} | {{ metric.target }} | ⏳ Pendente |
{% endfor %}

---

**Gerado automaticamente por:** AI DevTools CLI v2.0
**Data:** {{ current_date }}
```

---

## 🔧 INTEGRAÇÃO NO CLI

### Atualizar `auto_configurador.py`

```python
# Adicionar flag --init
@click.command()
@click.argument("project_path", type=click.Path())
@click.option("--yes", is_flag=True, help="Modo não-interativo")
@click.option("--init", is_flag=True, help="Inicializar projeto com docs essenciais")
@click.option("--add-docs", is_flag=True, help="Adicionar docs a projeto existente")
@click.option("--regen", help="Regenerar docs específicos (ex: roadmap,mapa)")
@click.option("--interactive", is_flag=True, help="Modo interativo para personalização")
def main(project_path, yes, init, add_docs, regen, interactive):
    """AI DevTools CLI - Auto-configurador."""

    # Novo: Inicialização completa
    if init:
        console.print("[bold green]🚀 Inicializando projeto com documentação...[/]")

        # Criar estrutura
        criar_estrutura_projeto(project_path)

        # Analisar (mesmo se vazio)
        analise = analisador.analisar(project_path)

        # Configurar gerador de docs
        if interactive:
            config = coletar_config_interativa(analise)
        else:
            config = gerar_config_automatica(analise)

        # Gerar todos os docs
        gerador = GeradorDocs(config)
        docs_gerados = gerador.gerar_todos(project_path)

        # Gerar CLAUDE.md e GEMINI.md também
        gerar_configs(project_path, analise)

        console.print(f"[bold green]✅ Projeto inicializado com {len(docs_gerados)} documentos![/]")
        for doc in docs_gerados:
            console.print(f"   - {doc}")

        return

    # Novo: Adicionar docs a projeto existente
    if add_docs:
        console.print("[bold blue]📝 Adicionando documentação ao projeto...[/]")

        analise = analisador.analisar(project_path)
        config = gerar_config_automatica(analise)
        gerador = GeradorDocs(config)

        # Gerar apenas docs que não existem
        docs_gerados = gerador.gerar_faltantes(project_path)

        console.print(f"[bold green]✅ {len(docs_gerados)} documentos adicionados![/]")
        return

    # Novo: Regenerar docs específicos
    if regen:
        console.print(f"[bold yellow]🔄 Regenerando: {regen}...[/]")

        analise = analisador.analisar(project_path)
        config = gerar_config_automatica(analise)
        gerador = GeradorDocs(config)

        docs_list = regen.split(",") if regen != "all" else ["all"]
        gerador.regenerar(project_path, docs_list)

        console.print("[bold green]✅ Documentos regenerados![/]")
        return

    # Fluxo normal (existente)
    # ...
```

---

## 📊 TEMPLATES POR TIPO DE PROJETO

### RAG System
- **Fases:** Setup → Data Ingestion → Vector Store → RAG Pipeline → API → Testing
- **Docs específicos:** Data schema, Vector DB config
- **Timeline:** 6-8 semanas

### Full-Stack
- **Fases:** Setup → Backend → Frontend → Integration → Deploy → Testing
- **Docs específicos:** API docs, Component tree
- **Timeline:** 8-10 semanas

### Data Pipeline
- **Fases:** Setup → ETL → Transform → Load → Monitoring → Testing
- **Docs específicos:** Data flow, Airflow DAGs
- **Timeline:** 6-8 semanas

### Geral (Default)
- **Fases:** Setup → Core → Features → Testing → Docs → Deploy
- **Docs específicos:** Architecture diagram
- **Timeline:** 4-6 semanas

---

## 🎯 CRITÉRIOS DE ACEITAÇÃO

### Funcional:
- [ ] CLI `ai-config --init` cria projeto com docs
- [ ] CLI `ai-config --add-docs` adiciona docs a projeto existente
- [ ] CLI `ai-config --regen` regenera docs específicos
- [ ] Modo interativo funciona (`--interactive`)
- [ ] Templates Jinja2 renderizam corretamente
- [ ] Docs são personalizados por tipo de projeto

### Qualidade:
- [ ] Docs gerados são profissionais (review manual)
- [ ] Templates cobrem 4 tipos de projeto
- [ ] Markdown válido (linter passa)
- [ ] Links internos funcionam
- [ ] Tempo de geração < 10s

### UX:
- [ ] Output CLI claro e informativo
- [ ] Progress indicators durante geração
- [ ] Erros bem tratados
- [ ] Docs fáceis de ler e navegar

---

## 📅 TIMELINE DE IMPLEMENTAÇÃO

### Semana 1 (40h) - Backend Developer
- [ ] Criar `src/core/gerador_docs.py`
- [ ] Implementar `GeradorDocs` class
- [ ] Criar templates Jinja2 (6 templates)
- [ ] Integrar com `auto_configurador.py`
- [ ] Testes unitários

### Semana 2 (20h) - Technical Writer + QA
- [ ] Revisar templates (qualidade)
- [ ] Adicionar exemplos
- [ ] Testes E2E
- [ ] Documentação da feature

**Total:** 60 horas

---

## 🚀 RELEASES

### V1.5 (Minimal)
- Gerar apenas ROADMAP.md e GIT-WORKFLOW.md
- Template básico
- Sem modo interativo

### V2.0 (Complete)
- Todos os 6 documentos
- Templates por tipo de projeto
- Modo interativo
- Regeneração seletiva

---

## 💡 BENEFÍCIOS

### Para Usuários:
- ✅ **Economia de 4-6 horas** (setup manual de docs)
- ✅ **Docs sempre completos** (não esquece nada)
- ✅ **Padronização** (mesma estrutura)
- ✅ **Profissionalismo** (pronto para produção)

### Para o Produto:
- ✅ **Diferencial competitivo** (nenhum CLI faz isso)
- ✅ **Valor agregado** (além de CLAUDE.md/GEMINI.md)
- ✅ **Adoção maior** (projeto completo, não só configs)
- ✅ **Referências** (usuários compartilham projetos bem documentados)

---

## 📚 REFERÊNCIAS

- [Conventional Commits](https://www.conventionalcommits.org/)
- [GitFlow](https://nvie.com/posts/a-successful-git-branching-model/)
- [PR Best Practices](https://github.blog/2015-01-21-how-to-write-the-perfect-pull-request/)
- [Technical Writing Best Practices](https://developers.google.com/tech-writing)

---

**Criado por:** Claude Code (Elite System Architect)
**Data:** 2025-10-09
**Versão:** 1.0.0
**Prioridade:** 🔴 ALTA

**Próximo Passo:** Adicionar ao ROADMAP-V2-PROFESSIONAL.md como Feature prioritária

---

🎯 **ESTA FEATURE TRANSFORMA O AI DevTools CLI EM UMA FERRAMENTA COMPLETA DE SETUP DE PROJETOS PROFISSIONAIS!**

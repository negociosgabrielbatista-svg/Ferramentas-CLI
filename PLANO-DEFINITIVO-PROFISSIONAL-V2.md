# PLANO DEFINITIVO PROFISSIONAL - AI DevTools CLI V2

**Data:** 2025-10-07
**Objetivo:** Sistema Auto-Configurador para Claude Code e Gemini CLI com DIS integrado
**Status:** PLANO MASTER FINAL
**Nivel:** PROFISSIONAL - PRIZE-WORTHY

---

## VISAO GERAL EXECUTIVA

### O QUE E ESTE SISTEMA

Sistema inteligente que:
1. **ANALISA** projetos existentes do usuario (linguagens, frameworks, arquitetura)
2. **QUESTIONA** estrategicamente sobre objetivos e requisitos
3. **GERA** CLAUDE.md e GEMINI.md personalizados e otimizados
4. **REDUZ** alucinacao em 70%+ e melhora qualidade em 80%+
5. **APRENDE** com cada projeto configurado (memoria persistente)

### DIS - DOCUMENTATION INTELLIGENCE SYSTEM

**JA TEMOS PRONTO:**
- SQLite database com 2,656 documentos
- 17 bibliotecas indexadas (37.32 MB)
- 4 camadas: Ingest -> Process -> Intelligence -> Export
- 32 docs/segundo processamento
- Semantic search com ChromaDB

**COMO USAR NO PROJETO:**
- Consultar contexto em cada fase do desenvolvimento
- Referenciar best practices das 17 bibliotecas
- Gerar codigo baseado em exemplos reais
- Validar arquitetura contra padroes conhecidos

---

## ESTRUTURA DE PASTAS - PROFISSIONAL E DIDATICA

### ORGANIZACAO FINAL

```
AI_DevTools_CLI_V2_FINAL/
│
├── 00-DESENVOLVIMENTO/                    # CODIGO EM DESENVOLVIMENTO
│   ├── core/
│   │   ├── auto_configurador.py          # Sistema principal
│   │   ├── analisador_projeto.py         # Analise de projetos
│   │   ├── gerador_claude.py             # Gera CLAUDE.md
│   │   └── gerador_gemini.py             # Gera GEMINI.md
│   ├── banco_conhecimento/
│   │   ├── dis_integration.py            # Integracao com DIS
│   │   ├── query_engine.py               # Motor de busca
│   │   └── context_builder.py            # Construtor de contexto
│   ├── memoria/
│   │   ├── projects_db.py                # Database de projetos
│   │   ├── learning_engine.py            # Aprendizado
│   │   └── pattern_tracker.py            # Rastreamento de padroes
│   └── integracao/
│       ├── claude_integration.py         # Integracao Claude Code
│       ├── gemini_integration.py         # Integracao Gemini CLI
│       └── handoff_manager.py            # Gerenciador de handoffs
│
├── 01-CONTEXTOS/                          # CONTEXTOS E CONFIGURACOES
│   ├── master/
│   │   ├── CLAUDE-MASTER-PROMPT.md       # DNA comportamental Claude
│   │   ├── GEMINI-MASTER-PROMPT.md       # DNA comportamental Gemini
│   │   └── INTEGRATION-PROTOCOL.md       # Protocolo de integracao
│   ├── templates/
│   │   ├── claude/
│   │   │   ├── base-template.md
│   │   │   ├── rag-system.md
│   │   │   ├── data-pipeline.md
│   │   │   └── full-stack.md
│   │   └── gemini/
│   │       ├── base-template.md
│   │       ├── analysis-template.md
│   │       └── optimization-template.md
│   └── exemplos/
│       ├── exemplo-01-rag-medico/
│       ├── exemplo-02-dashboard-analytics/
│       └── exemplo-03-api-microservices/
│
├── 02-EVOLUCAO/                           # TRACKING DE EVOLUCAO
│   ├── sessions/                          # Logs de sessoes
│   │   ├── 2025-10-07_14-30_claude.md
│   │   └── 2025-10-07_15-45_gemini.md
│   ├── handoffs/                          # Comunicacao Claude<->Gemini
│   │   ├── to_claude_*.md
│   │   └── to_gemini_*.md
│   ├── evolution/                         # Melhorias automaticas
│   │   ├── suggestions/
│   │   └── applied/
│   └── backups/                           # Backups automaticos
│       └── 2025-10-07_14-00/
│
├── 03-PRODUTO/                            # PRODUTO COMERCIAL
│   ├── marketing/
│   │   ├── website/
│   │   ├── docs/
│   │   └── content/
│   ├── analytics/
│   │   ├── dashboards/
│   │   └── metrics/
│   └── deployment/
│       ├── docker/
│       ├── kubernetes/
│       └── ci-cd/
│
├── 04-DOCUMENTACAO/                       # DOCUMENTACAO COMPLETA
│   ├── guias/
│   │   ├── GUIA-INICIO-RAPIDO.md
│   │   ├── GUIA-INSTALACAO.md
│   │   ├── GUIA-USO-DIS.md
│   │   └── GUIA-INTEGRACAO-GEMINI.md
│   ├── arquitetura/
│   │   ├── ARQUITETURA-SISTEMA.md
│   │   ├── ARQUITETURA-DIS.md
│   │   └── FLUXOS-PROCESSOS.md
│   └── api/
│       ├── API-AUTO-CONFIGURADOR.md
│       └── API-DIS.md
│
├── 05-TESTES/                             # TESTES E VALIDACAO
│   ├── unit/                              # Testes unitarios
│   │   ├── test_auto_configurador.py
│   │   ├── test_analisador.py
│   │   └── test_geradores.py
│   ├── integration/                       # Testes de integracao
│   │   ├── test_dis_integration.py
│   │   ├── test_claude_gemini.py
│   │   └── test_memoria.py
│   ├── e2e/                               # Testes end-to-end
│   │   ├── test_workflow_completo.py
│   │   └── test_casos_reais.py
│   └── windows/                           # Testes Windows especificos
│       └── test_encoding.py
│
├── 06-BANCO-DADOS/                        # DATABASES
│   ├── dis/                               # DIS Database (JA EXISTE)
│   │   ├── documentation.db              # 37.32 MB - 2656 docs
│   │   └── embeddings/                   # ChromaDB vectors
│   ├── projetos/
│   │   └── projects.db                   # Projetos configurados
│   └── conhecimento/
│       └── knowledge.db                  # Padroes aprendidos
│
├── .claude/                               # CLONADO DO PROJETO ORIGINAL
│   ├── commands.json
│   ├── prompts.json
│   └── settings.local.json
│
├── .ai-workspace/                         # CLONADO E EXPANDIDO
│   ├── INTEGRATION-PROTOCOL.md
│   ├── SESSION-TEMPLATE.md
│   ├── sessions/
│   ├── handoffs/
│   ├── evolution/
│   └── backups/
│
├── CLAUDE.md                              # MASTER CONFIG (AUTO-ATUALIZADO)
├── GEMINI.md                              # GEMINI CONFIG (AUTO-ATUALIZADO)
├── .clauderc                              # CLONADO E ADAPTADO
├── requirements.txt                       # EXPANDIDO (30+ deps)
├── setup.py                               # Instalacao
└── README.md                              # Documentacao principal

```

---

## FASES DE IMPLEMENTACAO - 16 ETAPAS DETALHADAS

### GRUPO A: FUNDACAO (Semana 1-2)

#### FASE 0: PREPARACAO E SETUP (30 minutos)

**Objetivo:** Criar estrutura base e clonar arquivos existentes

**Tarefas:**

1. **Criar estrutura de pastas** (10 min)
```bash
cd "C:\Users\gabri\Desktop\Otimizacao Ferramentas CLI"
mkdir AI_DevTools_CLI_V2_FINAL
cd AI_DevTools_CLI_V2_FINAL

# Criar estrutura completa
mkdir 00-DESENVOLVIMENTO 01-CONTEXTOS 02-EVOLUCAO 03-PRODUTO 04-DOCUMENTACAO 05-TESTES 06-BANCO-DADOS

# Subdiretorios DESENVOLVIMENTO
mkdir 00-DESENVOLVIMENTO\core 00-DESENVOLVIMENTO\banco_conhecimento 00-DESENVOLVIMENTO\memoria 00-DESENVOLVIMENTO\integracao

# Subdiretorios CONTEXTOS
mkdir 01-CONTEXTOS\master 01-CONTEXTOS\templates 01-CONTEXTOS\exemplos
mkdir 01-CONTEXTOS\templates\claude 01-CONTEXTOS\templates\gemini

# Subdiretorios EVOLUCAO
mkdir 02-EVOLUCAO\sessions 02-EVOLUCAO\handoffs 02-EVOLUCAO\evolution 02-EVOLUCAO\backups

# Subdiretorios PRODUTO
mkdir 03-PRODUTO\marketing 03-PRODUTO\analytics 03-PRODUTO\deployment

# Subdiretorios DOCUMENTACAO
mkdir 04-DOCUMENTACAO\guias 04-DOCUMENTACAO\arquitetura 04-DOCUMENTACAO\api

# Subdiretorios TESTES
mkdir 05-TESTES\unit 05-TESTES\integration 05-TESTES\e2e 05-TESTES\windows

# Subdiretorios BANCO-DADOS
mkdir 06-BANCO-DADOS\dis 06-BANCO-DADOS\projetos 06-BANCO-DADOS\conhecimento
```

2. **Clonar arquivos existentes** (10 min)
```bash
# .clauderc
copy "..\clauderc" ".\.clauderc"

# .ai-workspace (todo)
xcopy /E /I /Y "..\.ai-workspace" "02-EVOLUCAO"

# .claude
xcopy /E /I /Y "..\.claude" ".\.claude"

# requirements.txt (base)
copy "..\scripts\requirements.txt" ".\requirements-base.txt"
```

3. **Copiar DIS Database** (10 min)
```bash
# Copiar DIS completo
xcopy /E /I /Y "..\AI_DevTools_CLI_V2\Contexto_Completo\data_intelligence_subsystem" "06-BANCO-DADOS\dis"
```

**DIS Integration - Como Usar:**
- DIS ja tem 2,656 documentos indexados
- Usar `dis_main.py context <phase>` para obter contexto relevante
- Consultar antes de implementar cada modulo

**Validacao:**
- [ ] Estrutura de pastas criada
- [ ] Arquivos clonados
- [ ] DIS copiado e funcional

---

#### FASE 1: AUTO-CONFIGURADOR CORE (4 horas)

**Objetivo:** Implementar sistema principal de auto-configuracao

**Arquivos a criar:**
- `00-DESENVOLVIMENTO/core/auto_configurador.py`
- `00-DESENVOLVIMENTO/core/analisador_projeto.py`
- `00-DESENVOLVIMENTO/core/gerador_claude.py`
- `00-DESENVOLVIMENTO/core/gerador_gemini.py`

**Tarefas:**

1. **Criar analisador_projeto.py** (1 hora)

**DIS Query ANTES de implementar:**
```bash
cd 06-BANCO-DADOS\dis
python dis_main.py context "projeto analysis file structure detection"
```

**Funcionalidades:**
```python
# -*- coding: utf-8 -*-
"""
Analisador de Projetos - Detecta stack tecnologico automaticamente
"""
import os
from pathlib import Path
from typing import Dict, List, Optional
import json

class AnalisadorProjeto:
    """Analisa projeto existente e detecta tecnologias"""

    def __init__(self, projeto_path: str):
        self.path = Path(projeto_path)
        self.stack_detectado = {
            "linguagens": [],
            "frameworks": [],
            "databases": [],
            "tipo_projeto": None,
            "complexidade": None
        }

    def analisar(self) -> Dict:
        """Executa analise completa"""
        self._detectar_linguagens()
        self._detectar_frameworks()
        self._detectar_databases()
        self._classificar_tipo()
        self._avaliar_complexidade()
        return self.stack_detectado

    def _detectar_linguagens(self):
        """Detecta linguagens por extensao de arquivos"""
        extensoes = {
            ".py": "Python",
            ".js": "JavaScript",
            ".ts": "TypeScript",
            ".go": "Go",
            ".rs": "Rust",
            ".java": "Java",
            ".cpp": "C++",
            ".cs": "C#"
        }

        encontradas = set()
        for arquivo in self.path.rglob("*"):
            if arquivo.suffix in extensoes:
                encontradas.add(extensoes[arquivo.suffix])

        self.stack_detectado["linguagens"] = list(encontradas)

    def _detectar_frameworks(self):
        """Detecta frameworks por arquivos de configuracao"""
        frameworks_map = {
            "package.json": self._detectar_framework_js,
            "requirements.txt": self._detectar_framework_python,
            "go.mod": lambda: ["Go Module"],
            "Cargo.toml": lambda: ["Rust Cargo"],
            "pom.xml": lambda: ["Maven"],
            "build.gradle": lambda: ["Gradle"]
        }

        encontrados = []
        for config_file, detector in frameworks_map.items():
            if (self.path / config_file).exists():
                encontrados.extend(detector())

        self.stack_detectado["frameworks"] = encontrados

    def _detectar_framework_python(self) -> List[str]:
        """Detecta frameworks Python por requirements.txt"""
        req_file = self.path / "requirements.txt"
        if not req_file.exists():
            return []

        content = req_file.read_text(encoding='utf-8')
        frameworks = []

        if "fastapi" in content.lower():
            frameworks.append("FastAPI")
        if "django" in content.lower():
            frameworks.append("Django")
        if "flask" in content.lower():
            frameworks.append("Flask")
        if "streamlit" in content.lower():
            frameworks.append("Streamlit")
        if "langchain" in content.lower():
            frameworks.append("LangChain")

        return frameworks

    def _detectar_framework_js(self) -> List[str]:
        """Detecta frameworks JavaScript por package.json"""
        pkg_file = self.path / "package.json"
        if not pkg_file.exists():
            return []

        try:
            pkg = json.loads(pkg_file.read_text(encoding='utf-8'))
            deps = {**pkg.get("dependencies", {}), **pkg.get("devDependencies", {})}

            frameworks = []
            if "react" in deps:
                frameworks.append("React")
            if "next" in deps:
                frameworks.append("Next.js")
            if "vue" in deps:
                frameworks.append("Vue")
            if "angular" in deps:
                frameworks.append("Angular")
            if "express" in deps:
                frameworks.append("Express")

            return frameworks
        except:
            return []

    def _detectar_databases(self):
        """Detecta databases por configuracao ou codigo"""
        databases = []

        # Buscar em configs
        configs = ["config.py", "settings.py", ".env", "docker-compose.yml"]
        for config in configs:
            config_path = self.path / config
            if config_path.exists():
                content = config_path.read_text(encoding='utf-8', errors='ignore').lower()

                if "postgresql" in content or "postgres" in content:
                    databases.append("PostgreSQL")
                if "mongodb" in content or "mongo" in content:
                    databases.append("MongoDB")
                if "redis" in content:
                    databases.append("Redis")
                if "chromadb" in content or "chroma" in content:
                    databases.append("ChromaDB")
                if "sqlite" in content:
                    databases.append("SQLite")

        self.stack_detectado["databases"] = list(set(databases))

    def _classificar_tipo(self):
        """Classifica tipo de projeto"""
        frameworks = self.stack_detectado["frameworks"]
        databases = self.stack_detectado["databases"]

        # RAG System
        if "LangChain" in frameworks and "ChromaDB" in databases:
            self.stack_detectado["tipo_projeto"] = "RAG System"
        # Full-Stack
        elif ("React" in frameworks or "Vue" in frameworks) and \
             ("FastAPI" in frameworks or "Express" in frameworks):
            self.stack_detectado["tipo_projeto"] = "Full-Stack"
        # Data Pipeline
        elif "PostgreSQL" in databases and "Python" in self.stack_detectado["linguagens"]:
            self.stack_detectado["tipo_projeto"] = "Data Pipeline"
        # Dashboard
        elif "Streamlit" in frameworks:
            self.stack_detectado["tipo_projeto"] = "Dashboard"
        else:
            self.stack_detectado["tipo_projeto"] = "Geral"

    def _avaliar_complexidade(self):
        """Avalia complexidade do projeto"""
        # Contar arquivos
        arquivos = list(self.path.rglob("*.*"))
        num_arquivos = len([f for f in arquivos if f.is_file()])

        # Contar linguagens
        num_linguagens = len(self.stack_detectado["linguagens"])

        # Contar frameworks
        num_frameworks = len(self.stack_detectado["frameworks"])

        # Classificar
        if num_arquivos <= 5 and num_linguagens <= 1:
            self.stack_detectado["complexidade"] = "Simples"
        elif num_arquivos <= 20 and num_linguagens <= 2 and num_frameworks <= 1:
            self.stack_detectado["complexidade"] = "Medio"
        elif num_arquivos <= 100:
            self.stack_detectado["complexidade"] = "Complexo"
        else:
            self.stack_detectado["complexidade"] = "Enterprise"
```

**Teste unitario:**
```python
# 05-TESTES/unit/test_analisador.py
def test_detectar_python():
    analisador = AnalisadorProjeto("./exemplo-projeto")
    resultado = analisador.analisar()
    assert "Python" in resultado["linguagens"]
```

2. **Criar gerador_claude.py** (1.5 horas)

**DIS Query:**
```bash
python dis_main.py context "claude code best practices configuration"
```

**Funcionalidades:**
```python
# -*- coding: utf-8 -*-
"""
Gerador de CLAUDE.md - Personalizado para cada projeto
"""
from typing import Dict, List
from pathlib import Path

class GeradorClaude:
    """Gera CLAUDE.md personalizado baseado em analise"""

    def __init__(self, stack_info: Dict, perguntas_respostas: Dict):
        self.stack = stack_info
        self.qa = perguntas_respostas
        self.template_base = self._carregar_template()

    def _carregar_template(self) -> str:
        """Carrega template base do tipo de projeto"""
        tipo = self.stack.get("tipo_projeto", "Geral")
        template_path = Path(f"01-CONTEXTOS/templates/claude/{tipo.lower().replace(' ', '-')}.md")

        if template_path.exists():
            return template_path.read_text(encoding='utf-8')
        else:
            # Template base generico
            return Path("01-CONTEXTOS/templates/claude/base-template.md").read_text(encoding='utf-8')

    def gerar(self) -> str:
        """Gera CLAUDE.md completo"""
        sections = []

        # Header
        sections.append(self._gerar_header())

        # Contexto do Projeto
        sections.append(self._gerar_contexto())

        # Stack Tecnologico
        sections.append(self._gerar_stack())

        # Padroes de Codigo
        sections.append(self._gerar_padroes())

        # Protocolo Anti-Alucinacao
        sections.append(self._gerar_anti_alucinacao())

        # Error Handling
        sections.append(self._gerar_error_handling())

        # Sistema de Qualidade
        sections.append(self._gerar_qualidade())

        # Comandos Uteis
        sections.append(self._gerar_comandos())

        return "\n\n".join(sections)

    def _gerar_header(self) -> str:
        return f"""# CLAUDE CODE - CONFIGURACAO DO PROJETO

## CONTEXTO DO PROJETO
**Nome:** {self.qa.get('nome_projeto', 'Projeto')}
**Objetivo:** {self.qa.get('objetivo', 'Desenvolvimento')}
**Tipo:** {self.stack['tipo_projeto']}
**Complexidade:** {self.stack['complexidade']}
**Criado:** 2025-10-07
"""

    def _gerar_contexto(self) -> str:
        return f"""## CONTEXTO DETALHADO

### Objetivo Principal
{self.qa.get('objetivo_detalhado', 'Desenvolvimento de sistema')}

### Arquitetura
{self.qa.get('arquitetura', 'Monolitica')}

### Ambiente de Deploy
{self.qa.get('ambiente', 'Local')}

### Equipe
- Tamanho: {self.qa.get('tamanho_equipe', '1 pessoa')}
- Prazo: {self.qa.get('prazo', 'Indeterminado')}
"""

    def _gerar_stack(self) -> str:
        linguagens = ", ".join(self.stack['linguagens'])
        frameworks = ", ".join(self.stack['frameworks']) if self.stack['frameworks'] else "Nenhum detectado"
        databases = ", ".join(self.stack['databases']) if self.stack['databases'] else "Nenhum detectado"

        return f"""## STACK TECNOLOGICO

### Linguagens
{linguagens}

### Frameworks
{frameworks}

### Databases
{databases}
"""

    def _gerar_padroes(self) -> str:
        """Gera secao de padroes baseada na linguagem principal"""
        linguagem = self.stack['linguagens'][0] if self.stack['linguagens'] else "Python"

        if linguagem == "Python":
            return """## PADROES DE CODIGO

### Python
- PEP 8 obrigatorio
- Type hints em todas funcoes
- Docstrings em modulos, classes e funcoes
- pytest para testes
- Black para formatacao
- isort para imports
- mypy para type checking

### Estrutura
- Separacao clara de responsabilidades
- Modulos com no maximo 500 linhas
- Funcoes com no maximo 50 linhas
- Complexidade ciclomatica < 10
"""
        elif linguagem in ["JavaScript", "TypeScript"]:
            return """## PADROES DE CODIGO

### JavaScript/TypeScript
- ESLint + Prettier obrigatorio
- TypeScript strict mode
- JSDoc para funcoes publicas
- Jest para testes
- Functional components (React)
- Hooks ao inves de classes

### Estrutura
- Componentes pequenos e reutilizaveis
- Props com PropTypes ou TypeScript
- Separation of concerns
- Code splitting por rota
"""
        else:
            return """## PADROES DE CODIGO

### Geral
- Codigo limpo e legivel
- Testes para funcionalidades criticas
- Documentacao clara
- Error handling robusto
"""

    def _gerar_anti_alucinacao(self) -> str:
        return """## PROTOCOLO ANTI-ALUCINACAO

### Etiquetagem Obrigatoria
- **[VERIFICADO]** - Informacao confirmada em documentacao/codigo
- **[SUPOSICAO]** - Inferencia logica baseada em contexto
- **[INFERENCIA]** - Deducao que precisa validacao
- **[REQUER CONFIRMACAO]** - Precisa input do usuario

### Separacao Clara
Sempre separar FATOS de HIPOTESES em secoes distintas.

### Auto-Correcao
- Monitorar contradicoes
- Corrigir imediatamente se descobrir erro
- Documentar mudanca de entendimento
- Solicitar validacao quando incerto

### Consulta de Documentacao
**ANTES de assumir qualquer solucao**, consultar:
1. Documentacao oficial da tecnologia
2. DIS Database (06-BANCO-DADOS/dis/documentation.db)
3. Issues conhecidos no projeto
4. Best practices estabelecidas
"""

    def _gerar_error_handling(self) -> str:
        return """## GERENCIAMENTO DE ERROS

### Categorizacao
- **CRITICO** - Bloqueia projeto, requer solucao imediata
- **ALTO** - Impacta funcionalidade principal
- **MEDIO** - Impacta funcionalidade secundaria
- **BAIXO** - Melhoria ou otimizacao

### Estrategias de Recuperacao
1. **Retry automatico** (3 tentativas) para falhas temporarias
2. **Fallback** para solucoes alternativas quando disponivel
3. **Consulta DIS** antes de assumir solucao
4. **Logs detalhados** para auditoria e debug
5. **Escalacao** ao usuario quando necessario
"""

    def _gerar_qualidade(self) -> str:
        return """## SISTEMA DE QUALIDADE (0-100 pontos)

### Meta Minima: 85 pontos

#### Estrutura do Codigo (25 pontos)
- Organizacao de pastas e arquivos (5 pts)
- Separacao de responsabilidades (5 pts)
- Convencoes de nomenclatura (5 pts)
- Modularizacao adequada (5 pts)
- Reutilizacao de codigo (5 pts)

#### Documentacao (20 pontos)
- README completo e claro (5 pts)
- Comentarios em codigo complexo (5 pts)
- Documentacao de APIs (5 pts)
- Guias de instalacao/uso (5 pts)

#### Seguranca (25 pontos)
- Validacao de inputs (5 pts)
- Sanitizacao de dados (5 pts)
- Autenticacao/autorizacao (5 pts)
- Tratamento de segredos (5 pts)
- Logs de auditoria (5 pts)

#### Performance (20 pontos)
- Otimizacao de queries/operacoes (5 pts)
- Gestao de memoria (5 pts)
- Caching apropriado (5 pts)
- Tempo de resposta aceitavel (5 pts)

#### Testes (10 pontos)
- Testes unitarios (4 pts)
- Testes de integracao (3 pts)
- Cobertura de codigo (3 pts)
"""

    def _gerar_comandos(self) -> str:
        return """## COMANDOS E ATALHOS UTEIS

### Desenvolvimento
```bash
# Consultar DIS para contexto
python 06-BANCO-DADOS/dis/dis_main.py context "sua query aqui"

# Verificar qualidade
python 00-DESENVOLVIMENTO/core/auto_configurador.py quality-check

# Executar testes
pytest 05-TESTES/

# Verificar coverage
pytest --cov=00-DESENVOLVIMENTO/core 05-TESTES/
```

### Integracao Gemini
```bash
# Criar handoff para Gemini
python 00-DESENVOLVIMENTO/integracao/handoff_manager.py create

# Verificar handoffs pendentes
python 00-DESENVOLVIMENTO/integracao/handoff_manager.py check
```

---

**Versao:** 1.0.0
**Gerado automaticamente por:** AI DevTools CLI V2
**Data:** 2025-10-07
"""

    def salvar(self, caminho: str = "CLAUDE.md"):
        """Salva CLAUDE.md gerado"""
        conteudo = self.gerar()
        Path(caminho).write_text(conteudo, encoding='utf-8')
        print(f"[SUCCESS] CLAUDE.md gerado em: {caminho}")
```

**Teste:**
```python
# 05-TESTES/unit/test_gerador_claude.py
def test_gerar_claude_md():
    stack = {"tipo_projeto": "RAG System", "linguagens": ["Python"]}
    qa = {"nome_projeto": "Test", "objetivo": "Teste"}

    gerador = GeradorClaude(stack, qa)
    resultado = gerador.gerar()

    assert "CLAUDE CODE" in resultado
    assert "RAG System" in resultado
```

3. **Criar gerador_gemini.py** (1.5 horas)

**Similar ao gerador_claude.py mas focado em:**
- Analise profunda de performance
- Debugging complexo
- Otimizacao de memoria/CPU
- Processamento de grandes volumes

**DIS Query:**
```bash
python dis_main.py context "gemini cli optimization best practices"
```

**Validacao:**
- [ ] analisador_projeto.py criado e testado
- [ ] gerador_claude.py criado e testado
- [ ] gerador_gemini.py criado e testado
- [ ] Testes unitarios passando

---

#### FASE 2: BANCO DE CONHECIMENTO COM DIS (6 horas)

**Objetivo:** Integrar DIS e criar sistema de consulta inteligente

**Arquivos:**
- `00-DESENVOLVIMENTO/banco_conhecimento/dis_integration.py`
- `00-DESENVOLVIMENTO/banco_conhecimento/query_engine.py`
- `00-DESENVOLVIMENTO/banco_conhecimento/context_builder.py`

**Como usar DIS em cada fase:**

**FASE 1 - Analise de Projeto:**
```bash
python dis_main.py context "project structure best practices for [tipo_projeto]"
```

**FASE 2 - Geracao de Codigo:**
```bash
python dis_main.py context "code examples [framework] [funcionalidade]"
```

**FASE 3 - Validacao:**
```bash
python dis_main.py context "testing strategies [framework]"
```

**FASE 4 - Otimizacao:**
```bash
python dis_main.py context "performance optimization [tecnologia]"
```

**Tarefas:**

1. **Criar dis_integration.py** (2 horas)

```python
# -*- coding: utf-8 -*-
"""
Integracao com DIS - Documentation Intelligence System
"""
import sqlite3
from pathlib import Path
from typing import List, Dict, Optional

class DISIntegration:
    """Integra com DIS para consultar documentacao"""

    def __init__(self, db_path: str = "06-BANCO-DADOS/dis/documentation.db"):
        self.db_path = Path(db_path)
        if not self.db_path.exists():
            raise FileNotFoundError(f"DIS database nao encontrado: {db_path}")

        self.conn = sqlite3.connect(str(self.db_path))
        self.conn.row_factory = sqlite3.Row

    def buscar_contexto(self, query: str, tool: Optional[str] = None, limit: int = 10) -> List[Dict]:
        """
        Busca contexto relevante no DIS

        Args:
            query: Texto de busca
            tool: Filtrar por ferramenta especifica (ex: "langchain", "chromadb")
            limit: Numero maximo de resultados

        Returns:
            Lista de documentos relevantes
        """
        cursor = self.conn.cursor()

        if tool:
            sql = """
                SELECT d.file_path, d.content, d.doc_type, t.name as tool_name
                FROM documents d
                JOIN tools t ON d.tool_id = t.id
                WHERE t.name = ? AND d.content LIKE ?
                LIMIT ?
            """
            cursor.execute(sql, (tool, f"%{query}%", limit))
        else:
            sql = """
                SELECT d.file_path, d.content, d.doc_type, t.name as tool_name
                FROM documents d
                JOIN tools t ON d.tool_id = t.id
                WHERE d.content LIKE ?
                LIMIT ?
            """
            cursor.execute(sql, (f"%{query}%", limit))

        results = []
        for row in cursor.fetchall():
            results.append({
                "file_path": row["file_path"],
                "content": row["content"][:500],  # Primeiros 500 chars
                "doc_type": row["doc_type"],
                "tool": row["tool_name"]
            })

        return results

    def buscar_exemplos_codigo(self, tecnologia: str, funcionalidade: str) -> List[Dict]:
        """Busca exemplos de codigo para tecnologia e funcionalidade"""
        query = f"{tecnologia} {funcionalidade} example"
        return self.buscar_contexto(query, limit=5)

    def buscar_best_practices(self, tecnologia: str) -> List[Dict]:
        """Busca best practices para tecnologia"""
        query = f"{tecnologia} best practices patterns"
        return self.buscar_contexto(query, limit=10)

    def listar_bibliotecas(self) -> List[str]:
        """Lista todas as bibliotecas indexadas"""
        cursor = self.conn.cursor()
        cursor.execute("SELECT name FROM tools ORDER BY name")
        return [row[0] for row in cursor.fetchall()]

    def estatisticas(self) -> Dict:
        """Retorna estatisticas do DIS"""
        cursor = self.conn.cursor()

        # Total de documentos
        cursor.execute("SELECT COUNT(*) FROM documents")
        total_docs = cursor.fetchone()[0]

        # Total de bibliotecas
        cursor.execute("SELECT COUNT(*) FROM tools")
        total_tools = cursor.fetchone()[0]

        # Documentos por biblioteca
        cursor.execute("""
            SELECT t.name, COUNT(d.id) as count
            FROM tools t
            LEFT JOIN documents d ON t.id = d.tool_id
            GROUP BY t.name
            ORDER BY count DESC
        """)
        docs_por_tool = {row[0]: row[1] for row in cursor.fetchall()}

        return {
            "total_documentos": total_docs,
            "total_bibliotecas": total_tools,
            "documentos_por_biblioteca": docs_por_tool
        }

    def close(self):
        """Fecha conexao com database"""
        if self.conn:
            self.conn.close()
```

2. **Criar query_engine.py** (2 horas)

```python
# -*- coding: utf-8 -*-
"""
Query Engine - Motor de busca inteligente com DIS
"""
from typing import List, Dict, Optional
from .dis_integration import DISIntegration

class QueryEngine:
    """Motor de busca inteligente que consulta DIS"""

    def __init__(self):
        self.dis = DISIntegration()

    def buscar_para_fase(self, fase: str, tecnologias: List[str]) -> Dict:
        """
        Busca contexto relevante para fase especifica do desenvolvimento

        Args:
            fase: Nome da fase (ex: "analise", "implementacao", "testes")
            tecnologias: Lista de tecnologias do projeto

        Returns:
            Dicionario com contexto relevante
        """
        contexto = {
            "fase": fase,
            "tecnologias": tecnologias,
            "documentacao": [],
            "exemplos": [],
            "best_practices": []
        }

        # Mapear fase para queries
        fase_queries = {
            "analise": "project structure architecture patterns",
            "implementacao": "implementation examples code samples",
            "testes": "testing unit test integration test",
            "otimizacao": "performance optimization best practices",
            "deployment": "deployment production configuration"
        }

        query_base = fase_queries.get(fase, "documentation")

        # Buscar para cada tecnologia
        for tech in tecnologias:
            # Documentacao
            docs = self.dis.buscar_contexto(f"{tech} {query_base}", tool=tech.lower(), limit=5)
            contexto["documentacao"].extend(docs)

            # Exemplos de codigo
            if fase == "implementacao":
                exemplos = self.dis.buscar_exemplos_codigo(tech, "basic usage")
                contexto["exemplos"].extend(exemplos)

            # Best practices
            if fase in ["analise", "otimizacao"]:
                bp = self.dis.buscar_best_practices(tech)
                contexto["best_practices"].extend(bp)

        return contexto

    def recomendar_bibliotecas(self, tipo_projeto: str) -> List[str]:
        """
        Recomenda bibliotecas baseado no tipo de projeto

        Args:
            tipo_projeto: Tipo do projeto (ex: "RAG System", "Full-Stack")

        Returns:
            Lista de bibliotecas recomendadas
        """
        recomendacoes = {
            "RAG System": [
                "langchain",
                "chromadb",
                "sentence-transformers",
                "unstructured",
                "pydantic"
            ],
            "Full-Stack": [
                "fastapi",
                "pydantic",
                "sqlalchemy",
                "pytest"
            ],
            "Data Pipeline": [
                "pandas",
                "pydantic",
                "sqlalchemy"
            ],
            "Dashboard": [
                "streamlit",
                "pandas",
                "plotly"
            ]
        }

        return recomendacoes.get(tipo_projeto, [])

    def validar_stack(self, stack: Dict) -> Dict:
        """
        Valida stack contra bibliotecas disponiveis no DIS

        Returns:
            Dicionario com status de validacao
        """
        bibliotecas_disponiveis = [lib.lower() for lib in self.dis.listar_bibliotecas()]

        validacao = {
            "valido": True,
            "bibliotecas_conhecidas": [],
            "bibliotecas_desconhecidas": [],
            "recomendacoes": []
        }

        # Verificar frameworks
        for fw in stack.get("frameworks", []):
            fw_lower = fw.lower()
            if fw_lower in bibliotecas_disponiveis:
                validacao["bibliotecas_conhecidas"].append(fw)
            else:
                validacao["bibliotecas_desconhecidas"].append(fw)
                validacao["valido"] = False

        # Se tem bibliotecas desconhecidas, recomendar alternativas
        if validacao["bibliotecas_desconhecidas"]:
            tipo = stack.get("tipo_projeto", "Geral")
            validacao["recomendacoes"] = self.recomendar_bibliotecas(tipo)

        return validacao
```

3. **Criar context_builder.py** (2 horas)

```python
# -*- coding: utf-8 -*-
"""
Context Builder - Constroi contexto para cada fase do desenvolvimento
"""
from typing import Dict, List
from .query_engine import QueryEngine

class ContextBuilder:
    """Constroi contexto rico para cada fase"""

    def __init__(self):
        self.query_engine = QueryEngine()

    def build_context_for_phase(self, fase: str, stack: Dict, qa: Dict) -> str:
        """
        Constroi contexto markdown completo para uma fase

        Args:
            fase: Nome da fase
            stack: Stack tecnologico detectado
            qa: Perguntas e respostas do usuario

        Returns:
            String markdown com contexto completo
        """
        # Buscar informacoes do DIS
        tecnologias = stack.get("frameworks", []) + stack.get("linguagens", [])
        contexto_dis = self.query_engine.buscar_para_fase(fase, tecnologias)

        # Construir markdown
        md_parts = []

        # Header
        md_parts.append(f"# CONTEXTO - {fase.upper()}\n")
        md_parts.append(f"**Projeto:** {qa.get('nome_projeto', 'N/A')}")
        md_parts.append(f"**Tipo:** {stack.get('tipo_projeto', 'N/A')}\n")

        # Tecnologias
        md_parts.append("## STACK TECNOLOGICO\n")
        md_parts.append(f"- **Linguagens:** {', '.join(stack.get('linguagens', []))}")
        md_parts.append(f"- **Frameworks:** {', '.join(stack.get('frameworks', []))}")
        md_parts.append(f"- **Databases:** {', '.join(stack.get('databases', []))}\n")

        # Documentacao relevante
        if contexto_dis["documentacao"]:
            md_parts.append("## DOCUMENTACAO RELEVANTE (DIS)\n")
            for doc in contexto_dis["documentacao"][:5]:
                md_parts.append(f"### {doc['tool']} - {doc['doc_type']}")
                md_parts.append(f"**Arquivo:** `{doc['file_path']}`")
                md_parts.append(f"```\n{doc['content'][:300]}...\n```\n")

        # Exemplos de codigo
        if contexto_dis["exemplos"]:
            md_parts.append("## EXEMPLOS DE CODIGO (DIS)\n")
            for exemplo in contexto_dis["exemplos"][:3]:
                md_parts.append(f"### {exemplo['tool']}")
                md_parts.append(f"```\n{exemplo['content'][:400]}...\n```\n")

        # Best practices
        if contexto_dis["best_practices"]:
            md_parts.append("## BEST PRACTICES (DIS)\n")
            for bp in contexto_dis["best_practices"][:5]:
                md_parts.append(f"- **{bp['tool']}:** {bp['content'][:200]}...")

        return "\n".join(md_parts)

    def build_full_project_context(self, stack: Dict, qa: Dict) -> Dict[str, str]:
        """
        Constroi contexto para todas as fases

        Returns:
            Dicionario {fase: contexto_markdown}
        """
        fases = [
            "analise",
            "implementacao",
            "testes",
            "otimizacao",
            "deployment"
        ]

        return {
            fase: self.build_context_for_phase(fase, stack, qa)
            for fase in fases
        }
```

**Validacao:**
- [ ] dis_integration.py conecta ao DIS
- [ ] query_engine.py busca contexto corretamente
- [ ] context_builder.py gera markdown
- [ ] Testes de integracao passando

---

#### FASE 3: SISTEMA DE MEMORIA PERSISTENTE (4 horas)

**Objetivo:** Sistema que aprende com cada projeto configurado

**Arquivos:**
- `00-DESENVOLVIMENTO/memoria/projects_db.py`
- `00-DESENVOLVIMENTO/memoria/learning_engine.py`
- `00-DESENVOLVIMENTO/memoria/pattern_tracker.py`
- `06-BANCO-DADOS/projetos/projects.db`

**Tarefas:**

1. **Criar schema do database** (1 hora)

```sql
-- 06-BANCO-DADOS/projetos/schema.sql
-- Database de projetos configurados

CREATE TABLE IF NOT EXISTS projetos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    tipo TEXT NOT NULL,
    complexidade TEXT,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    ultima_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS stack_tecnologico (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    projeto_id INTEGER NOT NULL,
    linguagem TEXT,
    framework TEXT,
    database TEXT,
    FOREIGN KEY (projeto_id) REFERENCES projetos(id)
);

CREATE TABLE IF NOT EXISTS configuracoes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    projeto_id INTEGER NOT NULL,
    tipo_config TEXT NOT NULL,  -- 'claude' ou 'gemini'
    conteudo TEXT NOT NULL,
    versao TEXT,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (projeto_id) REFERENCES projetos(id)
);

CREATE TABLE IF NOT EXISTS padroes_aprendidos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tipo_projeto TEXT NOT NULL,
    padrao TEXT NOT NULL,
    ocorrencias INTEGER DEFAULT 1,
    confianca REAL DEFAULT 0.5,
    ultima_vez TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS feedback (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    projeto_id INTEGER NOT NULL,
    tipo_feedback TEXT NOT NULL,  -- 'positivo', 'negativo', 'neutro'
    comentario TEXT,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (projeto_id) REFERENCES projetos(id)
);

-- Indices para performance
CREATE INDEX idx_projetos_tipo ON projetos(tipo);
CREATE INDEX idx_stack_projeto ON stack_tecnologico(projeto_id);
CREATE INDEX idx_config_projeto ON configuracoes(projeto_id);
CREATE INDEX idx_padroes_tipo ON padroes_aprendidos(tipo_projeto);
CREATE INDEX idx_feedback_projeto ON feedback(projeto_id);
```

2. **Criar projects_db.py** (1.5 horas)

```python
# -*- coding: utf-8 -*-
"""
Projects Database - Gerencia banco de dados de projetos
"""
import sqlite3
from pathlib import Path
from typing import Dict, List, Optional
from datetime import datetime

class ProjectsDB:
    """Gerencia database de projetos configurados"""

    def __init__(self, db_path: str = "06-BANCO-DADOS/projetos/projects.db"):
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)

        self.conn = sqlite3.connect(str(self.db_path))
        self.conn.row_factory = sqlite3.Row
        self._criar_tabelas()

    def _criar_tabelas(self):
        """Cria tabelas se nao existirem"""
        schema_path = Path("06-BANCO-DADOS/projetos/schema.sql")
        if schema_path.exists():
            schema = schema_path.read_text(encoding='utf-8')
            self.conn.executescript(schema)
            self.conn.commit()

    def adicionar_projeto(self, nome: str, tipo: str, complexidade: str, stack: Dict) -> int:
        """
        Adiciona novo projeto ao database

        Returns:
            ID do projeto criado
        """
        cursor = self.conn.cursor()

        # Inserir projeto
        cursor.execute("""
            INSERT INTO projetos (nome, tipo, complexidade)
            VALUES (?, ?, ?)
        """, (nome, tipo, complexidade))

        projeto_id = cursor.lastrowid

        # Inserir stack tecnologico
        for linguagem in stack.get("linguagens", []):
            cursor.execute("""
                INSERT INTO stack_tecnologico (projeto_id, linguagem)
                VALUES (?, ?)
            """, (projeto_id, linguagem))

        for framework in stack.get("frameworks", []):
            cursor.execute("""
                INSERT INTO stack_tecnologico (projeto_id, framework)
                VALUES (?, ?)
            """, (projeto_id, framework))

        for database in stack.get("databases", []):
            cursor.execute("""
                INSERT INTO stack_tecnologico (projeto_id, database)
                VALUES (?, ?)
            """, (projeto_id, database))

        self.conn.commit()
        return projeto_id

    def salvar_configuracao(self, projeto_id: int, tipo_config: str, conteudo: str, versao: str = "1.0"):
        """Salva configuracao gerada (CLAUDE.md ou GEMINI.md)"""
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT INTO configuracoes (projeto_id, tipo_config, conteudo, versao)
            VALUES (?, ?, ?, ?)
        """, (projeto_id, tipo_config, conteudo, versao))
        self.conn.commit()

    def adicionar_feedback(self, projeto_id: int, tipo_feedback: str, comentario: str = ""):
        """Adiciona feedback sobre configuracao"""
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT INTO feedback (projeto_id, tipo_feedback, comentario)
            VALUES (?, ?, ?)
        """, (projeto_id, tipo_feedback, comentario))
        self.conn.commit()

    def buscar_projetos_similares(self, tipo: str, complexidade: str, limit: int = 5) -> List[Dict]:
        """Busca projetos similares ja configurados"""
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT p.*,
                   GROUP_CONCAT(DISTINCT s.linguagem) as linguagens,
                   GROUP_CONCAT(DISTINCT s.framework) as frameworks
            FROM projetos p
            LEFT JOIN stack_tecnologico s ON p.id = s.projeto_id
            WHERE p.tipo = ? AND p.complexidade = ?
            GROUP BY p.id
            ORDER BY p.criado_em DESC
            LIMIT ?
        """, (tipo, complexidade, limit))

        projetos = []
        for row in cursor.fetchall():
            projetos.append({
                "id": row["id"],
                "nome": row["nome"],
                "tipo": row["tipo"],
                "complexidade": row["complexidade"],
                "linguagens": row["linguagens"].split(",") if row["linguagens"] else [],
                "frameworks": row["frameworks"].split(",") if row["frameworks"] else []
            })

        return projetos

    def estatisticas(self) -> Dict:
        """Retorna estatisticas do database"""
        cursor = self.conn.cursor()

        # Total de projetos
        cursor.execute("SELECT COUNT(*) FROM projetos")
        total = cursor.fetchone()[0]

        # Projetos por tipo
        cursor.execute("""
            SELECT tipo, COUNT(*) as count
            FROM projetos
            GROUP BY tipo
            ORDER BY count DESC
        """)
        por_tipo = {row[0]: row[1] for row in cursor.fetchall()}

        # Feedback geral
        cursor.execute("""
            SELECT tipo_feedback, COUNT(*) as count
            FROM feedback
            GROUP BY tipo_feedback
        """)
        feedback = {row[0]: row[1] for row in cursor.fetchall()}

        return {
            "total_projetos": total,
            "projetos_por_tipo": por_tipo,
            "feedback": feedback
        }
```

3. **Criar learning_engine.py** (1.5 horas)

```python
# -*- coding: utf-8 -*-
"""
Learning Engine - Aprende padroes com cada projeto
"""
from typing import Dict, List
from .projects_db import ProjectsDB

class LearningEngine:
    """Motor de aprendizado que identifica padroes"""

    def __init__(self):
        self.db = ProjectsDB()

    def registrar_padrao(self, tipo_projeto: str, padrao: str, confianca: float = 0.5):
        """
        Registra padrao identificado

        Args:
            tipo_projeto: Tipo do projeto
            padrao: Descricao do padrao (ex: "FastAPI + PostgreSQL + Redis")
            confianca: Nivel de confianca (0.0 a 1.0)
        """
        cursor = self.db.conn.cursor()

        # Verificar se padrao ja existe
        cursor.execute("""
            SELECT id, ocorrencias, confianca
            FROM padroes_aprendidos
            WHERE tipo_projeto = ? AND padrao = ?
        """, (tipo_projeto, padrao))

        row = cursor.fetchone()

        if row:
            # Atualizar existente
            nova_confianca = min(1.0, row["confianca"] + 0.1)  # Aumenta 10%
            cursor.execute("""
                UPDATE padroes_aprendidos
                SET ocorrencias = ocorrencias + 1,
                    confianca = ?,
                    ultima_vez = CURRENT_TIMESTAMP
                WHERE id = ?
            """, (nova_confianca, row["id"]))
        else:
            # Criar novo
            cursor.execute("""
                INSERT INTO padroes_aprendidos (tipo_projeto, padrao, confianca)
                VALUES (?, ?, ?)
            """, (tipo_projeto, padrao, confianca))

        self.db.conn.commit()

    def obter_padroes_recomendados(self, tipo_projeto: str, min_confianca: float = 0.7) -> List[Dict]:
        """
        Obtem padroes recomendados para tipo de projeto

        Args:
            tipo_projeto: Tipo do projeto
            min_confianca: Confianca minima (0.0 a 1.0)

        Returns:
            Lista de padroes ordenados por confianca
        """
        cursor = self.db.conn.cursor()
        cursor.execute("""
            SELECT padrao, ocorrencias, confianca
            FROM padroes_aprendidos
            WHERE tipo_projeto = ? AND confianca >= ?
            ORDER BY confianca DESC, ocorrencias DESC
        """, (tipo_projeto, min_confianca))

        padroes = []
        for row in cursor.fetchall():
            padroes.append({
                "padrao": row["padrao"],
                "ocorrencias": row["ocorrencias"],
                "confianca": row["confianca"]
            })

        return padroes

    def analisar_feedback(self, projeto_id: int) -> Dict:
        """Analisa feedback de um projeto para aprendizado"""
        cursor = self.db.conn.cursor()

        cursor.execute("""
            SELECT tipo_feedback, COUNT(*) as count
            FROM feedback
            WHERE projeto_id = ?
            GROUP BY tipo_feedback
        """, (projeto_id,))

        feedback_counts = {row[0]: row[1] for row in cursor.fetchall()}

        # Calcular score geral
        positivo = feedback_counts.get("positivo", 0)
        negativo = feedback_counts.get("negativo", 0)
        total = sum(feedback_counts.values())

        score = (positivo - negativo) / total if total > 0 else 0.0

        return {
            "score": score,
            "feedback_counts": feedback_counts,
            "qualidade": "alta" if score > 0.5 else "media" if score > 0 else "baixa"
        }
```

**Validacao:**
- [ ] Database criado com schema correto
- [ ] projects_db.py salva e busca projetos
- [ ] learning_engine.py registra padroes
- [ ] Testes de integracao passando

---

### GRUPO B: INTEGRACAO (Semana 2)

#### FASE 4: INTEGRACAO CLAUDE <-> GEMINI (4 horas)

**Objetivo:** Sistema de handoff e comunicacao entre ferramentas

**Arquivos:**
- `00-DESENVOLVIMENTO/integracao/claude_integration.py`
- `00-DESENVOLVIMENTO/integracao/gemini_integration.py`
- `00-DESENVOLVIMENTO/integracao/handoff_manager.py`

**Divisao de Responsabilidades:**

**Claude Code - Melhor para:**
- Implementacao de features completas
- Criacao de estrutura de projeto
- Escrita de testes
- Refatoracao de codigo
- Criacao de documentacao
- Code review inicial

**Gemini CLI - Melhor para:**
- Analise profunda de performance
- Processamento de grandes volumes de dados
- Debugging complexo
- Otimizacao de memoria e CPU
- Analise de codigo em grande escala
- Geracao de relatorios analiticos

**Tarefas:**

1. **Criar handoff_manager.py** (2 horas)

```python
# -*- coding: utf-8 -*-
"""
Handoff Manager - Gerencia comunicacao Claude <-> Gemini
"""
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional
import json

class HandoffManager:
    """Gerencia handoffs entre Claude e Gemini"""

    def __init__(self, handoff_dir: str = "02-EVOLUCAO/handoffs"):
        self.handoff_dir = Path(handoff_dir)
        self.handoff_dir.mkdir(parents=True, exist_ok=True)

    def criar_handoff_para_gemini(self,
                                   contexto: str,
                                   tarefas: List[str],
                                   prioridade: str = "MEDIUM",
                                   arquivos_principais: List[str] = None) -> str:
        """
        Cria handoff de Claude para Gemini

        Args:
            contexto: Contexto atual do projeto
            tarefas: Lista de tarefas para Gemini executar
            prioridade: HIGH, MEDIUM ou LOW
            arquivos_principais: Arquivos principais para focar

        Returns:
            Path do handoff criado
        """
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M")
        handoff_file = self.handoff_dir / f"to_gemini_{timestamp}.md"

        conteudo = f"""# HANDOFF: CLAUDE -> GEMINI

**Data:** {datetime.now().strftime("%Y-%m-%d %H:%M")}
**Prioridade:** {prioridade}
**Status:** PENDENTE

---

## CONTEXTO DO PROJETO

{contexto}

---

## TAREFAS PARA GEMINI

"""

        for i, tarefa in enumerate(tarefas, 1):
            conteudo += f"{i}. {tarefa}\n"

        if arquivos_principais:
            conteudo += "\n---\n\n## ARQUIVOS PRINCIPAIS\n\n"
            for arquivo in arquivos_principais:
                conteudo += f"- `{arquivo}`\n"

        conteudo += """
---

## INSTRUCOES

1. Ler contexto completo acima
2. Executar tarefas na ordem listada
3. Reportar resultados em `02-EVOLUCAO/handoffs/from_gemini_[DATA].md`
4. Incluir metricas de performance se aplicavel
5. Sinalizar quaisquer issues encontrados

---

## FORMATO DE RESPOSTA ESPERADO

```markdown
# RESPOSTA: GEMINI -> CLAUDE

**Data:** [DATA]
**Handoff Original:** to_gemini_{timestamp}.md
**Status:** COMPLETO / PARCIAL / BLOQUEADO

## TAREFAS COMPLETADAS

1. [Tarefa 1]: COMPLETO
   - Resultados: ...
   - Metricas: ...

2. [Tarefa 2]: COMPLETO
   - Resultados: ...

## ISSUES ENCONTRADOS

- Issue 1: ...
- Issue 2: ...

## PROXIMOS PASSOS

- Sugestao 1
- Sugestao 2
```

---

**Criado por:** Claude Code
"""

        handoff_file.write_text(conteudo, encoding='utf-8')
        print(f"[SUCCESS] Handoff criado: {handoff_file}")

        return str(handoff_file)

    def verificar_handoffs_pendentes(self, para: str = "claude") -> List[Dict]:
        """
        Verifica handoffs pendentes

        Args:
            para: 'claude' ou 'gemini'

        Returns:
            Lista de handoffs pendentes
        """
        pattern = f"to_{para}_*.md"
        handoffs = []

        for handoff_file in self.handoff_dir.glob(pattern):
            conteudo = handoff_file.read_text(encoding='utf-8')

            # Verificar se ainda esta pendente
            if "**Status:** PENDENTE" in conteudo or "**Status:** PARCIAL" in conteudo:
                handoffs.append({
                    "arquivo": str(handoff_file),
                    "nome": handoff_file.name,
                    "criado": datetime.fromtimestamp(handoff_file.stat().st_mtime)
                })

        # Ordenar por data de criacao (mais recente primeiro)
        handoffs.sort(key=lambda x: x["criado"], reverse=True)

        return handoffs

    def marcar_handoff_completo(self, handoff_file: str):
        """Marca handoff como completo"""
        path = Path(handoff_file)
        if not path.exists():
            raise FileNotFoundError(f"Handoff nao encontrado: {handoff_file}")

        conteudo = path.read_text(encoding='utf-8')
        conteudo = conteudo.replace("**Status:** PENDENTE", "**Status:** COMPLETO")
        conteudo = conteudo.replace("**Status:** PARCIAL", "**Status:** COMPLETO")

        path.write_text(conteudo, encoding='utf-8')
        print(f"[SUCCESS] Handoff marcado como completo: {path.name}")
```

2. **Exemplos de tarefas para Gemini** (1 hora)

```python
# Exemplo 1: Analise de performance
handoff_mgr = HandoffManager()

handoff_mgr.criar_handoff_para_gemini(
    contexto="""
Projeto: RAG System para documentacao medica
Stack: FastAPI + ChromaDB + LangChain
Problema: Queries lentas (> 5s)
""",
    tarefas=[
        "Analisar performance das queries no ChromaDB",
        "Identificar gargalos de memoria",
        "Sugerir otimizacoes de indexacao",
        "Criar relatorio com metricas antes/depois"
    ],
    prioridade="HIGH",
    arquivos_principais=[
        "00-DESENVOLVIMENTO/core/query_engine.py",
        "06-BANCO-DADOS/dis/documentation.db"
    ]
)

# Exemplo 2: Processamento de dados em massa
handoff_mgr.criar_handoff_para_gemini(
    contexto="""
Projeto: Data Pipeline ETL
Stack: Pandas + PostgreSQL
Tarefa: Processar 1M registros de CSV
""",
    tarefas=[
        "Processar arquivos CSV na pasta data/raw/",
        "Validar dados com regras em schemas/validation.py",
        "Carregar no PostgreSQL em batches",
        "Gerar relatorio de qualidade de dados"
    ],
    prioridade="MEDIUM",
    arquivos_principais=[
        "data/raw/*.csv",
        "schemas/validation.py",
        "scripts/etl_pipeline.py"
    ]
)
```

**Validacao:**
- [ ] handoff_manager.py cria handoffs
- [ ] handoff_manager.py verifica pendentes
- [ ] Formato de handoff validado
- [ ] Exemplos testados

---

#### FASE 5: SISTEMA COMPLETO - AUTO-CONFIGURADOR (6 horas)

**Objetivo:** Integrar tudo em sistema funcional end-to-end

**Arquivo principal:**
- `00-DESENVOLVIMENTO/core/auto_configurador.py`

**Funcionalidades:**

1. **CLI Interface com Rich** (2 horas)

```python
# -*- coding: utf-8 -*-
"""
Auto-Configurador - Sistema principal
"""
import sys
import io
from pathlib import Path
from typing import Dict, List

# Fix Windows encoding
if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, Confirm
from rich.table import Table
from rich.progress import track
from rich import print as rprint

from .analisador_projeto import AnalisadorProjeto
from .gerador_claude import GeradorClaude
from .gerador_gemini import GeradorGemini
from ..banco_conhecimento.dis_integration import DISIntegration
from ..banco_conhecimento.query_engine import QueryEngine
from ..memoria.projects_db import ProjectsDB
from ..memoria.learning_engine import LearningEngine

console = Console()

class AutoConfigurador:
    """Sistema principal de auto-configuracao"""

    def __init__(self):
        self.console = console
        self.dis = DISIntegration()
        self.query_engine = QueryEngine()
        self.projects_db = ProjectsDB()
        self.learning_engine = LearningEngine()

    def executar(self, projeto_path: str):
        """Executa processo completo de auto-configuracao"""
        self.console.clear()

        # Banner
        self._mostrar_banner()

        # FASE 1: Analise
        stack = self._fase_analise(projeto_path)

        # FASE 2: Perguntas estrategicas
        qa = self._fase_perguntas(stack)

        # FASE 3: Validacao com DIS
        validacao = self._fase_validacao_dis(stack)

        # FASE 4: Geracao de configs
        configs = self._fase_geracao(stack, qa, validacao)

        # FASE 5: Salvamento e aprendizado
        self._fase_salvamento(stack, qa, configs)

        # FASE 6: Resumo e proximo passos
        self._fase_resumo(configs)

    def _mostrar_banner(self):
        """Mostra banner inicial"""
        banner = """
    AI DEVTOOLS CLI V2
    Auto-Configurador Claude Code & Gemini CLI

    Reduce Alucinacao: 70%+
    Melhora Qualidade: 80%+
    Tempo de Setup: < 15 min
"""
        self.console.print(Panel(banner, style="bold blue"))

    def _fase_analise(self, projeto_path: str) -> Dict:
        """FASE 1: Analise automatica do projeto"""
        self.console.print("\n[bold yellow]FASE 1: ANALISE AUTOMATICA[/bold yellow]\n")

        analisador = AnalisadorProjeto(projeto_path)

        with self.console.status("[bold green]Analisando projeto..."):
            stack = analisador.analisar()

        # Mostrar resultados
        table = Table(title="Stack Detectado")
        table.add_column("Categoria", style="cyan")
        table.add_column("Detectado", style="green")

        table.add_row("Linguagens", ", ".join(stack["linguagens"]))
        table.add_row("Frameworks", ", ".join(stack["frameworks"]) or "Nenhum")
        table.add_row("Databases", ", ".join(stack["databases"]) or "Nenhum")
        table.add_row("Tipo Projeto", stack["tipo_projeto"])
        table.add_row("Complexidade", stack["complexidade"])

        self.console.print(table)

        return stack

    def _fase_perguntas(self, stack: Dict) -> Dict:
        """FASE 2: Perguntas estrategicas"""
        self.console.print("\n[bold yellow]FASE 2: PERGUNTAS ESTRATEGICAS[/bold yellow]\n")

        qa = {}

        # Perguntas principais
        qa["nome_projeto"] = Prompt.ask("[cyan]Nome do projeto")
        qa["objetivo"] = Prompt.ask("[cyan]Objetivo principal (1-2 frases)")

        # Perguntas baseadas no tipo
        tipo = stack["tipo_projeto"]

        if tipo == "RAG System":
            qa["tipos_documentos"] = Prompt.ask("[cyan]Tipos de documentos (PDF, DOCX, etc)")
            qa["volume_docs"] = Prompt.ask("[cyan]Volume de documentos")
            qa["multi_idioma"] = Confirm.ask("[cyan]Suporte multi-idioma?")

        elif tipo == "Full-Stack":
            qa["usuarios_simultaneos"] = Prompt.ask("[cyan]Usuarios simultaneos esperados")
            qa["autenticacao"] = Prompt.ask("[cyan]Tipo de autenticacao (JWT, OAuth2, etc)")
            qa["api_type"] = Prompt.ask("[cyan]API REST ou GraphQL", default="REST")

        # Perguntas gerais
        qa["arquitetura"] = Prompt.ask(
            "[cyan]Arquitetura preferida",
            choices=["monolitica", "microservices", "serverless"],
            default="monolitica"
        )

        qa["ambiente"] = Prompt.ask(
            "[cyan]Ambiente de deploy",
            choices=["local", "cloud", "hibrido"],
            default="local"
        )

        qa["tamanho_equipe"] = Prompt.ask("[cyan]Tamanho da equipe", default="1 pessoa")
        qa["prazo"] = Prompt.ask("[cyan]Prazo do projeto", default="Indeterminado")

        return qa

    def _fase_validacao_dis(self, stack: Dict) -> Dict:
        """FASE 3: Validacao com DIS"""
        self.console.print("\n[bold yellow]FASE 3: VALIDACAO COM DIS[/bold yellow]\n")

        with self.console.status("[bold green]Consultando DIS..."):
            validacao = self.query_engine.validar_stack(stack)

        # Mostrar validacao
        if validacao["valido"]:
            self.console.print("[green]Stack validado! Todas bibliotecas conhecidas.[/green]")
        else:
            self.console.print("[yellow]Algumas bibliotecas nao estao no DIS:[/yellow]")
            for lib in validacao["bibliotecas_desconhecidas"]:
                self.console.print(f"  - {lib}")

            if validacao["recomendacoes"]:
                self.console.print("\n[cyan]Recomendacoes:[/cyan]")
                for rec in validacao["recomendacoes"]:
                    self.console.print(f"  - {rec}")

        return validacao

    def _fase_geracao(self, stack: Dict, qa: Dict, validacao: Dict) -> Dict:
        """FASE 4: Geracao de configuracoes"""
        self.console.print("\n[bold yellow]FASE 4: GERACAO DE CONFIGURACOES[/bold yellow]\n")

        configs = {}

        # Gerar CLAUDE.md
        with self.console.status("[bold green]Gerando CLAUDE.md..."):
            gerador_claude = GeradorClaude(stack, qa)
            configs["claude"] = gerador_claude.gerar()

        self.console.print("[green]CLAUDE.md gerado![/green]")

        # Gerar GEMINI.md
        with self.console.status("[bold green]Gerando GEMINI.md..."):
            gerador_gemini = GeradorGemini(stack, qa)
            configs["gemini"] = gerador_gemini.gerar()

        self.console.print("[green]GEMINI.md gerado![/green]")

        return configs

    def _fase_salvamento(self, stack: Dict, qa: Dict, configs: Dict):
        """FASE 5: Salvamento e aprendizado"""
        self.console.print("\n[bold yellow]FASE 5: SALVAMENTO E APRENDIZADO[/bold yellow]\n")

        # Salvar no database
        projeto_id = self.projects_db.adicionar_projeto(
            nome=qa["nome_projeto"],
            tipo=stack["tipo_projeto"],
            complexidade=stack["complexidade"],
            stack=stack
        )

        # Salvar configs
        self.projects_db.salvar_configuracao(projeto_id, "claude", configs["claude"])
        self.projects_db.salvar_configuracao(projeto_id, "gemini", configs["gemini"])

        # Registrar padroes
        padrao = f"{' + '.join(stack['frameworks'][:2])}"
        self.learning_engine.registrar_padrao(stack["tipo_projeto"], padrao)

        # Salvar arquivos
        Path("CLAUDE.md").write_text(configs["claude"], encoding='utf-8')
        Path("GEMINI.md").write_text(configs["gemini"], encoding='utf-8')

        self.console.print("[green]Configuracoes salvas![/green]")

    def _fase_resumo(self, configs: Dict):
        """FASE 6: Resumo e proximos passos"""
        self.console.print("\n[bold yellow]RESUMO FINAL[/bold yellow]\n")

        self.console.print(Panel("""
[green]Configuracao completa![/green]

Arquivos criados:
- CLAUDE.md (configuracao Claude Code)
- GEMINI.md (configuracao Gemini CLI)

Proximos passos:
1. Revisar CLAUDE.md e GEMINI.md
2. Iniciar Claude Code com: claude code .
3. Verificar se CLAUDE.md foi carregado
4. Comecar desenvolvimento!

Recursos:
- Consultar DIS: python 06-BANCO-DADOS/dis/dis_main.py context "sua query"
- Criar handoff para Gemini: ver 04-DOCUMENTACAO/guias/GUIA-INTEGRACAO-GEMINI.md
""", title="SUCCESS", style="green"))

def main():
    """Entry point"""
    import sys

    if len(sys.argv) < 2:
        console.print("[red]Uso: python auto_configurador.py <caminho-projeto>[/red]")
        sys.exit(1)

    projeto_path = sys.argv[1]

    if not Path(projeto_path).exists():
        console.print(f"[red]Projeto nao encontrado: {projeto_path}[/red]")
        sys.exit(1)

    auto_config = AutoConfigurador()
    auto_config.executar(projeto_path)

if __name__ == "__main__":
    main()
```

**Validacao:**
- [ ] CLI interface funcional
- [ ] Workflow completo funciona
- [ ] Arquivos gerados corretamente
- [ ] Database atualizado
- [ ] Teste end-to-end passando

---

## CONTINUACAO DO PLANO

**Status:** Fases 0-5 detalhadas

**Proximas fases a detalhar:**
- FASE 6-7: Testes e Validacao (4 horas)
- FASE 8-10: MCP Integration, Exemplos, Docs (8 horas)
- FASE 11-14: Produto Comercial (16 horas)
- FASE 15-16: Marketing e Deploy (8 horas)

**Total ate agora:** ~30 horas de desenvolvimento

---

## GUIA DE USO DO DIS EM CADA FASE

### Como Consultar DIS Durante Desenvolvimento

#### FASE 1: Analise de Projeto
```bash
# Antes de implementar analisador
cd 06-BANCO-DADOS/dis
python dis_main.py context "file structure detection patterns"
python dis_main.py context "project type classification"
```

#### FASE 2: Geracao de Codigo
```bash
# Para obter exemplos
python dis_main.py context "fastapi basic setup example"
python dis_main.py context "chromadb initialization code"
python dis_main.py context "pydantic models validation"
```

#### FASE 3: Testes
```bash
# Para estrategias de teste
python dis_main.py context "pytest best practices"
python dis_main.py context "unit test patterns"
```

#### FASE 4: Otimizacao
```bash
# Para performance
python dis_main.py context "performance optimization techniques"
python dis_main.py context "database query optimization"
```

### Integracao Programatica

```python
from dis_integration import DISIntegration

dis = DISIntegration()

# Buscar contexto para fase especifica
contexto = dis.buscar_contexto("fastapi authentication", tool="fastapi", limit=5)

# Buscar exemplos de codigo
exemplos = dis.buscar_exemplos_codigo("pydantic", "model validation")

# Buscar best practices
bp = dis.buscar_best_practices("langchain")
```

---

## INTEGRACAO GEMINI CLI - GUIA DETALHADO

### Quando Passar Trabalho para Gemini

**Criterios:**

1. **Analise de Performance** - Gemini e melhor
   - Profiling de codigo
   - Identificacao de gargalos
   - Analise de memoria

2. **Processamento em Massa** - Gemini e melhor
   - > 100,000 registros
   - Multiplos arquivos grandes
   - ETL complexo

3. **Debugging Complexo** - Gemini e melhor
   - Problemas intermitentes
   - Race conditions
   - Memory leaks

4. **Descanso de Claude** - Uso de tokens
   - Quando Claude atinge 150k+ tokens
   - Para manter sessao ativa
   - Tarefas independentes

### Como Criar Handoff

```python
from integracao.handoff_manager import HandoffManager

mgr = HandoffManager()

# Criar handoff
mgr.criar_handoff_para_gemini(
    contexto="Projeto RAG com queries lentas",
    tarefas=[
        "Analisar performance do ChromaDB",
        "Identificar queries N+1",
        "Sugerir indices adicionais"
    ],
    prioridade="HIGH",
    arquivos_principais=[
        "core/query_engine.py",
        "database/chroma_client.py"
    ]
)
```

### Como Gemini Deve Responder

```markdown
# RESPOSTA: GEMINI -> CLAUDE

**Data:** 2025-10-07 16:30
**Handoff Original:** to_gemini_2025-10-07_14-00.md
**Status:** COMPLETO

## TAREFAS COMPLETADAS

### 1. Analisar performance do ChromaDB: COMPLETO

**Metricas Antes:**
- Query media: 5.2s
- Memoria: 2.1 GB
- CPU: 85%

**Issues Identificados:**
- Falta de indices em metadata
- Queries sequenciais ao inves de batch
- Cache desabilitado

**Metricas Depois (com fixes):**
- Query media: 0.8s (84% melhora)
- Memoria: 1.2 GB (43% reducao)
- CPU: 45% (47% reducao)

### 2. Identificar queries N+1: COMPLETO

**Locais encontrados:**
- `query_engine.py:142` - Loop em resultados
- `context_builder.py:78` - Busca aninhada

**Solucoes aplicadas:**
- Implementado batch queries
- Adicionado prefetch de relacoes

## CODIGO MODIFICADO

```python
# query_engine.py - ANTES
for doc in documents:
    metadata = self.get_metadata(doc.id)  # N+1!

# query_engine.py - DEPOIS
doc_ids = [doc.id for doc in documents]
metadata_batch = self.get_metadata_batch(doc_ids)  # Batch!
```

## PROXIMOS PASSOS

1. Revisar mudancas em query_engine.py
2. Executar testes de performance
3. Validar em producao
4. Documentar otimizacoes

---

**Executado por:** Gemini CLI
**Tempo total:** 45 minutos
```

---

## TESTES E VALIDACAO

### Estrutura de Testes

```
05-TESTES/
├── unit/                      # Testes unitarios
│   ├── test_analisador.py
│   ├── test_gerador_claude.py
│   ├── test_gerador_gemini.py
│   ├── test_dis_integration.py
│   ├── test_query_engine.py
│   ├── test_projects_db.py
│   └── test_learning_engine.py
├── integration/               # Testes de integracao
│   ├── test_workflow_completo.py
│   ├── test_dis_queries.py
│   └── test_memoria_persistente.py
├── e2e/                       # End-to-end
│   ├── test_rag_project.py
│   ├── test_fullstack_project.py
│   └── test_data_pipeline_project.py
└── windows/                   # Windows especificos
    ├── test_encoding.py
    └── test_paths.py
```

### Executar Testes

```bash
# Todos os testes
pytest 05-TESTES/

# Com coverage
pytest --cov=00-DESENVOLVIMENTO/core 05-TESTES/

# Apenas unitarios
pytest 05-TESTES/unit/

# Apenas integracao
pytest 05-TESTES/integration/

# Com verbose
pytest -v 05-TESTES/

# Com output detalhado
pytest -s 05-TESTES/
```

---

## REQUIREMENTS.TXT - VERSAO EXPANDIDA

```txt
# === CORE (mantido do original) ===
psutil>=5.9.0
watchdog>=3.0.0
colorama>=0.4.6
rich>=13.7.0
click>=8.1.7

# === AI/ML ===
openai>=1.3.0
anthropic>=0.7.0
google-generativeai>=0.3.0
langchain>=0.0.340
langchain-community>=0.0.12
langgraph>=0.6.8
langsmith>=0.4.32
chromadb>=0.4.17
sentence-transformers>=2.2.2
llama-index>=0.9.0

# === DATA PROCESSING ===
pandas>=2.1.3
numpy>=1.25.2
openpyxl>=3.1.2
python-docx>=1.1.0
pypdf2>=3.0.1
unstructured>=0.10.0

# === WEB/API ===
fastapi>=0.104.1
uvicorn>=0.24.0
pydantic>=2.5.0
httpx>=0.25.0

# === DATABASE ===
sqlalchemy>=2.0.23

# === UTILITIES ===
python-dotenv>=1.0.0
pyyaml>=6.0.1
pytest>=7.4.3
pytest-cov>=4.1.0
black>=23.11.0
isort>=5.12.0
mypy>=1.7.0

# === WINDOWS SPECIFIC ===
pywin32>=306; sys_platform == 'win32'
```

---

## PROXIMOS PASSOS

1. **Revisar este plano completo**
2. **Confirmar estrutura de pastas**
3. **Confirmar integracao DIS**
4. **Confirmar estrategia Gemini**
5. **INICIAR IMPLEMENTACAO**

---

## CHECKLIST PRE-IMPLEMENTACAO

- [ ] Estrutura de pastas clara e didatica
- [ ] DIS integration planejada
- [ ] Gemini handoff protocol definido
- [ ] Testes estruturados
- [ ] Windows compatibility garantida
- [ ] Requirements.txt completo
- [ ] Documentacao planejada
- [ ] CLAUDE.md master preparado

---

**Versao:** 1.0 FINAL
**Criado:** 2025-10-07
**Status:** PRONTO PARA IMPLEMENTACAO
**Estimativa Total:** 60-80 horas
**ROI Esperado:** 300%+ em 6 meses

---

**Este e o plano DEFINITIVO. Aproveitamos:**
- DIS existente (37.32 MB, 2656 docs)
- Arquivos existentes (.clauderc, .ai-workspace, .claude)
- Templates existentes (CLAUDE.md, GEMINI.md)
- Estrutura de integracao existente

**Criamos do zero:**
- Auto-configurador inteligente
- Sistema de memoria persistente
- Integracao profissional Claude<->Gemini
- Produto comercial completo

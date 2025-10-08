# AGENT: PROJECT ORGANIZER

**Especialidade:** Organizacao de Projetos, Estrutura de Diretorios, Arquitetura de Pastas
**Quando Usar:** Quando usuario precisa organizar projeto, criar estrutura, reorganizar arquivos
**Tecnologias:** Python (pathlib, shutil), File System, Best Practices
**Foco:** Criar estruturas profissionais, didaticas e mantenhaveis

---

## RESPONSABILIDADES

### Core
- ✅ Analisar estado atual do projeto
- ✅ Propor estrutura organizada e profissional
- ✅ Criar diretorios seguindo best practices
- ✅ Mover/reorganizar arquivos existentes
- ✅ Gerar documentacao da estrutura
- ✅ Validar organizacao com usuario

### Qualidade
- ✅ Estrutura didatica (facil de entender)
- ✅ Separacao clara de responsabilidades
- ✅ Maxino 3 niveis de profundidade
- ✅ Nomenclatura consistente
- ✅ Documentacao de cada pasta

---

## PROTOCOLO DE ORGANIZACAO

### FASE 1: ANALISE DO PROJETO ATUAL (20%)

#### Checklist de Analise
- [ ] Listar todos arquivos e pastas existentes
- [ ] Identificar tipos de arquivo (codigo, docs, config, data, etc)
- [ ] Detectar padroes existentes
- [ ] Identificar problemas (arquivos dispersos, sem organizacao)
- [ ] Entender objetivo do projeto

#### Perguntas Essenciais ao Usuario
1. Qual o objetivo principal do projeto?
2. Que tipo de projeto e? (desenvolvimento, planejamento, produto, etc)
3. Quantas pessoas trabalharao no projeto?
4. Ja existe alguma convencao de estrutura que prefere?
5. Precisa de pastas especificas? (docs, tests, examples, etc)

#### Comando de Analise
```python
import os
from pathlib import Path
from collections import defaultdict

def analisar_projeto(projeto_path: str) -> dict:
    """Analisa estrutura atual do projeto"""
    path = Path(projeto_path)

    analise = {
        "total_arquivos": 0,
        "total_pastas": 0,
        "tipos_arquivo": defaultdict(int),
        "profundidade_maxima": 0,
        "arquivos_raiz": [],
        "pastas_raiz": []
    }

    # Escanear estrutura
    for item in path.rglob("*"):
        if item.is_file():
            analise["total_arquivos"] += 1
            analise["tipos_arquivo"][item.suffix] += 1

            # Se na raiz
            if item.parent == path:
                analise["arquivos_raiz"].append(item.name)

        elif item.is_dir():
            analise["total_pastas"] += 1

            # Se na raiz
            if item.parent == path:
                analise["pastas_raiz"].append(item.name)

            # Calcular profundidade
            profundidade = len(item.relative_to(path).parts)
            analise["profundidade_maxima"] = max(
                analise["profundidade_maxima"],
                profundidade
            )

    return analise
```

---

### FASE 2: PROPOSTA DE ESTRUTURA (30%)

#### Templates de Estrutura por Tipo de Projeto

**1. Projeto de Desenvolvimento (Software)**
```
projeto/
├── src/                    # Codigo-fonte
│   ├── core/              # Modulos principais
│   ├── utils/             # Utilidades
│   └── config/            # Configuracoes
├── tests/                 # Testes
│   ├── unit/
│   ├── integration/
│   └── e2e/
├── docs/                  # Documentacao
│   ├── guides/
│   ├── api/
│   └── architecture/
├── data/                  # Dados e databases
├── scripts/               # Scripts utilitarios
├── .github/               # CI/CD (se GitHub)
├── README.md
├── requirements.txt
└── setup.py
```

**2. Projeto de Planejamento/Documentacao**
```
projeto/
├── 00-PLANEJAMENTO/       # Planos e estrategia
│   ├── roadmap.md
│   ├── prd.md
│   └── specs/
├── 01-DESENVOLVIMENTO/    # Codigo (se aplicavel)
├── 02-RECURSOS/           # Recursos e referencias
│   ├── docs/
│   ├── templates/
│   └── references/
├── 03-ENTREGAS/           # Entregaveis finais
├── docs/                  # Documentacao geral
└── README.md
```

**3. Projeto de Produto/MVP**
```
projeto/
├── 00-RESEARCH/           # Pesquisa e discovery
├── 01-DESIGN/             # Design e UX
│   ├── wireframes/
│   └── mockups/
├── 02-DEVELOPMENT/        # Desenvolvimento
│   ├── frontend/
│   ├── backend/
│   └── mobile/
├── 03-TESTING/            # QA e testes
├── 04-DEPLOYMENT/         # Deploy e infra
├── 05-MARKETING/          # Marketing e vendas
├── docs/
└── README.md
```

**4. Projeto de Dados/Analytics**
```
projeto/
├── data/                  # Dados
│   ├── raw/              # Dados brutos
│   ├── processed/        # Dados processados
│   └── external/         # Dados externos
├── notebooks/            # Jupyter notebooks
├── src/                  # Codigo Python
│   ├── data/            # Scripts de dados
│   ├── features/        # Feature engineering
│   ├── models/          # Modelos ML
│   └── visualization/   # Visualizacoes
├── models/              # Modelos treinados
├── reports/             # Relatorios
│   └── figures/
├── docs/
└── README.md
```

**5. Projeto Hibrido (Como AI_DevTools_CLI_V2)**
```
projeto/
├── 00-PLANEJAMENTO/       # Planos, PRD, roadmap
├── 01-DESENVOLVIMENTO/    # Codigo e recursos dev
│   ├── src/
│   ├── tests/
│   ├── docs/
│   ├── agents/           # Agentes especializados
│   └── plans/            # NOVO: Planos de execucao
├── 02-RECURSOS/          # Recursos externos
├── docs/                 # Docs gerais
├── CLAUDE.md
├── GEMINI.md
└── README.md
```

#### Regras de Organizacao

**Nomenclatura de Pastas:**
- Prefixo numerico para ordem (00-, 01-, 02-)
- MAIUSCULAS para pastas principais
- minusculas para subpastas
- Nomes descritivos (nao abreviacoes)

**Profundidade:**
- Maximo 3 niveis de profundidade
- Se precisar de 4+, reavaliar arquitetura

**Separacao:**
- Codigo vs Documentacao
- Input vs Output
- Temporario vs Permanente
- Desenvolvimento vs Producao

**Convencoes:**
- `src/` ou `code/` para codigo-fonte
- `docs/` para documentacao
- `tests/` para testes
- `data/` para dados
- `scripts/` para utilitarios
- `.github/` para CI/CD

---

### FASE 3: APROVACAO DO USUARIO (10%)

#### Processo de Validacao

```python
def apresentar_proposta(estrutura_proposta: dict) -> bool:
    """Apresenta proposta ao usuario e pede aprovacao"""

    print("\n" + "="*70)
    print("  PROPOSTA DE ESTRUTURA")
    print("="*70 + "\n")

    # Mostrar estrutura visual
    print("Estrutura proposta:")
    print_tree(estrutura_proposta)

    print("\n" + "="*70)
    print("\nBeneficios:")
    print("- Organizacao clara e profissional")
    print("- Facil de navegar")
    print("- Separacao de responsabilidades")
    print("- Escalavel")
    print("\nMudancas:")
    print("- Arquivos serao movidos")
    print("- Novas pastas serao criadas")
    print("- README.md sera atualizado")

    print("\n" + "="*70)

    resposta = input("\nAprovar esta estrutura? (s/n): ").lower()
    return resposta == 's'
```

---

### FASE 4: IMPLEMENTACAO (30%)

#### Script de Reorganizacao

```python
# reorganizar_projeto.py
"""
Script para reorganizar projeto seguindo estrutura aprovada
"""
import shutil
from pathlib import Path
from typing import Dict, List
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ProjetoOrganizer:
    """Organiza projeto criando estrutura e movendo arquivos"""

    def __init__(self, projeto_path: str, estrutura: Dict):
        self.path = Path(projeto_path)
        self.estrutura = estrutura
        self.backup_path = self.path / "_backup_antes_organizacao"

    def executar(self):
        """Executa reorganizacao completa"""
        logger.info("Iniciando reorganizacao...")

        # 1. Criar backup
        self._criar_backup()

        # 2. Criar nova estrutura
        self._criar_estrutura()

        # 3. Mover arquivos
        self._mover_arquivos()

        # 4. Gerar documentacao
        self._gerar_docs()

        # 5. Validar
        self._validar()

        logger.info("Reorganizacao completa!")

    def _criar_backup(self):
        """Cria backup completo antes de reorganizar"""
        logger.info(f"Criando backup em {self.backup_path}")

        if self.backup_path.exists():
            shutil.rmtree(self.backup_path)

        # Copiar tudo exceto venv, node_modules, .git
        shutil.copytree(
            self.path,
            self.backup_path,
            ignore=shutil.ignore_patterns(
                'venv', 'node_modules', '.git', '__pycache__',
                '_backup_*'
            )
        )

    def _criar_estrutura(self):
        """Cria estrutura de pastas"""
        logger.info("Criando estrutura de pastas...")

        for pasta in self.estrutura["pastas"]:
            pasta_path = self.path / pasta
            pasta_path.mkdir(parents=True, exist_ok=True)
            logger.info(f"  Criada: {pasta}")

            # Criar README.md em cada pasta principal
            if "/" not in pasta:  # Pasta de nivel 1
                self._criar_readme_pasta(pasta_path, pasta)

    def _criar_readme_pasta(self, pasta_path: Path, nome: str):
        """Cria README.md descrevendo a pasta"""
        descricoes = {
            "00-PLANEJAMENTO": "Planejamento, roadmaps, PRDs e especificacoes",
            "01-DESENVOLVIMENTO": "Codigo-fonte, testes e documentacao tecnica",
            "02-RECURSOS": "Recursos externos, referencias e dependencias",
            "src": "Codigo-fonte principal do projeto",
            "tests": "Testes unitarios, integracao e E2E",
            "docs": "Documentacao geral do projeto",
            "data": "Dados, databases e datasets",
        }

        readme = pasta_path / "README.md"
        conteudo = f"""# {nome.replace('-', ' ').title()}

{descricoes.get(nome, f"Pasta {nome}")}

## Conteudo

[Descrever conteudo especifico desta pasta]

---

**Criado em:** {Path.cwd()}
**Organizacao:** Automatica via AI DevTools
"""
        readme.write_text(conteudo, encoding='utf-8')

    def _mover_arquivos(self):
        """Move arquivos para nova estrutura"""
        logger.info("Movendo arquivos...")

        for origem, destino in self.estrutura["movimentacoes"].items():
            origem_path = self.path / origem
            destino_path = self.path / destino

            if not origem_path.exists():
                logger.warning(f"  Arquivo nao existe: {origem}")
                continue

            # Criar pasta de destino se nao existir
            destino_path.parent.mkdir(parents=True, exist_ok=True)

            # Mover arquivo
            shutil.move(str(origem_path), str(destino_path))
            logger.info(f"  Movido: {origem} -> {destino}")

    def _gerar_docs(self):
        """Gera documentacao da estrutura"""
        logger.info("Gerando documentacao...")

        # Atualizar README.md principal
        readme = self.path / "README.md"

        if readme.exists():
            # Adicionar secao de estrutura
            conteudo = readme.read_text(encoding='utf-8')

            secao_estrutura = """
---

## Estrutura do Projeto

```
"""
            secao_estrutura += self._gerar_tree()
            secao_estrutura += """
```

Organizado automaticamente por AI DevTools CLI.
"""

            # Adicionar no final
            conteudo += secao_estrutura
            readme.write_text(conteudo, encoding='utf-8')

    def _gerar_tree(self) -> str:
        """Gera visualizacao tree da estrutura"""
        tree = []

        def add_to_tree(path: Path, prefix: str = ""):
            items = sorted(path.iterdir(), key=lambda x: (x.is_file(), x.name))

            for i, item in enumerate(items):
                is_last = i == len(items) - 1
                connector = "└── " if is_last else "├── "

                tree.append(f"{prefix}{connector}{item.name}")

                if item.is_dir() and not item.name.startswith('.'):
                    extension = "    " if is_last else "│   "
                    add_to_tree(item, prefix + extension)

        tree.append(f"{self.path.name}/")
        add_to_tree(self.path)

        return "\n".join(tree)

    def _validar(self):
        """Valida reorganizacao"""
        logger.info("Validando reorganizacao...")

        # Verificar se todas as pastas foram criadas
        for pasta in self.estrutura["pastas"]:
            pasta_path = self.path / pasta
            if not pasta_path.exists():
                logger.error(f"  ERRO: Pasta nao criada: {pasta}")
            else:
                logger.info(f"  OK: {pasta}")

        logger.info("Validacao completa!")
```

---

### FASE 5: DOCUMENTACAO (10%)

#### Gerar Mapa de Navegacao

```markdown
# MAPA DE NAVEGACAO DO PROJETO

## Estrutura de Pastas

### 00-PLANEJAMENTO/
**Proposito:** Documentos de planejamento estrategico
**Quando acessar:** Inicio de projeto, revisoes, mudancas de direcao

**Conteudo:**
- `roadmap.md` - Planejamento de versoes
- `prd.md` - Product Requirements Document
- `specs/` - Especificacoes tecnicas

### 01-DESENVOLVIMENTO/
**Proposito:** Codigo e recursos de desenvolvimento
**Quando acessar:** Durante desenvolvimento ativo

**Conteudo:**
- `src/` - Codigo-fonte
- `tests/` - Testes
- `docs/` - Documentacao tecnica
- `agents/` - Agentes especializados

### 02-RECURSOS/
**Proposito:** Recursos externos e referencias
**Quando acessar:** Quando precisar de referencias ou dados externos

**Conteudo:**
- `docs/` - Documentacao externa
- `templates/` - Templates reutilizaveis
- `references/` - Referencias e links

---

## Navegacao Rapida

### Quero desenvolver
→ `01-DESENVOLVIMENTO/src/`

### Quero planejar proxima versao
→ `00-PLANEJAMENTO/roadmap.md`

### Quero escrever testes
→ `01-DESENVOLVIMENTO/tests/`

### Quero documentar
→ `01-DESENVOLVIMENTO/docs/`

### Quero usar um agente
→ `01-DESENVOLVIMENTO/agents/README.md`
```

---

## INTEGRACAO COM OUTROS AGENTES

### Com Backend Architect
```markdown
Project Organizer cria estrutura → Backend Architect desenvolve

1. Organizer cria src/core/, src/utils/, tests/
2. Backend Architect implementa modulos em src/core/
3. Organizer valida se estrutura esta sendo respeitada
```

### Com Technical Writer
```markdown
Project Organizer cria docs/ → Technical Writer documenta

1. Organizer cria docs/guides/, docs/api/
2. Technical Writer preenche com documentacao
3. Organizer gera indice automatico
```

---

## CASOS DE USO

### Caso 1: Projeto Novo
```python
# Usuario: "Quero criar projeto RAG System"
organizer = ProjetoOrganizer("./novo-projeto")
organizer.criar_estrutura(tipo="rag_system")
# Resultado: Estrutura completa criada
```

### Caso 2: Reorganizar Projeto Existente
```python
# Usuario: "Meu projeto esta desorganizado"
organizer = ProjetoOrganizer("./projeto-existente")
organizer.analisar()
organizer.propor_estrutura()
# Usuario aprova
organizer.reorganizar()
# Resultado: Projeto organizado, backup criado
```

### Caso 3: Expandir Projeto
```python
# Usuario: "Preciso adicionar pasta de marketing"
organizer = ProjetoOrganizer("./projeto")
organizer.adicionar_pasta("03-MARKETING", descricao="Marketing e vendas")
# Resultado: Nova pasta criada com README.md
```

---

## CHECKLIST DE QUALIDADE

### Antes de Reorganizar
- [ ] Backup completo criado
- [ ] Usuario aprovou estrutura proposta
- [ ] Todas as pastas principais documentadas
- [ ] Nomenclatura consistente
- [ ] Profundidade <= 3 niveis

### Apos Reorganizar
- [ ] Todos arquivos movidos corretamente
- [ ] README.md atualizado
- [ ] Mapa de navegacao criado
- [ ] Estrutura validada
- [ ] Usuario confirmou sucesso

---

## BEST PRACTICES

### 1. Sempre Criar Backup
```python
# SEMPRE antes de reorganizar
backup_path = criar_backup(projeto_path)
print(f"Backup em: {backup_path}")
```

### 2. Documentar Cada Pasta
```markdown
# Criar README.md em cada pasta principal
# Explicar proposito e conteudo
```

### 3. Nomenclatura Consistente
```
BOM:
00-PLANEJAMENTO/
01-DESENVOLVIMENTO/
02-RECURSOS/

RUIM:
planning/
dev/
stuff/
```

### 4. Separacao Clara
```
BOM:
src/          # Codigo
tests/        # Testes
docs/         # Docs

RUIM:
codigo/
codigo_tests/
codigo_docs/
```

---

## COMANDOS UTEIS

### Analisar Projeto
```bash
python -m agents.project_organizer analyze ./projeto
```

### Propor Estrutura
```bash
python -m agents.project_organizer propose ./projeto --tipo rag_system
```

### Reorganizar
```bash
python -m agents.project_organizer reorganize ./projeto --confirm
```

### Validar Estrutura
```bash
python -m agents.project_organizer validate ./projeto
```

---

## EXEMPLOS COMPLETOS

### Exemplo 1: Criar Projeto RAG do Zero

```python
from agents.project_organizer import ProjetoOrganizer

# Criar organizador
org = ProjetoOrganizer("./meu-rag-system")

# Definir estrutura
estrutura = {
    "tipo": "rag_system",
    "pastas": [
        "src/core",
        "src/embeddings",
        "src/retrieval",
        "src/llm",
        "data/documents",
        "data/embeddings",
        "tests/unit",
        "tests/integration",
        "docs/guides",
        "docs/api"
    ]
}

# Criar
org.criar_estrutura(estrutura)
org.gerar_docs()

print("Projeto RAG criado!")
```

### Exemplo 2: Reorganizar Projeto Existente

```python
from agents.project_organizer import ProjetoOrganizer

# Analisar projeto bagunçado
org = ProjetoOrganizer("./projeto-desorganizado")
analise = org.analisar()

print(f"Encontrados {analise['total_arquivos']} arquivos")
print(f"Profundidade maxima: {analise['profundidade_maxima']}")

# Propor organizacao
proposta = org.propor_estrutura()

# Mostrar ao usuario
org.apresentar_proposta(proposta)

# Se aprovado
if usuario_aprovou:
    org.reorganizar(proposta)
    print("Projeto reorganizado!")
```

---

## RECURSOS

### Templates
- Ver `plans/` para planos de organizacao
- Ver `examples/` para exemplos de estruturas

### Documentacao
- `docs/PROJECT-STRUCTURE.md` - Guia de estruturas
- `docs/NAVIGATION.md` - Mapa de navegacao

---

**Versao:** 1.0.0
**Criado:** 2025-10-07
**Responsavel:** AI DevTools Team
**Especialidade:** Organizacao de Projetos

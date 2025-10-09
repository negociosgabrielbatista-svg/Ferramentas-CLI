# Git Workflow - V2.0 Professional

**Versão:** 2.0.0
**Data:** 2025-10-09
**Estratégia:** GitFlow Adaptado para V2
**Status:** PLANEJAMENTO

---

## 🎯 Objetivo

Estabelecer workflow Git profissional para desenvolvimento da V2.0, suportando:
- Desenvolvimento paralelo de múltiplas features
- Integração contínua (CI)
- Releases controlados
- Hotfixes rápidos
- Colaboração eficiente

---

## 🌳 Estrutura de Branches

### Branches Permanentes

#### `main`
- **Propósito**: Production-ready code
- **Proteção**: ✅ Branch protegida
- **Merge**: Apenas via Pull Request aprovado
- **Tags**: Todas as releases (v1.0.0, v2.0.0, etc)
- **Deploy**: Automático para produção (futuramente)

#### `develop`
- **Propósito**: Integration branch para V2
- **Base**: v1.0.0 (tag)
- **Merge**: Features completas e testadas
- **CI**: Testes automáticos em cada push
- **Deploy**: Staging environment (futuramente)

---

### Branches Temporárias

#### Feature Branches: `feature/*`
Formato: `feature/<nome-descritivo>`

**Exemplos:**
```
feature/v2-mcp-server
feature/v2-semantic-search
feature/v2-analytics-dashboard
feature/v2-learning-engine
feature/v2-memory-system
```

**Workflow:**
```bash
# Criar feature
git checkout develop
git pull origin develop
git checkout -b feature/v2-mcp-server

# Desenvolver...
git add .
git commit -m "feat(mcp): implement basic MCP server structure"

# Push
git push origin feature/v2-mcp-server

# Criar PR para develop
gh pr create --base develop --head feature/v2-mcp-server
```

**Regras:**
- Base: `develop`
- Merge para: `develop`
- Lifespan: 1-2 semanas máximo
- Delete após merge

---

#### Release Branches: `release/*`
Formato: `release/v<major>.<minor>.<patch>`

**Exemplos:**
```
release/v2.0.0-rc1
release/v2.0.0-rc2
release/v2.0.0
```

**Workflow:**
```bash
# Criar release candidate
git checkout develop
git checkout -b release/v2.0.0-rc1

# Bump version, update CHANGELOG
# Fix last-minute bugs
# Update docs

# Merge para main E develop
git checkout main
git merge --no-ff release/v2.0.0-rc1
git tag -a v2.0.0 -m "Release v2.0.0"

git checkout develop
git merge --no-ff release/v2.0.0-rc1

# Delete branch
git branch -d release/v2.0.0-rc1
```

**Regras:**
- Base: `develop`
- Merge para: `main` + `develop`
- Apenas bugfixes
- Lifespan: 1 semana máximo

---

#### Hotfix Branches: `hotfix/*`
Formato: `hotfix/<bug-description>`

**Exemplos:**
```
hotfix/v2.0.1-mcp-connection-leak
hotfix/v2.0.2-search-timeout
```

**Workflow:**
```bash
# Criar hotfix
git checkout main
git checkout -b hotfix/v2.0.1-mcp-connection-leak

# Fix bug
git commit -m "fix(mcp): close MCP connections properly"

# Merge para main E develop
git checkout main
git merge --no-ff hotfix/v2.0.1-mcp-connection-leak
git tag -a v2.0.1 -m "Hotfix v2.0.1 - MCP connection leak"

git checkout develop
git merge --no-ff hotfix/v2.0.1-mcp-connection-leak

# Delete branch
git branch -d hotfix/v2.0.1-mcp-connection-leak
```

**Regras:**
- Base: `main`
- Merge para: `main` + `develop`
- Apenas critical bugs
- Lifespan: 1-2 dias máximo

---

## 📋 Convenções de Commit

### Formato
```
<type>(<scope>): <subject>

[optional body]

[optional footer]
```

### Types
- `feat`: Nova feature
- `fix`: Bug fix
- `docs`: Documentação
- `style`: Formatação, whitespace
- `refactor`: Refatoração de código
- `perf`: Melhorias de performance
- `test`: Adicionar/corrigir testes
- `chore`: Manutenção, build, CI
- `ci`: CI/CD changes
- `build`: Build system changes

### Scopes (V2)
- `mcp`: MCP Server
- `search`: Semantic Search
- `analytics`: Analytics Dashboard
- `learning`: Learning Engine
- `memory`: Memory System
- `api`: API changes
- `cli`: CLI changes
- `core`: Core modules
- `docs`: Documentation
- `tests`: Tests

### Exemplos
```bash
feat(mcp): implement handoff protocol between Claude and Gemini
fix(search): resolve ChromaDB connection timeout
docs(api): add MCP server API documentation
perf(learning): optimize feedback processing with caching
test(memory): add comprehensive tests for persistent storage
chore(ci): setup GitHub Actions for automated testing
```

---

## 🔄 Workflow Completo V2

### Fase 1: Preparação (Semana 1)

```bash
# 1. Criar branch develop a partir de v1.0.0
git checkout -b develop v1.0.0
git push origin develop

# 2. Proteger branches no GitHub
# Settings → Branches → Add rule
# - main: require PR, require reviews (2), require CI
# - develop: require PR, require CI

# 3. Configurar PR template
mkdir -p .github
# Criar PULL_REQUEST_TEMPLATE.md
```

---

### Fase 2: Desenvolvimento de Features (Semanas 2-5)

```bash
# Cada feature em paralelo:

# Feature 1: MCP Server (Dev 1)
git checkout develop
git checkout -b feature/v2-mcp-server
# ... desenvolver
git push origin feature/v2-mcp-server
gh pr create --base develop

# Feature 2: Semantic Search (Dev 2)
git checkout develop
git checkout -b feature/v2-semantic-search
# ... desenvolver
git push origin feature/v2-semantic-search
gh pr create --base develop

# Feature 3: Analytics (Dev 3)
git checkout develop
git checkout -b feature/v2-analytics-dashboard
# ... desenvolver
git push origin feature/v2-analytics-dashboard
gh pr create --base develop

# Merge conforme aprovação
```

---

### Fase 3: Integration Testing (Semana 6)

```bash
# Desenvolver em develop
git checkout develop
git pull origin develop

# Rodar testes completos
pytest tests/ --cov=src --cov-report=html
# Validar E2E
pytest tests/e2e/ -v

# Corrigir bugs de integração
git commit -m "fix(integration): resolve MCP + Search conflicts"
```

---

### Fase 4: Release Candidate (Semana 7)

```bash
# Criar RC1
git checkout develop
git checkout -b release/v2.0.0-rc1

# Atualizar version
# Atualizar CHANGELOG.md
# Rodar testes finais
# Documentação de release

git push origin release/v2.0.0-rc1
gh pr create --base main --title "Release v2.0.0 RC1"

# Após aprovação
git checkout main
git merge --no-ff release/v2.0.0-rc1
git tag -a v2.0.0-rc1 -m "Release Candidate 1 for v2.0.0"
git push origin main --tags

# Merge de volta para develop
git checkout develop
git merge --no-ff release/v2.0.0-rc1
```

---

### Fase 5: Final Release (Semana 8)

```bash
# Se RC1 estável, criar release final
git checkout release/v2.0.0-rc1
git checkout -b release/v2.0.0

# Remover RC sufixo
# Atualizar docs

git push origin release/v2.0.0
gh pr create --base main --title "Release v2.0.0 - Professional"

# Após aprovação
git checkout main
git merge --no-ff release/v2.0.0
git tag -a v2.0.0 -m "Release v2.0.0 - Professional Edition"
git push origin main --tags

# Merge de volta
git checkout develop
git merge --no-ff release/v2.0.0

# Cleanup
git branch -d release/v2.0.0-rc1
git branch -d release/v2.0.0
```

---

## 🚨 Hotfix Workflow

### Cenário: Bug crítico em production

```bash
# 1. Criar hotfix a partir de main
git checkout main
git checkout -b hotfix/v2.0.1-critical-bug

# 2. Fix bug
# ... código
git commit -m "fix(mcp): prevent connection leak in handoff"

# 3. Testar
pytest tests/unit/test_mcp_integration.py -v

# 4. Merge para main
git checkout main
git merge --no-ff hotfix/v2.0.1-critical-bug
git tag -a v2.0.1 -m "Hotfix v2.0.1 - MCP connection leak"
git push origin main --tags

# 5. Merge para develop
git checkout develop
git merge --no-ff hotfix/v2.0.1-critical-bug
git push origin develop

# 6. Cleanup
git branch -d hotfix/v2.0.1-critical-bug
```

---

## 📊 Regras de Merge

### Para `main`
- ✅ Todos os testes passando (unit + integration + e2e)
- ✅ Coverage >= 95%
- ✅ Zero warnings
- ✅ PR aprovado por 2 reviewers
- ✅ CI/CD pipeline verde
- ✅ Documentação atualizada

### Para `develop`
- ✅ Testes relacionados passando
- ✅ Coverage não diminui
- ✅ PR aprovado por 1 reviewer
- ✅ CI pipeline verde
- ✅ Conflitos resolvidos

---

## 🔐 Branch Protection Rules

### `main`
```yaml
Require pull request reviews: 2
Require status checks: true
  - ci/tests
  - ci/coverage
  - ci/lint
Require branches up to date: true
Require linear history: false (allow merge commits)
Allow force pushes: false
Allow deletions: false
```

### `develop`
```yaml
Require pull request reviews: 1
Require status checks: true
  - ci/tests
  - ci/lint
Require branches up to date: true
Allow force pushes: false
Allow deletions: false
```

---

## 📝 PR Guidelines

### Checklist (incluir em todo PR)
```markdown
## Changes
- [ ] Descrição clara das mudanças
- [ ] Links para issues relacionadas

## Testing
- [ ] Testes unitários adicionados/atualizados
- [ ] Testes de integração (se aplicável)
- [ ] Testes E2E (se aplicável)
- [ ] Coverage >= 95%

## Documentation
- [ ] README atualizado
- [ ] CHANGELOG atualizado
- [ ] Docstrings atualizadas
- [ ] Comentários em código complexo

## Code Quality
- [ ] Lint passing
- [ ] Type hints adicionados
- [ ] No warnings
- [ ] Seguindo padrões do projeto
```

---

## 🎯 Timeline V2

```mermaid
gantt
    title V2.0 Development Timeline
    dateFormat  YYYY-MM-DD
    section Preparação
    Setup develop branch           :2025-10-10, 2d
    Configure CI/CD               :2025-10-12, 3d

    section Features
    MCP Server                    :2025-10-15, 14d
    Semantic Search               :2025-10-15, 14d
    Analytics Dashboard           :2025-10-22, 14d
    Learning Engine               :2025-10-22, 14d

    section Integration
    Integration Testing           :2025-11-05, 7d
    Bug Fixes                     :2025-11-12, 7d

    section Release
    RC1                          :2025-11-19, 7d
    Final Release                :2025-11-26, 7d
```

---

## 🛠️ Tools e Automation

### GitHub Actions (CI/CD)
```yaml
# .github/workflows/ci.yml
name: CI

on:
  push:
    branches: [ develop, main ]
  pull_request:
    branches: [ develop, main ]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.10'
      - name: Install dependencies
        run: pip install -e .[dev]
      - name: Run tests
        run: pytest tests/ --cov=src --cov-report=xml
      - name: Upload coverage
        uses: codecov/codecov-action@v3
```

### Pre-commit Hooks
```yaml
# .pre-commit-config.yaml
repos:
  - repo: https://github.com/psf/black
    rev: 23.3.0
    hooks:
      - id: black
  - repo: https://github.com/pycqa/flake8
    rev: 6.0.0
    hooks:
      - id: flake8
  - repo: https://github.com/pre-commit/mirrors-mypy
    rev: v1.3.0
    hooks:
      - id: mypy
```

---

## 📚 Referências

- [GitFlow](https://nvie.com/posts/a-successful-git-branching-model/)
- [Conventional Commits](https://www.conventionalcommits.org/)
- [Semantic Versioning](https://semver.org/)
- [GitHub Flow](https://docs.github.com/en/get-started/quickstart/github-flow)

---

**Criado por:** Claude Code (Elite System Architect)
**Data:** 2025-10-09
**Versão:** 1.0.0
**Próxima Revisão:** Após primeira feature merge

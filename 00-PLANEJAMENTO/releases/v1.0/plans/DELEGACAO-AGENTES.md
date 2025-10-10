# DELEGAÇÃO DE AGENTES POR FASE (v2.0 - Híbrido)

**Versão**: 2.0.0
**Data**: 2025-10-07
**Propósito**: Matriz completa de delegação com a nova estrutura de equipe híbrida.

---

## 🎯 MATRIZ COMPLETA: FASE × AGENTE (REVISADA)

| Fase | Agente Principal | Agentes Suporte | Arquivos a Criar | Tempo |
|---|---|---|---|---|
| **0: Setup** | **DevOps Engineer** | Tech Lead | requirements.txt, setup.py | 4h |
| **1: Analisador** | **Backend Developer** | Tech Lead, QA Engineer | analisador_projeto.py, testes | 12h |
| **1.5: Organizador** | **Project Organizer** | Tech Lead, QA Engineer, Technical Writer | 6 módulos + testes | 12h |
| **2: Geradores** | **Backend Developer** | Tech Lead, Technical Writer, QA Engineer | 2 geradores + 10 templates | 16h |
| **3: DIS** | **Database Admin** | Backend Developer, DevOps Engineer | dis_integration.py, testes | 8h |
| **4: CLI** | **Frontend Developer** | Tech Lead, UX/UI Designer, Backend Developer | auto_configurador.py completo | 12h |
| **5: Docs** | **Technical Writer** | Tech Lead, Product Owner | README, guias, docs | 8h |
| **6: Testes** | **QA Engineer** | DevOps Engineer | Suite E2E, benchmarks | 8h |

---

## 📋 FASE 0: SETUP

### 🤖 Agente Principal
**[DevOps Engineer](../agents/agent-devops-engineer.md)**

### 📝 Responsabilidades
1. ✅ Criar ambiente virtual e configurar dependências (`requirements.txt`).
2. ✅ Criar e configurar `setup.py`.
3. ✅ Copiar e validar o banco de dados DIS.
4. ✅ Instalar o projeto em modo de desenvolvimento e validar a instalação.

### ⏭️ Handoff para Próxima Fase
- **Para:** Tech Lead e Backend Developer.
- **Contexto:** "Ambiente de desenvolvimento pronto e validado. Dependências instaladas e DIS acessível."

---

## 📋 FASE 1: ANALISADOR DE PROJETO

### 🤖 Agente Principal
**[Backend Developer](../agents/agent-backend-developer.md)**

### 🤖 Agentes Suporte
- **[Tech Lead](../agents/agent-tech-lead.md):** Fornece arquitetura e realiza code review.
- **[QA Engineer](../agents/agent-qa-engineer.md):** Cria e valida os testes.

### 📝 Responsabilidades
- **Backend Developer:** Implementar `analisador_projeto.py` conforme a arquitetura do Tech Lead.
- **QA Engineer:** Criar `test_analisador.py` e garantir coverage > 80%.

### ⏭️ Handoff para Próxima Fase
- **De:** Backend Developer
- **Para:** Project Organizer e Tech Lead.
- **Contexto:** "Módulo analisador de projeto implementado e testado. Detecta stack com sucesso."

---

## 📋 FASE 1.5: ORGANIZADOR DE PROJETOS

### 🤖 Agente Principal
**[Project Organizer](../agents/agent-project-organizer.md)**

### 🤖 Agentes Suporte
- **[Tech Lead](../agents/agent-tech-lead.md):** Supervisiona a arquitetura dos 6 módulos.
- **[QA Engineer](../agents/agent-qa-engineer.md):** Testa os módulos, a integração e o rollback.
- **[Technical Writer](../agents/agent-technical-writer.md):** Documenta a feature.

### 📝 Responsabilidades
- **Project Organizer:** Implementar os 6 módulos da feature de organização.
- **QA Engineer:** Criar testes unitários e de integração, com foco no backup e rollback.

### ⏭️ Handoff para Próxima Fase
- **De:** Project Organizer
- **Para:** Tech Lead e Backend Developer.
- **Contexto:** "Feature de organização de projetos finalizada e integrada à CLI."

---

## 📋 FASE 2: GERADORES DE CONFIG

### 🤖 Agente Principal
**[Backend Developer](../agents/agent-backend-developer.md)**

### 🤖 Agentes Suporte
- **[Tech Lead](../agents/agent-tech-lead.md):** Revisa a lógica de geração.
- **[Technical Writer](../agents/agent-technical-writer.md):** Cria e fornece os templates Markdown.
- **[QA Engineer](../agents/agent-qa-engineer.md):** Testa a substituição de variáveis e a geração dos arquivos.

### 📝 Responsabilidades
- **Technical Writer:** Criar os 10 templates de configuração.
- **Backend Developer:** Implementar `gerador_claude.py` e `gerador_gemini.py`.

### ⏭️ Handoff para Próxima Fase
- **De:** Backend Developer
- **Para:** Database Administrator e Tech Lead.
- **Contexto:** "Módulos geradores de configuração finalizados e testados."

---

## 📋 FASE 3: DIS INTEGRATION

### 🤖 Agente Principal
**[Database Administrator](../agents/agent-database-administrator.md)**

### 🤖 Agentes Suporte
- **[Backend Developer](../agents/agent-backend-developer.md):** Integra a lógica do DIS no workflow.
- **[DevOps Engineer](../agents/agent-devops-engineer.md):** Analisa e otimiza a performance das queries.

### 📝 Responsabilidades
- **Database Administrator:** Implementar `dis_integration.py` com consultas otimizadas e cache.
- **DevOps Engineer:** Realizar profiling das queries e sugerir otimizações.

### ⏭️ Handoff para Próxima Fase
- **De:** Database Administrator
- **Para:** Frontend Developer e Tech Lead.
- **Contexto:** "Integração com DIS finalizada. Consultas performáticas e disponíveis para a CLI."

---

## 📋 FASE 4: CLI INTERFACE

### 🤖 Agente Principal
**[Frontend Developer](../agents/agent-frontend-developer.md)**

### 🤖 Agentes Suporte
- **[Tech Lead](../agents/agent-tech-lead.md):** Supervisiona a orquestração dos módulos.
- **[UX/UI Designer](../agents/agent-ux-ui-designer.md):** Fornece os designs e a experiência de interação.
- **[Backend Developer](../agents/agent-backend-developer.md):** Ajuda na integração da UI com o core.

### 📝 Responsabilidades
- **Frontend Developer:** Implementar o `auto_configurador.py`, orquestrando todos os módulos e criando uma UI rica com Rich.

### ⏭️ Handoff para Próxima Fase
- **De:** Frontend Developer
- **Para:** Technical Writer e Product Owner.
- **Contexto:** "Interface da CLI finalizada e workflow E2E funcional."

---

## 📋 FASE 5: DOCUMENTAÇÃO

### 🤖 Agente Principal
**[Technical Writer](../agents/agent-technical-writer.md)**

### 🤖 Agentes Suporte
- **[Tech Lead](../agents/agent-tech-lead.md):** Revisa a precisão técnica da documentação.
- **[Product Owner](../agents/agent-product-owner.md):** Valida se a documentação atende às necessidades do usuário.

### 📝 Responsabilidades
- **Technical Writer:** Criar e/ou atualizar toda a documentação do projeto: README principal, guias de uso, documentação de arquitetura e docstrings.

### ⏭️ Handoff para Próxima Fase
- **De:** Technical Writer
- **Para:** QA Engineer.
- **Contexto:** "Documentação finalizada e pronta para a fase de validação final."

---

## 📋 FASE 6: TESTES E VALIDAÇÃO

### 🤖 Agente Principal
**[QA Engineer](../agents/agent-qa-engineer.md)**

### 🤖 Agentes Suporte
- **[DevOps Engineer](../agents/agent-devops-engineer.md):** Cria benchmarks de performance e realiza auditoria de segurança.

### 📝 Responsabilidades
- **QA Engineer:** Criar e executar a suíte de testes E2E, validar o coverage total e realizar smoke tests.
- **DevOps Engineer:** Gerar relatórios de performance e segurança.

### 🎉 MVP COMPLETO!
Após completar a FASE 6, o MVP V1.0 estará 100% pronto.

---

## 🔄 FLUXO DE HANDOFF (EXEMPLO REVISADO)

```markdown
**DE:** Backend Developer
**PARA:** QA Engineer
**DATA:** 2025-10-07

**CONTEXTO:**
Implementação do `analisador_projeto.py` (FASE 1) finalizada, conforme arquitetura definida pelo Tech Lead. Testes unitários básicos foram criados.

**ARQUIVOS CRIADOS/MODIFICADOS:**
- `src/core/analisador_projeto.py`
- `tests/unit/test_analisador.py`

**PRÓXIMOS PASSOS:**
QA Engineer deve expandir a suíte de testes, validar edge cases e garantir que o coverage seja > 80%.

**PROBLEMAS CONHECIDOS:**
Nenhum.

**VALIDAÇÃO DO DEV:**
✅ Testes unitários básicos passando.
```

---

**Criado por**: AI DevTools Team (Refatorado por Gemini)
**Última atualização**: 2025-10-07
**Versão**: 2.0.0

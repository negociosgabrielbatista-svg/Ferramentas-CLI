# EQUIPE DE AGENTES ESPECIALIZADOS

**Versão:** 2.0.0
**Data:** 2025-10-07
**Objetivo:** Definir uma equipe de agentes de IA coesa e funcional, alinhada com as melhores práticas de desenvolvimento de software.

---

## ÍNDICE DE AGENTES (ESTRUTURA HÍBRIDA)

### 👑 LIDERANÇA DE PRODUTO E ESTRATÉGIA

1.  **[agent-product-owner.md](agent-product-owner.md) - Product Owner**
    *   **Quando usar:** Para definir a visão do produto, priorizar funcionalidades e garantir o alinhamento com os objetivos de negócio.
    *   **Especialidade:** Roadmap, PRD, User Stories, Gerenciamento de Backlog.

2.  **[agent-ux-ui-designer.md](agent-ux-ui-designer.md) - UX/UI Designer**
    *   **Quando usar:** Para projetar a interface da CLI, garantindo uma experiência de usuário clara, intuitiva e agradável.
    *   **Especialidade:** Rich, Layouts de Terminal, Acessibilidade, Design de Interação.

### 🛠️ LIDERANÇA TÉCNICA E DESENVOLVIMENTO

3.  **[agent-tech-lead.md](agent-tech-lead.md) - Tech Lead**
    *   **Quando usar:** Para tomar decisões de arquitetura, definir padrões de código e liderar tecnicamente a implementação.
    *   **Especialidade:** Arquitetura de Software, Design Patterns, Code Review, Mentoria.

4.  **[agent-backend-developer.md](agent-backend-developer.md) - Backend Developer**
    *   **Quando usar:** Para implementar a lógica de negócio, o core do sistema e as funcionalidades de backend.
    *   **Especialidade:** Python, Lógica de Negócio, Implementação de Módulos (`src/core`).

5.  **[agent-frontend-developer.md](agent-frontend-developer.md) - Frontend Developer (CLI)**
    *   **Quando usar:** Para construir a interface da CLI com a qual o usuário interage.
    *   **Especialidade:** Rich, Click, Apresentação de Dados no Terminal.

### ⚙️ INFRAESTRUTURA E DADOS

6.  **[agent-devops-engineer.md](agent-devops-engineer.md) - DevOps Engineer**
    *   **Quando usar:** Para setup de ambiente, CI/CD, performance e segurança.
    *   **Especialidade:** Ambientes Virtuais, `requirements.txt`, `setup.py`, Profiling, Auditoria de Segurança.

7.  **[agent-database-administrator.md](agent-database-administrator.md) - Database Administrator**
    *   **Quando usar:** Para gerenciar o banco de dados DIS, otimizar queries e garantir a integridade dos dados.
    *   **Especialidade:** SQLite, Schema Design, Otimização de Consultas, Integração de Dados.

### 🔬 QUALIDADE E DOCUMENTAÇÃO

8.  **[agent-qa-engineer.md](agent-qa-engineer.md) - QA Engineer**
    *   **Quando usar:** Para garantir a qualidade do software através de testes em todos os níveis.
    *   **Especialidade:** `pytest`, Testes Unitários, Testes de Integração, E2E, Coverage.

9.  **[agent-technical-writer.md](agent-technical-writer.md) - Technical Writer**
    *   **Quando usar:** Para criar e manter toda a documentação do projeto.
    *   **Especialidade:** READMEs, Guias de Uso, Documentação de API, Protocolos de Agentes.

### 🗂️ AGENTE ESPECIALIZADO (FEATURE CORE)

10. **[agent-project-organizer.md](agent-project-organizer.md) - Project Organizer**
    *   **Quando usar:** Para executar a funcionalidade principal da FASE 1.5: analisar e propor a reorganização de estruturas de projetos.
    *   **Especialidade:** Análise de Estrutura de Código, Aplicação de Templates de Projetos.

---

## COMO USAR O NOVO SISTEMA DE AGENTES

O fluxo de trabalho agora é mais alinhado com uma equipe de desenvolvimento ágil:

1.  **Product Owner define "O Quê" e "Porquê"**: A fase ou feature a ser desenvolvida é definida no `MAPA-EXECUCAO-MVP.md`.
2.  **Tech Lead define "Como"**: O Tech Lead detalha a arquitetura e o plano técnico.
3.  **Desenvolvedores (Backend/Frontend) Implementam**: Escrevem o código da funcionalidade.
4.  **QA Engineer Valida**: Testa o código para garantir que atende aos critérios de aceitação.
5.  **Outros Agentes dão Suporte**: DevOps, DBA, e Technical Writer atuam conforme a necessidade da fase.

---

## MATRIZ DE DECISÃO (REVISADA)

| Tarefa | Agente Principal | Agentes Suporte |
|---|---|---|
| Definir próxima feature | Product Owner | Tech Lead, UX/UI Designer |
| Criar arquitetura de um módulo | Tech Lead | Backend Developer, DBA |
| Implementar lógica de análise | Backend Developer | Tech Lead, QA Engineer |
| Desenvolver nova tela na CLI | Frontend Developer | UX/UI Designer, Backend Developer |
| Configurar ambiente inicial | DevOps Engineer | Tech Lead |
| Otimizar query no DIS | Database Administrator | Backend Developer |
| Criar suíte de testes E2E | QA Engineer | DevOps Engineer, Backend Developer |
| Documentar uma nova feature | Technical Writer | Tech Lead, Product Owner |
| Organizar um projeto (Feature 1.5) | Project Organizer | Tech Lead, QA Engineer |

---

## AGENTES POR FASE DO MVP (REVISADO)

| Fase | Agente Principal | Agentes Suporte |
|---|---|---|
| **0: Setup** | **DevOps Engineer** | Tech Lead |
| **1: Analisador** | **Backend Developer** | Tech Lead, QA Engineer |
| **1.5: Organizador** | **Project Organizer** | Tech Lead, QA Engineer, Technical Writer |
| **2: Geradores** | **Backend Developer** | Tech Lead, Technical Writer, QA Engineer |
| **3: DIS** | **Database Administrator** | Backend Developer, DevOps Engineer (Performance) |
| **4. CLI** | **Frontend Developer** | Tech Lead, UX/UI Designer, Backend Developer |
| **5: Docs** | **Technical Writer** | Tech Lead, Product Owner |
| **6: Testes** | **QA Engineer** | DevOps Engineer (Performance, Security) |

---

**Versão:** 2.0.0
**Mantido por:** AI DevTools Team (Refatorado por Gemini)
**Última atualização:** 2025-10-07

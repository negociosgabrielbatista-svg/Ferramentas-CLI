# PLANS - SISTEMA DE NAVEGAÇÃO E PLANEJAMENTO

**Versão**: 1.0.0
**Data**: 2025-10-07
**Propósito**: Hub central de navegação para todo o planejamento e execução do projeto

---

## 🎯 VISÃO GERAL

Esta pasta contém o **sistema de navegação integrado** que conecta:
- 📋 Planejamento estratégico (00-PLANEJAMENTO/)
- 💻 Desenvolvimento e execução (01-DESENVOLVIMENTO/)
- 🤖 Agentes especializados (agents/)
- 📊 Fases do MVP (PLANO-MVP-V1.0-INTEGRADO-FINAL.md)

---

## 🗂️ ESTRUTURA DE NAVEGAÇÃO

```
plans/
├── README.md                           # Este arquivo (hub central)
├── SIDEBAR-NAVEGACAO-COMPLETA.md       # Navegação visual completa
├── MAPA-EXECUCAO-MVP.md                # Roadmap de execução por fase
├── DELEGACAO-AGENTES.md                # Matriz de delegação por fase
└── FEATURE-PROJECT-ORGANIZATION.md     # Feature: Organização de Projetos
```

---

## 📚 GUIAS DE NAVEGAÇÃO

### 1. 🧭 [SIDEBAR-NAVEGACAO-COMPLETA.md](SIDEBAR-NAVEGACAO-COMPLETA.md)
**Use quando**: Precisar navegar por todo o projeto
**Contém**:
- Links para todos os documentos principais
- Estrutura hierárquica completa
- Atalhos rápidos por tipo de tarefa
- Navegação PLANEJAMENTO → DESENVOLVIMENTO → EXECUÇÃO

### 2. 🗺️ [MAPA-EXECUCAO-MVP.md](MAPA-EXECUCAO-MVP.md)
**Use quando**: Executar o MVP fase por fase
**Contém**:
- Checklist de cada fase (0 a 6)
- Arquivos a criar por fase
- Comandos a executar
- Critérios de aceitação
- Próximos passos automáticos

### 3. 🤖 [DELEGACAO-AGENTES.md](DELEGACAO-AGENTES.md)
**Use quando**: Precisar saber qual agente usar
**Contém**:
- Matriz completa: FASE × AGENTE
- Workflow de cada agente por fase
- Responsabilidades claras
- Handoff entre agentes
- Ordem de execução

### 4. 🔧 [FEATURE-PROJECT-ORGANIZATION.md](FEATURE-PROJECT-ORGANIZATION.md)
**Use quando**: Implementar organização de projetos
**Contém**:
- Especificação técnica da FASE 1.5
- Arquitetura de componentes
- Código de referência
- Testes e validação

---

## 🚀 INÍCIO RÁPIDO

### Para Começar o MVP:

```markdown
1. Ler SIDEBAR-NAVEGACAO-COMPLETA.md
   └─> Entender estrutura completa do projeto

2. Ler MAPA-EXECUCAO-MVP.md
   └─> Ver FASE 0 (Setup)

3. Executar checklist da FASE 0
   └─> Instalar dependências, copiar DIS

4. Consultar DELEGACAO-AGENTES.md
   └─> Ver qual agente usar na FASE 1

5. Seguir protocolo do agente
   └─> Implementar FASE 1
```

### Para Implementar uma Feature:

```markdown
1. Criar arquivo FEATURE-[NOME].md em plans/
   └─> Usar FEATURE-PROJECT-ORGANIZATION.md como template

2. Definir agentes responsáveis
   └─> Consultar DELEGACAO-AGENTES.md

3. Adicionar ao MAPA-EXECUCAO-MVP.md
   └─> Se for parte do MVP

4. Atualizar SIDEBAR-NAVEGACAO-COMPLETA.md
   └─> Adicionar link na seção apropriada
```

---

## 📊 MATRIZ DE NAVEGAÇÃO RÁPIDA

| Eu preciso... | Ir para... |
|---------------|------------|
| Ver estrutura completa do projeto | [SIDEBAR-NAVEGACAO-COMPLETA.md](SIDEBAR-NAVEGACAO-COMPLETA.md) |
| Executar próxima fase do MVP | [MAPA-EXECUCAO-MVP.md](MAPA-EXECUCAO-MVP.md) |
| Saber qual agente usar | [DELEGACAO-AGENTES.md](DELEGACAO-AGENTES.md) |
| Entender uma fase específica | [../../00-PLANEJAMENTO/PLANO-MVP-V1.0-INTEGRADO-FINAL.md](../../00-PLANEJAMENTO/PLANO-MVP-V1.0-INTEGRADO-FINAL.md) |
| Ver todos os agentes | [../agents/README.md](../agents/README.md) |
| Implementar organização de projetos | [FEATURE-PROJECT-ORGANIZATION.md](FEATURE-PROJECT-ORGANIZATION.md) |
| Criar documentação | [../docs/](../docs/) |
| Ver código-fonte | [../src/](../src/) |
| Executar testes | [../tests/](../tests/) |

---

## 🔄 WORKFLOW COMPLETO

```mermaid
flowchart TD
    Start([Início]) --> Sidebar[Ler SIDEBAR-NAVEGACAO-COMPLETA.md]
    Sidebar --> Mapa[Abrir MAPA-EXECUCAO-MVP.md]
    Mapa --> Fase{Qual fase<br/>executar?}

    Fase -->|FASE 0| F0[FASE 0: Setup]
    Fase -->|FASE 1| F1[FASE 1: Analisador]
    Fase -->|FASE 1.5| F15[FASE 1.5: Organizador]
    Fase -->|FASE 2-6| FX[FASES 2-6]

    F0 --> Delegacao[Consultar DELEGACAO-AGENTES.md]
    F1 --> Delegacao
    F15 --> Delegacao
    FX --> Delegacao

    Delegacao --> Agente[Identificar agente responsável]
    Agente --> Protocolo[Ler protocolo do agente em agents/]
    Protocolo --> Executar[Executar fase]
    Executar --> Validar{Critérios de<br/>aceitação OK?}

    Validar -->|Não| Corrigir[Corrigir]
    Corrigir --> Executar

    Validar -->|Sim| Proximo[Marcar fase como completa]
    Proximo --> Fase

    Fase -->|MVP completo| End([✅ MVP Finalizado])
```

---

## 🎯 FASES DO MVP (Visão Geral)

| Fase | Nome | Duração | Agente Principal | Status |
|------|------|---------|------------------|--------|
| 0 | Setup | 4h | DevOps SRE / Backend Architect | ⏳ Pendente |
| 1 | Analisador de Projeto | 12h | Backend Architect | ⏳ Pendente |
| 1.5 | Organizador de Projetos | 12h | **Project Organizer** ⭐ | ⏳ Pendente |
| 2 | Geradores de Config | 16h | Backend Architect | ⏳ Pendente |
| 3 | DIS Integration | 8h | Data Engineer | ⏳ Pendente |
| 4 | CLI Interface | 12h | Backend Architect | ⏳ Pendente |
| 5 | Documentação | 8h | Technical Writer | ⏳ Pendente |
| 6 | Testes e Validação | 8h | QA Tester | ⏳ Pendente |
| **TOTAL** | **MVP V1.0** | **80h** | **~12 dias** | **🚧 Em planejamento** |

Detalhes: [MAPA-EXECUCAO-MVP.md](MAPA-EXECUCAO-MVP.md)

---

## 📖 DOCUMENTAÇÃO RELACIONADA

### Planejamento Estratégico:
- [PRD - Product Requirements](../../00-PLANEJAMENTO/PRD-AI-DevTools-Configurador-V2.md)
- [Roadmap Completo](../../00-PLANEJAMENTO/ROADMAP-COMPLETO-EVOLUCAO.md)
- [Plano MVP Integrado](../../00-PLANEJAMENTO/PLANO-MVP-V1.0-INTEGRADO-FINAL.md)
- [Análise de Viabilidade](../../00-PLANEJAMENTO/ANALISE-CRITICA-VIABILIDADE-PLANO.md)

### Desenvolvimento:
- [Agentes Especializados](../agents/README.md)
- [Documentação Técnica](../docs/)
- [Guia de Início Rápido](../docs/GUIA-INICIO-RAPIDO.md)
- [Arquitetura](../docs/ARQUITETURA.md)
- [Flowcharts](../docs/FLOWCHART.md)

### Código:
- [Código-fonte](../src/)
- [Testes](../tests/)
- [Templates](../templates/)

---

## 🔧 CONVENÇÕES

### Nomenclatura de Arquivos em plans/:
- **README.md** - Este arquivo (hub central)
- **SIDEBAR-*.md** - Navegação e estrutura
- **MAPA-*.md** - Roadmaps e execução
- **DELEGACAO-*.md** - Atribuição de responsabilidades
- **FEATURE-*.md** - Especificações de features individuais

### Como Adicionar Novo Documento:
1. Criar arquivo em `plans/` seguindo convenção
2. Atualizar este README.md (seção "ESTRUTURA DE NAVEGAÇÃO")
3. Adicionar link em SIDEBAR-NAVEGACAO-COMPLETA.md
4. Se for feature do MVP, adicionar em MAPA-EXECUCAO-MVP.md
5. Definir agente responsável em DELEGACAO-AGENTES.md

---

## 🎓 GLOSSÁRIO

- **FASE**: Etapa do MVP com entregáveis específicos
- **AGENTE**: Arquivo .md em agents/ com protocolo especializado
- **FEATURE**: Funcionalidade a ser implementada (spec em plans/)
- **DELEGACAO**: Atribuição de agente para tarefa/fase
- **HANDOFF**: Transferência de contexto entre agentes
- **SIDEBAR**: Sistema de navegação hierárquica
- **MVP**: Minimum Viable Product (V1.0 - 80 horas)

---

## 📞 SUPORTE

### Dúvidas sobre:
- **Navegação**: Ler [SIDEBAR-NAVEGACAO-COMPLETA.md](SIDEBAR-NAVEGACAO-COMPLETA.md)
- **Execução**: Ler [MAPA-EXECUCAO-MVP.md](MAPA-EXECUCAO-MVP.md)
- **Agentes**: Ler [DELEGACAO-AGENTES.md](DELEGACAO-AGENTES.md)
- **Arquitetura**: Ler [../docs/ARQUITETURA.md](../docs/ARQUITETURA.md)

### Problemas:
- Consultar [../docs/TROUBLESHOOTING.md](../docs/TROUBLESHOOTING.md)
- Verificar [../../00-PLANEJAMENTO/CHECKLIST-VALIDACAO-FINAL-SUPER-HEROI.md](../../00-PLANEJAMENTO/CHECKLIST-VALIDACAO-FINAL-SUPER-HEROI.md)

---

## ✅ CHECKLIST DE USO

Ao começar trabalho no projeto:
- [ ] Ler SIDEBAR-NAVEGACAO-COMPLETA.md (visão geral)
- [ ] Abrir MAPA-EXECUCAO-MVP.md (fase atual)
- [ ] Consultar DELEGACAO-AGENTES.md (agente a usar)
- [ ] Ler protocolo do agente em agents/
- [ ] Executar fase seguindo checklist
- [ ] Validar critérios de aceitação
- [ ] Marcar fase como completa
- [ ] Passar para próxima fase

---

**Criado por**: AI DevTools Team
**Última atualização**: 2025-10-07
**Versão**: 1.0.0
**Status**: ✅ Pronto para uso

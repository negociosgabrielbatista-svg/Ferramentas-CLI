# Arquitetura do Sistema AI DevTools CLI V2

## Visão Geral

O AI DevTools CLI V2 é um sistema modular projetado para analisar projetos de desenvolvimento e gerar configurações personalizadas para agentes de IA (Claude e Gemini). Sua arquitetura é dividida em componentes distintos que colaboram para entregar uma solução robusta e eficiente.

## Componentes Principais

### 1. Módulos Core (`src/core/`)
Contém a lógica central de análise de projetos, classificação, geração de propostas e templates. São os "cérebros" do sistema, responsáveis por processar as informações do projeto.

### 2. Integração DIS (`src/doc_intelligence/`)
Gerencia a interação com o Documentation Intelligence System (DIS), um banco de dados de conhecimento técnico. Permite que o sistema consulte documentações de diversas ferramentas para embasar suas análises e recomendações. Este módulo foi renomeado de `src/dis/` para `src/doc_intelligence/` para evitar conflitos de namespace com módulos padrão do Python.

### 3. Interface CLI (`src/cli/`)
Responsável pela interação com o usuário via linha de comando. Inclui o `auto_configurador.py`, que atua como o orquestrador principal do sistema, coordenando a análise, geração de propostas, reorganização e geração dos arquivos de configuração de IA. Também contém o `resilience_wrapper.py` para garantir a robustez das operações externas.

#### 3.1. `auto_configurador.py`
Este é o ponto de entrada principal da aplicação CLI. Ele orquestra todo o fluxo de trabalho, desde a análise inicial do projeto até a geração dos arquivos `CLAUDE.md` e `GEMINI.md`. Utiliza os módulos `core/` para lógica de negócio e interage com o usuário para confirmações (ou pode ser executado de forma não-interativa com a flag `--yes`).

#### 3.2. `resilience_wrapper.py`
Este módulo é um wrapper de resiliência projetado para lidar com falhas intermitentes em operações externas, como chamadas de API ou acesso a recursos de rede. Ele implementa mecanismos de retry com backoff exponencial para aumentar a robustez e a confiabilidade do sistema, minimizando interrupções e garantindo a conclusão das tarefas mesmo em condições adversas.

### 4. Agentes (`agents/`)
Definições e protocolos para os diversos agentes de IA que atuam no projeto, como Backend Developer, DevOps Engineer, QA Engineer, etc.

### 5. Planos (`plans/`)
Documentos que detalham o planejamento do projeto, roadmap, delegação de tarefas e mapas de execução.

## Fluxo de Execução (Simplificado)

1.  O usuário invoca o CLI através do comando `ai-config` (que executa `auto_configurador.py` via `resilience_wrapper.py`).
2.  O `auto_configurador.py` utiliza os módulos `core/` para analisar a estrutura do projeto.
3.  Consultas ao DIS (`doc_intelligence/`) são realizadas para obter contexto e melhores práticas.
4.  Operações externas (se houver) são encapsuladas pelo `resilience_wrapper.py` para garantir estabilidade.
5.  Com base na análise e no contexto, as configurações `CLAUDE.md` e `GEMINI.md` são geradas.

## Considerações de Design

*   **Modularidade:** Cada componente é independente e focado em uma única responsabilidade.
*   **Escalabilidade:** A arquitetura permite a fácil adição de novos módulos, agentes e integrações.
*   **Resiliência:** O `resilience_wrapper.py` é um exemplo de como o sistema é projetado para ser robusto contra falhas.
*   **Documentação:** A documentação é parte integrante do processo de desenvolvimento, com arquivos como este detalhando a estrutura e o funcionamento.

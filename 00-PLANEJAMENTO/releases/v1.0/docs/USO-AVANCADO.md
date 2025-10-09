# Guia de Uso Avançado AI DevTools CLI V2

Este documento explora funcionalidades avançadas e dicas para extrair o máximo do AI DevTools CLI V2.

## 1. Execução Não-Interativa (`--yes` flag)

Para automação em scripts, CI/CD ou ambientes onde a interação manual não é possível, utilize a flag `--yes`.

```bash
ai-config ./seu-projeto --yes
```

**Comportamento:**
*   O CLI pulará todas as perguntas de confirmação.
*   As ações propostas (como reorganização de pastas) serão aplicadas automaticamente.
*   Os arquivos `CLAUDE.md` e `GEMINI.md` serão gerados sem intervenção.

**Cuidado:** Use esta flag com cautela, pois as mudanças serão aplic aplicadas sem sua revisão explícita.

## 2. Interpretando os Arquivos de Configuração Gerados

Os arquivos `CLAUDE.md` e `GEMINI.md` são mais do que simples documentos; eles são prompts de engenharia reversa para outros agentes de IA.

### `CLAUDE.md`

*   **Contexto do Projeto:** Fornece uma visão geral do projeto, stack tecnológico e objetivos.
*   **Estado Atual:** Detalha o que já está pronto e o que está em desenvolvimento, com base na análise do seu projeto.
*   **Protocolo de Inicialização:** Orienta o agente Claude sobre como iniciar uma sessão de trabalho.
*   **Navegação Rápida:** Links para documentos chave do projeto.
*   **Integração Claude ↔ Gemini:** Define as responsabilidades e o protocolo de handoff.
*   **Protocolo Anti-Alucinação:** Regras para garantir respostas precisas e baseadas em fatos.
*   **Sistema de Qualidade:** Critérios para avaliação do código e documentação.
*   **Workflow Padrão:** Fluxograma do processo de desenvolvimento.
*   **Checklist de Sessão:** Tarefas a serem executadas ao iniciar, durante e ao finalizar uma sessão.
*   **Regras Críticas:** Regras de ouro para o desenvolvimento.
*   **Próximos Passos Imediatos:** Sugere a próxima fase a ser trabalhada.

### `GEMINI.md`

*   **Contexto do Projeto:** Similar ao Claude, mas focado nas responsabilidades do Gemini.
*   **Responsabilidades do Gemini:** Detalha as áreas onde o Gemini é mais eficaz (performance, debugging, análise em escala).
*   **Stack Tecnológico:** Lista as tecnologias usadas no projeto.
*   **Arquitetura do Sistema:** Visão geral da estrutura de pastas e componentes.
*   **DIS - Documentation Intelligence System:** Detalhes sobre o banco de dados de conhecimento.
*   **Tarefas Típicas para Gemini:** Exemplos de como o Gemini pode ser invocado para tarefas específicas.
*   **Protocolo de Handoff:** Como Gemini recebe e entrega tarefas.
*   **Métricas e Benchmarks:** Targets de performance, memória e qualidade.
*   **Comandos Úteis:** Comandos de profiling, qualidade de código e testes.
*   **Protocolo de Execução:** Como executar a aplicação.
*   **Protocolo Anti-Alucinação:** Regras para garantir respostas precisas.
*   **Finalização de Sessão:** Procedimentos ao encerrar o trabalho.
*   **Troubleshooting Comum:** Soluções para problemas frequentes.
*   **Changelog:** Histórico de versões e mudanças.

## 3. Customização de Templates

Os templates usados para gerar `CLAUDE.md` e `GEMINI.md` podem ser encontrados em `01-DESENVOLVIMENTO/templates/claude/` e `01-DESENVOLVIMENTO/templates/gemini/`.

*   **Modificação:** Você pode modificar esses arquivos `.md` para ajustar o conteúdo gerado às necessidades específicas do seu projeto ou equipe.
*   **Criação de Novos Templates:** Para suportar novos tipos de projeto, você pode criar novos templates. Certifique-se de que a lógica de `gerador_claude.py` e `gerador_gemini.py` seja atualizada para reconhecer e utilizar esses novos templates.

## 4. Integração com o DIS (Documentation Intelligence System)

O DIS é um recurso poderoso para obter contexto e melhores práticas.

*   **Consulta Manual:** Você pode consultar o DIS diretamente via CLI para obter informações sobre ferramentas e conceitos.
    ```bash
    # Navegue para o diretório do DIS
    cd 02-RECURSOS/Contexto_Completo/data_intelligence_subsystem
    python dis_main.py context "sua query aqui"
    ```
*   **Integração Programática:** Para agentes ou scripts Python, você pode integrar o DIS programaticamente.
    ```python
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).parent.parent / '01-DESENVOLVIMENTO/src'))
    from doc_intelligence.dis_integration import DocIntelligenceLayer

    intel = DocIntelligenceLayer('01-DESENVOLVIMENTO/data/dis/documentation.db')
    context = intel.get_phase_context(
        phase='performance_optimization',
        tools=['pandas', 'chromadb'],
        include_types=['concept', 'code_sample'],
        max_results=10
    )
    intel.close()
    ```
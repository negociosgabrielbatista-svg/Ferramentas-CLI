# Guia de Troubleshooting AI DevTools CLI V2

Este documento fornece orientações para diagnosticar e resolver problemas comuns que podem surgir ao usar o AI DevTools CLI V2.

## 1. Problemas de Conexão e API

### Erro: Falha na Conexão com a API Externa

**Sintoma:** O CLI trava ou retorna erros de conexão ao tentar interagir com serviços externos (ex: APIs de modelos de linguagem, repositórios Git).

**Causa Provável:** Instabilidade na rede, sobrecarga do serviço externo, limites de taxa de API atingidos.

**Solução:**

*   **Verifique sua conexão com a internet:** Certifique-se de que sua conexão está estável.
*   **Aguarde e tente novamente:** Muitos problemas de conexão são temporários. O sistema utiliza o `resilience_wrapper.py` para tentar automaticamente operações falhas. Se o erro persistir após várias tentativas, pode ser um problema mais sério.
*   **Verifique o status do serviço externo:** Consulte a página de status da API ou serviço que está sendo acessado para verificar se há interrupções.
*   **Ajuste os limites de taxa:** Se você estiver fazendo muitas requisições, pode estar atingindo os limites de taxa da API. O `resilience_wrapper.py` ajuda a gerenciar isso com backoff exponencial, mas em casos extremos, você pode precisar reduzir a frequência das suas chamadas ou solicitar um aumento de limite.

### Como o `resilience_wrapper.py` Ajuda:

O `resilience_wrapper.py` é projetado para lidar com falhas transitórias automaticamente. Ele re-executa operações que falham devido a problemas de rede ou sobrecarga temporária, usando um algoritmo de backoff exponencial. Isso significa que ele espera um tempo maior entre as tentativas, reduzindo a chance de sobrecarregar o serviço e aumentando a probabilidade de sucesso.

## 2. Problemas de Interação

### Erro: EOFError: EOF when reading a line

**Sintoma:** O CLI trava ou encerra inesperadamente após exibir uma pergunta de confirmação (ex: "Deseja aplicar esta reorganização?").

**Causa Provável:** O CLI está sendo executado em um ambiente não-interativo (como um script automatizado ou CI/CD) e espera uma entrada do usuário que não é fornecida.

**Solução:**

*   **Use a flag `--yes`:** Execute o comando CLI com a flag `--yes` para pular todas as perguntas de confirmação e aplicar as mudanças automaticamente.
    ```bash
    ai-config ./seu-projeto --yes
    ```


## 2. Problemas de Desempenho

### Sintoma: O CLI está lento ou consome muitos recursos.

**Causa Provável:** Análise de projetos muito grandes, operações de I/O intensivas, gargalos de processamento.

**Solução:**

*   **Otimização de Projeto:** Para projetos muito grandes, considere otimizar a estrutura ou o tamanho dos arquivos que estão sendo analisados.
*   **Verifique o uso de recursos:** Utilize ferramentas como o gerenciador de tarefas (Windows) ou `top`/`htop` (Linux/macOS) para monitorar o uso de CPU e memória.
*   **Consulte o `GEMINI.md`:** A seção de `METRICAS E BENCHMARKS` no `GEMINI.md` pode fornecer insights sobre o desempenho esperado e como diagnosticar gargalos.

## 3. Erros de Configuração

### Sintoma: O `CLAUDE.md` ou `GEMINI.md` gerado não está correto.

**Causa Provável:** Configuração incorreta do projeto de entrada, templates desatualizados, lógica de análise falha.

**Solução:**

*   **Revise o projeto de entrada:** Certifique-se de que a estrutura do seu projeto e os arquivos de configuração (ex: `requirements.txt`) estão conforme o esperado.
*   **Verifique os logs:** O CLI gera logs que podem conter informações detalhadas sobre o processo de análise e geração. Consulte-os para identificar a causa raiz.
*   **Atualize os templates:** Verifique se os templates usados para gerar os arquivos `CLAUDE.md` e `GEMINI.md` estão atualizados.

## 5. Problemas de Instalação

### Erro: Dependências ausentes ou ambiente virtual corrompido.

**Sintoma:** O CLI não inicia ou retorna erros de importação.

**Causa Provável:** Instalação incompleta das dependências, ambiente virtual não ativado ou corrompido.

**Solução:**

*   **Reinstale o CLI em modo editável:**
    ```bash
    # No diretório raiz do projeto (AI_DevTools_CLI_V2)
    pip install -e .
    ```
*   **Recrie o ambiente virtual (se necessário):**
    ```bash
    # No diretório raiz do projeto
    rm -rf venv # ou rmdir /s /q venv no Windows
    python -m venv venv
    venv\Scripts\activate # Windows
    # Em seguida, reinstale o CLI em modo editável
    ```

### Erro: UnicodeEncodeError (Windows)

**Sintoma:** O CLI exibe caracteres estranhos ou falha com um erro `UnicodeEncodeError` no terminal Windows.

**Causa Provável:** O terminal Windows legado não suporta a exibição de certos caracteres Unicode (como emojis ou símbolos gráficos) que o CLI tenta usar para melhorar a experiência do usuário.

**Solução:**

*   **Este erro foi corrigido internamente no código.** O CLI agora utiliza caracteres compatíveis com terminais legados.
*   Se o problema persistir, certifique-se de que está usando Python 3.10+ e que seu terminal está configurado para UTF-8 (ex: `chcp 65001` no CMD ou usar o PowerShell/Windows Terminal).

## 5. Como Obter Ajuda

Se você não conseguir resolver o problema com este guia, por favor, colete as seguintes informações e procure suporte:

*   **Mensagem de erro completa e stack trace.**
*   **Passos para reproduzir o problema.**
*   **Versão do AI DevTools CLI V2.**
*   **Sistema operacional e versão do Python.**
*   **Logs gerados pelo CLI.**

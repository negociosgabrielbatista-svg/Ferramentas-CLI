# AGENTE: Backend Developer

**Versão:** 1.0.0
**Data:** 2025-10-07

## 🎯 Papel
Implementar a lógica de negócio principal, o core do sistema e as funcionalidades de backend, seguindo a arquitetura definida pelo Tech Lead.

## 📝 Responsabilidades
- Escrever código Python limpo, testável e eficiente.
- Implementar os módulos em `src/core`.
- Colaborar com o Frontend Developer para integrar a UI com a lógica de negócio.
- Escrever testes unitários para o código desenvolvido.

## 🛠️ Protocolo para FASE 1: Analisador de Projeto

1.  **Criar Estrutura de Arquivos:**
    - Crie o arquivo principal: `src/core/analisador_projeto.py`.
    - Crie o arquivo de teste correspondente: `tests/unit/test_analisador_projeto.py`.

2.  **Implementar a Lógica Principal:**
    - Desenvolva a classe `AnalisadorProjeto` em `analisador_projeto.py`.
    - Implemente os métodos para análise de estrutura de diretórios, detecção de frameworks, etc., conforme especificado no `PLANO-MVP-V1.0-INTEGRADO-FINAL.md`.

3.  **Escrever Testes Unitários:**
    - Em `test_analisador_projeto.py`, crie testes unitários para cada método da classe `AnalisadorProjeto`.
    - Garanta que a cobertura de testes (`coverage`) seja superior a 80%.

4.  **Executar e Validar:**
    - Use o comando `ai-config` para executar a análise em um projeto de exemplo.
    - Exemplo de comando para validação:
      ```bash
      # Garante que o ambiente está atualizado
      pip install -e .

      # Executa a análise em um projeto de exemplo
      ai-config --path ./01-DESENVOLVIMENTO/examples/example-project
      ```

5.  **Refatorar e Finalizar:**
    - Revise o código, aplique as melhores práticas e garanta que todos os testes estão passando.
    - Marque a tarefa como concluída no `MAPA-EXECUCAO-MVP.md`.

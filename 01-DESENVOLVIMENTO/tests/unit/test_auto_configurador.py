"""
Testes unitários para o módulo auto_configurador.

Foca em cobertura de error paths e edge cases não cobertos por E2E.
"""

import pytest
import sys
from pathlib import Path
from unittest.mock import patch, MagicMock
from click.testing import CliRunner

# Adicionar src ao path
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "src"))

from cli.auto_configurador import main


class TestAutoConfiguradorErrorPaths:
    """Testes dos caminhos de erro do auto_configurador."""

    def test_analysis_exception_handling(self):
        """
        Testa tratamento de exceção durante análise.

        Cobre linhas 36-38: Exception handler em AnalisadorProjeto.
        """
        runner = CliRunner()

        # Mock AnalisadorProjeto para lançar exceção
        with patch('cli.auto_configurador.AnalisadorProjeto') as mock_analisador:
            mock_analisador.return_value.analisar.side_effect = \
                Exception("Erro simulado na análise")

            # Criar diretório temporário
            with runner.isolated_filesystem():
                Path("test_project").mkdir()

                result = runner.invoke(main, ["test_project", "--yes"])

                # Verificações
                assert "Erro durante a análise do projeto" in result.output
                assert "Erro simulado na análise" in result.output

    def test_config_generation_exception_handling(self):
        """
        Testa tratamento de exceção durante geração de configs.

        Cobre linhas 79-81: Exception handler em geração de CLAUDE.md/GEMINI.md.
        """
        runner = CliRunner()

        with patch('cli.auto_configurador.AnalisadorProjeto') as mock_analisador, \
             patch('cli.auto_configurador.GeradorProposta') as mock_proposta, \
             patch('cli.auto_configurador.ApresentadorProposta') as mock_apresentador, \
             patch('cli.auto_configurador.ExecutorReorganizacao') as mock_executor, \
             patch('cli.auto_configurador.GeradorClaude') as mock_claude:

            # Setup mocks
            mock_analisador.return_value.analisar.return_value = {
                "file_types": {".py": 10},
                "problemas_estrutura": [],
                "tipo_projeto": "Backend"
            }
            mock_proposta.return_value.gerar.return_value = {
                "estrutura_sugerida": {}
            }
            mock_apresentador.return_value.apresentar_e_confirmar.return_value = True
            mock_executor.return_value.executar.return_value = True

            # GeradorClaude lança exceção
            mock_claude.return_value.gerar.side_effect = \
                Exception("Erro simulado na geração")

            with runner.isolated_filesystem():
                Path("test_project").mkdir()

                result = runner.invoke(main, ["test_project", "--yes"])

                # Verificações
                assert "Erro durante a geração dos arquivos de configuração" in result.output
                assert "Erro simulado na geração" in result.output

    def test_reorganization_failure_handling(self):
        """
        Testa tratamento de falha na reorganização.

        Cobre linhas 64-66: Tratamento de falha no ExecutorReorganizacao.
        """
        runner = CliRunner()

        with patch('cli.auto_configurador.AnalisadorProjeto') as mock_analisador, \
             patch('cli.auto_configurador.GeradorProposta') as mock_proposta, \
             patch('cli.auto_configurador.ApresentadorProposta') as mock_apresentador, \
             patch('cli.auto_configurador.ExecutorReorganizacao') as mock_executor:

            # Setup mocks
            mock_analisador.return_value.analisar.return_value = {
                "file_types": {".py": 10},
                "problemas_estrutura": [],
                "tipo_projeto": "Backend"
            }
            mock_proposta.return_value.gerar.return_value = {
                "estrutura_sugerida": {}
            }
            mock_apresentador.return_value.apresentar_e_confirmar.return_value = True

            # ExecutorReorganizacao retorna False (falha)
            mock_executor.return_value.executar.return_value = False

            with runner.isolated_filesystem():
                Path("test_project").mkdir()

                result = runner.invoke(main, ["test_project", "--yes"])

                # Verificações
                assert "Erro ao reorganizar o projeto" in result.output
                assert "Rollback executado" in result.output

    def test_user_cancellation_path(self):
        """
        Testa cancelamento pelo usuário.

        Cobre linhas 56-57: Cancelamento quando usuário não confirma.
        """
        runner = CliRunner()

        with patch('cli.auto_configurador.AnalisadorProjeto') as mock_analisador, \
             patch('cli.auto_configurador.GeradorProposta') as mock_proposta, \
             patch('cli.auto_configurador.ApresentadorProposta') as mock_apresentador:

            # Setup mocks
            mock_analisador.return_value.analisar.return_value = {
                "file_types": {".py": 10},
                "problemas_estrutura": [],
                "tipo_projeto": "Backend"
            }
            mock_proposta.return_value.gerar.return_value = {
                "estrutura_sugerida": {}
            }

            # Usuário NÃO confirma (retorna False)
            mock_apresentador.return_value.apresentar_e_confirmar.return_value = False

            with runner.isolated_filesystem():
                Path("test_project").mkdir()

                # Sem --yes flag, simula interação do usuário
                result = runner.invoke(main, ["test_project"])

                # Verificações
                assert "Operação cancelada pelo usuário" in result.output

    def test_yes_flag_skips_confirmation(self):
        """
        Testa que flag --yes pula confirmação.

        Garante que ApresentadorProposta.apresentar_e_confirmar() não é chamado.
        """
        runner = CliRunner()

        with patch('cli.auto_configurador.AnalisadorProjeto') as mock_analisador, \
             patch('cli.auto_configurador.GeradorProposta') as mock_proposta, \
             patch('cli.auto_configurador.ApresentadorProposta') as mock_apresentador, \
             patch('cli.auto_configurador.ExecutorReorganizacao') as mock_executor, \
             patch('cli.auto_configurador.GeradorClaude') as mock_claude, \
             patch('cli.auto_configurador.GeradorGemini') as mock_gemini:

            # Setup mocks
            mock_analisador.return_value.analisar.return_value = {
                "file_types": {".py": 10},
                "problemas_estrutura": [],
                "tipo_projeto": "Backend"
            }
            mock_proposta.return_value.gerar.return_value = {
                "estrutura_sugerida": {}
            }
            mock_executor.return_value.executar.return_value = True
            mock_claude.return_value.gerar.return_value = "# CLAUDE.md content"
            mock_gemini.return_value.gerar.return_value = "# GEMINI.md content"

            with runner.isolated_filesystem():
                Path("test_project").mkdir()

                result = runner.invoke(main, ["test_project", "--yes"])

                # Verificações
                assert result.exit_code == 0
                assert "Projeto configurado com sucesso" in result.output

                # Confirma que apresentar_e_confirmar NÃO foi chamado
                mock_apresentador.return_value.apresentar_e_confirmar.assert_not_called()


class TestAutoConfiguradorMainExecution:
    """Testes de execução direta (if __name__ == '__main__')."""

    def test_direct_execution_imports(self):
        """
        Testa que módulo pode ser importado sem erros.

        Cobre linha 87: if __name__ == "__main__"
        """
        # Se chegamos aqui, import funcionou
        from cli import auto_configurador

        # Verificar que main existe e é callable
        assert hasattr(auto_configurador, 'main')
        assert callable(auto_configurador.main)

        # Verificar que é um comando Click
        assert hasattr(auto_configurador.main, 'callback')

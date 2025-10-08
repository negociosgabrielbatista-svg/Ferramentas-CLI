# src/core/executor_reorganizacao.py

import shutil
from pathlib import Path
from datetime import datetime
import logging
from typing import Dict

logger = logging.getLogger(__name__)

class ExecutorReorganizacao:
    """Executa a reorganização de um projeto com mecanismos de backup e rollback."""

    def __init__(self, projeto_path: str, proposta: Dict):
        self.path = Path(projeto_path).resolve()
        self.proposta = proposta
        self.backup_path = self.path / "_backup_antes_organizacao"
        self.log_mudancas = []

    def executar(self) -> bool:
        """Executa a reorganizacao completa do projeto."""
        try:
            self._criar_backup()
            self._criar_estrutura()
            self._mover_arquivos()
            self._criar_arquivos_raiz()
            self._gerar_documentacao()
            self._validar_estrutura()
            self._salvar_log()
            self.log_mudancas.append("Reorganizacao concluida com sucesso.")
            return True
        except Exception as e:
            self.log_mudancas.append(f"Erro durante a reorganizacao: {e}")
            self._rollback()
            return False

    def _criar_backup(self):
        """Cria um backup completo do projeto antes de qualquer alteracao."""
        if self.backup_path.exists():
            shutil.rmtree(self.backup_path)
        self.backup_path.mkdir()

        for item in self.path.iterdir():
            if item.name in [".git", "venv", "node_modules", "__pycache__", self.backup_path.name]:
                continue

            if item.is_file():
                shutil.copy2(item, self.backup_path / item.name)
            elif item.is_dir():
                shutil.copytree(item, self.backup_path / item.name)
        self.log_mudancas.append(f"Backup criado em: {self.backup_path.name}")

    def _criar_estrutura(self):
        """Cria os novos diretorios conforme a proposta."""
        for folder in self.proposta["estrutura_sugerida"].keys():
            target_path = self.path / folder
            target_path.mkdir(parents=True, exist_ok=True)
            self.log_mudancas.append(f"Criado diretorio: {folder}")

    def _mover_arquivos(self):
        """Move arquivos existentes para a nova estrutura (logica placeholder)."""
        # Esta logica precisaria ser muito mais sofisticada para um caso real.
        # Por enquanto, apenas simula a movimentacao.
        for mov in self.proposta["movimentacoes"]:
            self.log_mudancas.append(f"Simulando movimentacao: {mov['de']} para {mov['para']}")

    def _criar_arquivos_raiz(self):
        """Cria arquivos sugeridos na raiz do projeto (ex: README.md, .gitignore)."""
        for filename in self.proposta.get("arquivos_raiz_sugeridos", []):
            file_path = self.path / filename
            if not file_path.exists():
                file_path.touch()
                self.log_mudancas.append(f"Criado arquivo raiz: {filename}")

    def _gerar_documentacao(self):
        """Gera documentacao basica (ex: README.md, ESTRUTURA.md - placeholder)."""
        # Logica para gerar documentacao real seria implementada aqui.
        self.log_mudancas.append("Documentacao basica gerada (placeholder).")

    def _validar_estrutura(self):
        """Valida a integridade da nova estrutura (logica placeholder)."""
        # Logica de validacao real seria implementada aqui.
        self.log_mudancas.append("Estrutura validada (placeholder).")

    def _salvar_log(self):
        """Salva o log de mudancas em um arquivo no diretorio do projeto."""
        log_file = self.path / f"organizacao_log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(log_file, "w") as f:
            for entry in self.log_mudancas:
                f.write(entry + "\n")
        self.log_mudancas.append(f"Log de mudancas salvo em: {log_file.name}")

    def _rollback(self):
        """Reverte todas as mudancas restaurando o projeto a partir do backup."""
        logger.error("Executando rollback devido a um erro...")
        if self.backup_path.exists():
            # Remove o conteudo atual do projeto (exceto o proprio backup)
            for item in self.path.iterdir():
                if item.name == self.backup_path.name:
                    continue
                if item.is_file():
                    item.unlink()
                elif item.is_dir():
                    shutil.rmtree(item)
            
            # Restaura do backup
            for item in self.backup_path.iterdir():
                if item.is_file():
                    shutil.copy2(item, self.path / item.name)
                elif item.is_dir():
                    shutil.copytree(item, self.path / item.name)
            shutil.rmtree(self.backup_path) # Remove o backup apos a restauracao
            self.log_mudancas.append("Rollback concluido com sucesso. Projeto restaurado ao estado anterior.")
        else:
            self.log_mudancas.append("Diretorio de backup nao encontrado. Rollback parcial ou impossivel.")
        self.log_mudancas.append("Rollback executado.")

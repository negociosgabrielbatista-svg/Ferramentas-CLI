"""
[MODULO]: Analisador de Estrutura de Projetos
[OBJETIVO]: Escaneia a estrutura de pastas e arquivos de um projeto, identificando padrões e possíveis problemas.
[INPUT]: Path do projeto
[OUTPUT]: Dict com a estrutura analisada (ex: profundidade, contagem de arquivos por tipo, etc.)
"""

from pathlib import Path
from typing import Dict, List

class AnalisadorEstrutura:
    """Analisa a estrutura de pastas e arquivos de um projeto."""

    def __init__(self, projeto_path: str):
        self.path = Path(projeto_path).resolve()
        if not self.path.exists():
            raise FileNotFoundError(f"Projeto não encontrado: {projeto_path}")
        if not self.path.is_dir():
            raise NotADirectoryError(f"O caminho fornecido não é um diretório: {projeto_path}")

    def analisar(self) -> Dict:
        """Executa a análise da estrutura do projeto."""
        estrutura_analisada = {
            "total_arquivos": 0,
            "total_diretorios": 0,
            "profundidade_maxima": 0,
            "arquivos_por_extensao": {},
            "diretorios_vazios": [],
            "arquivos_na_raiz": [],
        }
        
        self._contar_arquivos_e_diretorios(estrutura_analisada)
        self._calcular_profundidade_maxima(estrutura_analisada)
        self._identificar_arquivos_na_raiz(estrutura_analisada)
        self._identificar_diretorios_vazios(estrutura_analisada)

        return estrutura_analisada

    def _contar_arquivos_e_diretorios(self, estrutura: Dict):
        """Conta o total de arquivos e diretórios e agrupa por extensão."""
        for item in self.path.rglob('*'):
            if item.is_file():
                estrutura["total_arquivos"] += 1
                ext = item.suffix.lower()
                estrutura["arquivos_por_extensao"][ext] = estrutura["arquivos_por_extensao"].get(ext, 0) + 1
            elif item.is_dir():
                estrutura["total_diretorios"] += 1

    def _calcular_profundidade_maxima(self, estrutura: Dict):
        """Calcula a profundidade máxima da estrutura de diretórios."""
        max_depth = 0
        for item in self.path.rglob('*'):
            if item.is_dir():
                try:
                    # Calcula a profundidade relativa ao diretório base
                    relative_path = item.relative_to(self.path)
                    depth = len(relative_path.parts)
                    if depth > max_depth:
                        max_depth = depth
                except ValueError: # item não está dentro de self.path
                    pass
        estrutura["profundidade_maxima"] = max_depth

    def _identificar_arquivos_na_raiz(self, estrutura: Dict):
        """Identifica arquivos diretamente na raiz do projeto."""
        for item in self.path.iterdir():
            if item.is_file():
                estrutura["arquivos_na_raiz"].append(item.name)
        estrutura["arquivos_na_raiz"].sort()

    def _identificar_diretorios_vazios(self, estrutura: Dict):
        """Identifica diretórios vazios no projeto."""
        for item in self.path.rglob('*'):
            if item.is_dir() and not any(item.iterdir()):
                estrutura["diretorios_vazios"].append(str(item.relative_to(self.path)))
        estrutura["diretorios_vazios"].sort()

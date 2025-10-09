# src/core/analisador_estrutura.py

from pathlib import Path
from typing import Dict, Any, List

class AnalisadorEstrutura:
    """Analisa a estrutura de pastas de um projeto, identifica problemas e retorna um dicionário com métricas."""

    def __init__(self, project_path: str):
        self.project_path = Path(project_path)

    def executar_analise(self) -> Dict[str, Any]:
        """Executa a análise completa da estrutura do projeto."""
        all_items = list(self.project_path.rglob("*"))
        all_files = [p for p in all_items if p.is_file()]
        all_dirs = [p for p in all_items if p.is_dir()]

        profundidade_maxima = 0
        if all_items:
            profundidade_maxima = max(len(p.relative_to(self.project_path).parts) for p in all_items)
            # A profundidade das pastas é o número de partes - 1 para arquivos
            if any(f.is_file() for f in all_items):
                 profundidade_maxima = max(len(p.relative_to(self.project_path).parts) -1 for p in all_files if p.is_file())


        tipos_arquivo = self._contar_tipos_arquivo(all_files)
        problemas = self._identificar_problemas(all_files, profundidade_maxima)

        return {
            "total_arquivos": len(all_files),
            "total_diretorios": len(all_dirs),
            "profundidade_maxima": profundidade_maxima,
            "tipos_arquivo": tipos_arquivo,
            "problemas": problemas
        }

    def _contar_tipos_arquivo(self, files: List[Path]) -> Dict[str, int]:
        """Conta a ocorrência de cada tipo de arquivo (extensão)."""
        counts = {}
        for file in files:
            counts[file.suffix] = counts.get(file.suffix, 0) + 1
        return counts

    def _identificar_problemas(self, files: List[Path], profundidade: int) -> List[Dict]:
        """Identifica problemas estruturais comuns."""
        problemas = []

        # Problema: Profundidade excessiva
        if profundidade > 5:
            problemas.append({
                "tipo": "PROFUNDIDADE_EXCESSIVA",
                "descricao": f"{profundidade} níveis de profundidade encontrados (ideal <= 5)."
            })

        # Problema: Raiz desorganizada
        files_na_raiz = [f for f in self.project_path.iterdir() if f.is_file()]
        if len(files_na_raiz) > 10: # Limite arbitrário
            problemas.append({
                "tipo": "RAIZ_DESORGANIZADA",
                "descricao": f"{len(files_na_raiz)} arquivos encontrados na raiz (ideal <= 10)."
            })

        # Problema: README ausente
        if not any(f.name.lower() == 'readme.md' for f in files_na_raiz):
            problemas.append({
                "tipo": "SEM_README",
                "descricao": "Arquivo README.md não encontrado na raiz do projeto."
            })

        return problemas
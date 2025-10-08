# src/core/analisador_estrutura.py

from pathlib import Path
from typing import Dict, List
from collections import defaultdict

class AnalisadorEstrutura:
    """Analisa estrutura atual do projeto do usuÃ¡rio"""

    def __init__(self, projeto_path: str):
        self.path = Path(projeto_path).resolve()
        self.analise = {
            "total_arquivos": 0,
            "total_diretorios": 0,
            "profundidade_maxima": 0,
            "tipos_arquivo": {},
            "diretorios_principais": [],
            "problemas": []
        }

    def executar_analise(self) -> Dict:
        """[VERIFICADO] Executa anÃ¡lise completa"""
        self._contar_arquivos_e_diretorios()
        self._calcular_profundidade()
        self._detectar_tipos_arquivo()
        self._identificar_diretorios_principais()
        self._detectar_problemas_estruturais()
        return self.analise

    def _contar_arquivos_e_diretorios(self):
        total_arquivos = 0
        total_diretorios = 0
        for item in self.path.rglob('*'):
            if item.is_file():
                total_arquivos += 1
            elif item.is_dir():
                total_diretorios += 1
        self.analise["total_arquivos"] = total_arquivos
        self.analise["total_diretorios"] = total_diretorios

    def _calcular_profundidade(self):
        max_depth = 0
        for item in self.path.rglob('*'):
            if item.is_dir():
                depth = len(item.relative_to(self.path).parts)
                if depth > max_depth:
                    max_depth = depth
        self.analise["profundidade_maxima"] = max_depth

    def _detectar_tipos_arquivo(self):
        tipos = defaultdict(int)
        for item in self.path.rglob('*'):
            if item.is_file():
                tipos[item.suffix] += 1
        self.analise["tipos_arquivo"] = dict(tipos)

    def _identificar_diretorios_principais(self):
        dirs = [d.name for d in self.path.iterdir() if d.is_dir() and not d.name.startswith('.')]
        self.analise["diretorios_principais"] = dirs


    def _detectar_problemas_estruturais(self):
        """Detecta problemas comuns de organizaÃ§Ã£o"""
        problemas = []

        # Problema 1: Profundidade excessiva (> 5)
        if self.analise["profundidade_maxima"] > 5:
            problemas.append({
                "tipo": "PROFUNDIDADE_EXCESSIVA",
                "gravidade": "ALTA",
                "descricao": f'{self.analise['profundidade_maxima']} nÃ­veis (ideal: d 3)'
            })

        # Problema 2: Muitos arquivos na raiz (> 10)
        arquivos_raiz = len([f for f in self.path.iterdir() if f.is_file()])
        if arquivos_raiz > 10:
            problemas.append({
                "tipo": "RAIZ_DESORGANIZADA",
                "gravidade": "MEDIA",
                "descricao": f'{arquivos_raiz} arquivos na raiz (ideal: d 5)'
            })

        # Problema 3: Sem README
        if not (self.path / "README.md").exists():
            problemas.append({
                "tipo": "SEM_README",
                "gravidade": "MEDIA",
                "descricao": "README.md nÃ£o encontrado"
            })

        self.analise["problemas"] = problemas
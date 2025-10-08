# src/core/gerador_proposta.py

from typing import Dict, List
from core.templates_estrutura import ESTRUTURAS_TEMPLATES

class GeradorProposta:
    """Gera uma proposta de reorganizaÃ§Ã£o de estrutura de projeto."""

    def __init__(self, tipo_projeto: str, analise_estrutura: Dict):
        self.tipo_projeto = tipo_projeto if tipo_projeto in ESTRUTURAS_TEMPLATES else "HYBRID"
        self.analise_estrutura = analise_estrutura
        self.proposta = {
            "tipo_template": self.tipo_projeto,
            "estrutura_sugerida": {},
            "movimentacoes": [],
            "justificativa": []
        }

    def gerar(self) -> Dict:
        """Executa a geraÃ§Ã£o completa da proposta."""
        self._usar_template()
        self._mapear_arquivos()
        self._gerar_justificativa()
        return self.proposta

    def _usar_template(self):
        """Carrega a estrutura base do template selecionado."""
        template = ESTRUTURAS_TEMPLATES[self.tipo_projeto]
        self.proposta["estrutura_sugerida"] = template["estrutura"]
        self.proposta["arquivos_raiz_sugeridos"] = template["arquivos_raiz"]

    def _mapear_arquivos(self):
        """Mapeia arquivos existentes para a nova estrutura (lÃ³gica simplificada)."""
        # Esta Ã© uma implementaÃ§Ã£o conceitual. Uma versÃ£o real precisaria
        # de uma lÃ³gica muito mais sofisticada para mapear cada arquivo.
        movimentacoes = []
        
        # Exemplo de regra: mover todos os arquivos .py para a pasta src/
        if ".py" in self.analise_estrutura.get("tipos_arquivo", {}):
            movimentacoes.append({
                "de": "./*.py",
                "para": "src/",
                "descricao": "Mover arquivos de cÃ³digo Python para o diretÃ³rio 'src'."
            })

        # Exemplo de regra: mover todos os arquivos .md (exceto README) para docs/
        if ".md" in self.analise_estrutura.get("tipos_arquivo", {}):
             movimentacoes.append({
                "de": "./*.md (exceto README.md)",
                "para": "docs/",
                "descricao": "Centralizar documentaÃ§Ã£o na pasta 'docs'."
            })

        self.proposta["movimentacoes"] = movimentacoes

    def _gerar_justificativa(self):
        """Gera textos que explicam os benefÃ­cios da reorganizaÃ§Ã£o."""
        justificativas = []
        template_desc = ESTRUTURAS_TEMPLATES[self.tipo_projeto]["descricao"]
        justificativas.append(f"A estrutura sugerida Ã© baseada no template '{self.tipo_projeto}', ideal para {template_desc}.")
        
        for problema in self.analise_estrutura.get("problemas", []):
            if problema["tipo"] == "RAIZ_DESORGANIZADA":
                justificativas.append("A reorganizaÃ§Ã£o irÃ¡ limpar o diretÃ³rio raiz, movendo arquivos para pastas especÃ­ficas, o que facilita a localizaÃ§Ã£o de arquivos importantes.")
            elif problema["tipo"] == "PROFUNDIDADE_EXCESSIVA":
                justificativas.append("A nova estrutura irÃ¡ reduzir a profundidade das pastas, tornando a navegaÃ§Ã£o pelo projeto mais rÃ¡pida e intuitiva.")
            elif problema["tipo"] == "SEM_README":
                justificativas.append("Um arquivo README.md serÃ¡ criado para servir como ponto de entrada e documentaÃ§Ã£o principal do projeto.")

        if not self.analise_estrutura.get("problemas"):
            justificativas.append("Mesmo em projetos jÃ¡ organizados, a padronizaÃ§Ã£o da estrutura melhora a manutenibilidade e facilita a colaboraÃ§Ã£o.")

        self.proposta["justificativa"] = justificativas
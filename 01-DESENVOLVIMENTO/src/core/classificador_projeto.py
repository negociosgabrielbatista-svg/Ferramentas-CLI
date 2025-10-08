"""
[MODULO]: Classificador de Tipo de Projeto
[OBJETIVO]: Classifica um projeto em categorias de alto nível (ex: Desenvolvimento, Planejamento, Produto) com base em sua estrutura e stack tecnológico.
[INPUT]: Resultados do AnalisadorProjeto e AnalisadorEstrutura.
[OUTPUT]: Tipo de projeto (string) e um score de confiança.
"""

from typing import Dict, Any

class ClassificadorProjeto:
    """Classifica o tipo de um projeto com base em suas características analisadas."""

    def __init__(self, analise_stack: Dict, analise_estrutura: Dict):
        self.stack = analise_stack
        self.estrutura = analise_estrutura

    def classificar(self) -> Dict:
        """Executa a classificação do tipo de projeto."""
        tipo_projeto = "Desconhecido"
        score_confianca = 0.0

        # Regras de classificação (simplificadas para o MVP)
        if "Python" in self.stack["linguagens"] and any(f in self.stack["frameworks"] for f in ["FastAPI", "Django", "Flask"]):
            tipo_projeto = "Desenvolvimento Backend"
            score_confianca = 0.8
        elif "JavaScript" in self.stack["linguagens"] and any(f in self.stack["frameworks"] for f in ["React", "Next.js"]):
            tipo_projeto = "Desenvolvimento Frontend"
            score_confianca = 0.7
        elif "Pandas" in self.stack["frameworks"] or "Airflow" in self.stack["frameworks"]:
            tipo_projeto = "Data Science/Pipeline"
            score_confianca = 0.85
        elif self.estrutura["total_arquivos"] < 10 and self.estrutura["profundidade_maxima"] < 2:
            tipo_projeto = "Projeto Simples/Exemplo"
            score_confianca = 0.6
        
        # Prioriza tipos mais específicos
        if self.stack["tipo_projeto"] == "RAG System":
            tipo_projeto = "Desenvolvimento RAG/LLM"
            score_confianca = 0.9
        elif self.stack["tipo_projeto"] == "Full-Stack":
            tipo_projeto = "Desenvolvimento Full-Stack"
            score_confianca = 0.95
        elif self.stack["tipo_projeto"] == "Data Pipeline":
            tipo_projeto = "Data Science/Pipeline"
            score_confianca = 0.85
        elif self.stack["tipo_projeto"] == "Dashboard":
            tipo_projeto = "Visualização de Dados/Dashboard"
            score_confianca = 0.8

        return {"tipo": tipo_projeto, "confianca": score_confianca}

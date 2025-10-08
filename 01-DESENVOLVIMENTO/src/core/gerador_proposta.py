"""
[MODULO]: Gerador de Proposta de Organização de Projeto
[OBJETIVO]: Gera uma proposta detalhada de reorganização de projeto com base na análise da estrutura e no tipo de projeto, utilizando templates pré-definidos.
[INPUT]: Resultados do AnalisadorProjeto, AnalisadorEstrutura e ClassificadorProjeto.
[OUTPUT]: Proposta de reorganização (texto formatado) e um plano de ações.
"""

from typing import Dict, Any, List
from pathlib import Path
from .templates_estrutura import ESTRUTURAS_TEMPLATES

class GeradorProposta:
    """Gera uma proposta de organização de projeto."""

    def __init__(self, analise_stack: Dict, analise_estrutura: Dict, classificacao_projeto: Dict):
        self.stack = analise_stack
        self.estrutura = analise_estrutura
        self.classificacao = classificacao_projeto

    def gerar_proposta(self) -> Dict:
        """Gera a proposta de reorganização do projeto."""
        proposta = {
            "titulo": f"Proposta de Organização para Projeto {self.stack.get('tipo_projeto', 'Geral')}",
            "resumo": "",
            "template_sugerido": "",
            "acoes_sugeridas": [],
            "justificativa": "",
            "riscos": [],
        }

        template_key = self._sugerir_template()
        if template_key:
            proposta["template_sugerido"] = template_key
            proposta["resumo"] = f"Com base na análise, sugerimos a aplicação do template '{template_key}' para otimizar a estrutura do seu projeto."
            proposta["acoes_sugeridas"] = self._gerar_acoes(template_key)
            proposta["justificativa"] = self._gerar_justificativa(template_key)
        else:
            proposta["resumo"] = "Não foi possível sugerir um template específico. A organização manual é recomendada."
            proposta["justificativa"] = "Nenhum template correspondeu ao perfil do projeto."

        proposta["riscos"] = self._avaliar_riscos()

        return proposta

    def _sugerir_template(self) -> str:
        """Sugere um template com base na classificação do projeto."""
        tipo = self.classificacao["tipo"]
        if "RAG" in tipo:
            return "rag_system"
        elif "Full-Stack" in tipo:
            return "full_stack_js_py"
        elif "Data Science" in tipo or "Data Pipeline" in tipo:
            return "data_pipeline"
        else:
            return "default_python" # Fallback

    def _gerar_acoes(self, template_key: str) -> List[str]:
        """Gera uma lista de ações com base no template sugerido."""
        acoes = []
        template = ESTRUTURAS_TEMPLATES.get(template_key, {})
        
        # Ações para criar pastas
        for folder in template.get("folders", []):
            acoes.append(f"Criar pasta: {folder}/")
        
        # Ações para criar arquivos (placeholders)
        for file in template.get("files", []):
            acoes.append(f"Criar arquivo placeholder: {file}")

        # Ações de movimentação (simplificado para o MVP)
        # Aqui a lógica seria mais complexa, comparando a estrutura atual com o template
        # e sugerindo movimentações de arquivos existentes.
        if self.estrutura["arquivos_na_raiz"]:
            acoes.append("Mover arquivos da raiz para pastas apropriadas (ex: src/, docs/).")
        if self.estrutura["diretorios_vazios"]:
            acoes.append("Remover diretórios vazios.")

        return acoes

    def _gerar_justificativa(self, template_key: str) -> str:
        """Gera a justificativa para o template sugerido."""
        justificativa = f"O template '{template_key}' é ideal para projetos do tipo '{self.classificacao["tipo"]}' porque {ESTRUTURAS_TEMPLATES.get(template_key, {}).get("description", "")}."
        justificativa += " Ele promove a modularidade, facilita a manutenção e melhora a colaboração da equipe."
        return justificativa

    def _avaliar_riscos(self) -> List[str]:
        """Avalia riscos potenciais da reorganização."""
        riscos = []
        if self.estrutura["total_arquivos"] > 100:
            riscos.append("Projeto grande: A reorganização pode ser demorada e complexa. Recomenda-se backup completo.")
        if self.estrutura["profundidade_maxima"] > 5:
            riscos.append("Estrutura profunda: Pode haver dependências ocultas. Revisão manual é crucial.")
        if "Geral" in self.classificacao["tipo"]:
            riscos.append("Classificação geral: O template pode não se encaixar perfeitamente. Revisão manual da proposta é essencial.")
        return riscos

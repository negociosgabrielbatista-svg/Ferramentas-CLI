"""
[MODULO]: Apresentador de Proposta de Organização de Projeto (Rich UI)
[OBJETIVO]: Apresenta a proposta de reorganização de projeto ao usuário de forma interativa e visualmente agradável, utilizando a biblioteca Rich.
[INPUT]: Proposta de reorganização gerada pelo GeradorProposta.
[OUTPUT]: Confirmação ou rejeição do usuário para aplicar a proposta.
"""

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich.prompt import Confirm
from typing import Dict, Any, List

class ApresentadorProposta:
    """Apresenta a proposta de reorganização de projeto ao usuário."""

    def __init__(self, proposta: Dict):
        self.console = Console()
        self.proposta = proposta

    def apresentar(self) -> bool:
        """Apresenta a proposta e solicita confirmação do usuário."""
        self.console.print(Panel(
            Text(self.proposta["titulo"], justify="center", style="bold blue"),
            title="[bold green]Proposta de Organização[/bold green]",
            subtitle="[italic gray]Revisão e Confirmação[/italic gray]"
        ))

        self.console.print(f"\n[bold]Resumo:[/bold] {self.proposta["resumo"]}")
        self.console.print(f"[bold]Template Sugerido:[/bold] [green]{self.proposta["template_sugerido"]}[/green]")
        self.console.print(f"[bold]Justificativa:[/bold] {self.proposta["justificativa"]}")

        self._apresentar_acoes_sugeridas()
        self._apresentar_riscos()

        self.console.print("\n" + "-"*50 + "\n")
        confirmar = Confirm.ask("[bold yellow]Deseja aplicar esta proposta de reorganização?[/bold yellow]")
        return confirmar

    def _apresentar_acoes_sugeridas(self):
        """Apresenta as ações sugeridas em formato de tabela."""
        if not self.proposta["acoes_sugeridas"]:
            return

        table = Table(title="\nAções Sugeridas")
        table.add_column("Ação", style="cyan", no_wrap=True)
        
        for acao in self.proposta["acoes_sugeridas"]:
            table.add_row(acao)
        
        self.console.print(table)

    def _apresentar_riscos(self):
        """Apresenta os riscos potenciais em formato de painel."""
        if not self.proposta["riscos"]:
            self.console.print(Panel(
                Text("Nenhum risco significativo identificado para esta reorganização.", style="green"),
                title="[bold green]Riscos Avaliados[/bold green]"
            ))
            return

        riscos_text = Text("", style="red")
        for risco in self.proposta["riscos"]:
            riscos_text.append(f"- {risco}\n")
        
        self.console.print(Panel(
            riscos_text,
            title="[bold red]Riscos Potenciais[/bold red]"
        ))
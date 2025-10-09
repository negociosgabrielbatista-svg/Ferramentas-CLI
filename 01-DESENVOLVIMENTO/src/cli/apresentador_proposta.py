# src/cli/apresentador_proposta.py

from typing import Dict
from rich.console import Console
from rich.panel import Panel
from rich.tree import Tree
from rich.table import Table
from rich.prompt import Confirm


class ApresentadorProposta:
    """Apresenta a proposta de reorganização ao usuário usando a biblioteca Rich."""

    def __init__(self, proposta: Dict):
        self.proposta = proposta
        self.console = Console()

    def apresentar_e_confirmar(self) -> bool:
        """Exibe toda a proposta e solicita a confirmação do usuário."""
        self._mostrar_header()
        self._mostrar_justificativa()
        self._mostrar_estrutura_sugerida()
        self._preview_mudancas()
        return self._confirmar()

    def _mostrar_header(self):
        """Exibe o cabeçalho da proposta."""
        self.console.print()
        self.console.print(
            Panel(
                f"[bold green]Uma nova estrutura de pastas foi sugerida para o seu projeto.[/bold green]\n\n"
                f"Baseado no template: [bold]{self.proposta.get('tipo_template', 'Desconhecido')}[/bold]",
                title="[bold cyan]AI DevTools - Organizador de Projeto[/bold cyan]",
                expand=False,
                border_style="cyan"
            )
        )
        self.console.print()

    def _mostrar_justificativa(self):
        """Exibe os benefícios e justificativas da mudança."""
        panel_content = ""
        for just in self.proposta.get("justificativa", []):
            panel_content += f"- {just}\n"
        if panel_content:
            self.console.print(
                Panel(
                    panel_content,
                    title="[bold]Por que organizar?[/bold]",
                    expand=False,
                    border_style="green"
                )
            )
            self.console.print()

    def _mostrar_estrutura_sugerida(self):
        """Exibe a nova estrutura de pastas em formato de árvore."""
        tree = Tree("[bold]Nova Estrutura de Pastas Sugerida[/bold]", guide_style="bold bright_blue")
        estrutura = self.proposta.get("estrutura_sugerida", {})
        for folder, desc in estrutura.items():
            tree.add(f"[blue]{folder}[/blue] - [i]{desc}[/i]")

        self.console.print(tree)
        self.console.print()

    def _preview_mudancas(self):
        """Mostra uma tabela com as principais movimentações de arquivos."""
        if not self.proposta.get("movimentacoes"):
            return

        table = Table(title="[bold]Plano de Ação[/bold]", expand=False, show_header=True, header_style="bold magenta")
        table.add_column("O que será movido", style="cyan")
        table.add_column("Para", style="magenta")
        table.add_column("Justificativa", style="green")

        for mov in self.proposta.get("movimentacoes", []):
            table.add_row(mov.get("de", "N/A"), mov.get("para", "N/A"), mov.get("descricao", "N/A"))
        self.console.print(table)
        self.console.print()

    def _confirmar(self) -> bool:
        """Pede a confirmação final do usuário."""
        return Confirm.ask("\n[bold]Deseja aplicar esta reorganização?[/bold]", default=False)

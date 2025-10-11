import click
from rich.console import Console
from rich.panel import Panel
from pathlib import Path
import sys

# Adicionar o caminho do diretório raiz do projeto ao sys.path
# Isso garante que os módulos em 'core' e 'cli' possam ser importados corretamente
# quando o script é executado de diferentes locais ou como um pacote.
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

# Imports dos nossos módulos core
from core.analisador_projeto import AnalisadorProjeto
from core.gerador_proposta import GeradorProposta
from cli.apresentador_proposta import ApresentadorProposta
from core.executor_reorganizacao import ExecutorReorganizacao
from core.gerador_claude import GeradorClaude
from core.gerador_gemini import GeradorGemini
from core.gerador_docs import GeradorDocs

@click.command()
@click.argument('project_path', type=click.Path(exists=True, file_okay=False, resolve_path=True), required=False)
@click.option('--init', is_flag=True, help='Inicializa um novo projeto com a estrutura de documentação V2.')
@click.option('--add-docs', is_flag=True, help='Adiciona a estrutura de documentação a um projeto existente.')
@click.option('--regen', is_flag=True, help='Regenera a documentação existente com base nas configurações atuais.')
@click.option('--yes', is_flag=True, help='Pular a confirmação e aplicar as mudanças automaticamente.')
def main(project_path, init, add_docs, regen, yes):
    """Analisa, propõe e gera configurações de IA para um projeto existente."""
    console = Console()

    if init or add_docs or regen:
        # Placeholder for the new auto-documentation logic
        if init:
            console.print(Panel("[bold yellow]Modo --init: Iniciando configuração interativa...[/bold yellow]"))
            # Aqui virá a lógica para chamar o questionary e o GeradorDocs
        
        if add_docs:
            console.print(Panel("[bold yellow]Modo --add-docs: Adicionando documentação...[/bold yellow]"))

        if regen:
            console.print(Panel("[bold yellow]Modo --regen: Regenerando documentação...[/bold yellow]"))
        
        # Por enquanto, apenas imprimimos a mensagem e saímos.
        # A implementação completa virá nos próximos passos.
        return

    # O código original continua aqui se nenhuma das novas flags for usada
    if not project_path:
        console.print("[bold red]Erro: O argumento PROJECT_PATH é obrigatório se nenhuma flag como --init for usada.[/bold red]")
        return
        
    base_path = Path(project_path)

    console.print(Panel(f"[bold cyan]Iniciando AI DevTools Auto-Configurator para:[/] {project_path}", expand=False))

    # 1. Análise
    try:
        with console.status("[bold green]Analisando o projeto..."):
            analisador = AnalisadorProjeto(project_path)
            analise_result = analisador.analisar()
        console.print("[green](+)[/green] Análise concluída.")
    except Exception as e:
        console.print(f"[bold red]Erro durante a análise do projeto: {e}[/bold red]")
        return

    # 2. Geração da Proposta
    # A análise do AnalisadorProjeto é mais rica, vamos adaptá-la para o GeradorProposta
    # que espera uma 'analise_estrutura' mais simples.
    # Esta é uma adaptação para compatibilizar as interfaces existentes.
    analise_para_proposta = {
        "tipos_arquivo": {ext: count for ext, count in analise_result.get("file_types", {}).items()},
        "problemas": analise_result.get("problemas_estrutura", [])
    }
    tipo_projeto_detectado = analise_result.get("tipo_projeto", "Geral")
    gerador_proposta = GeradorProposta(tipo_projeto_detectado, analise_para_proposta)
    proposta = gerador_proposta.gerar()

    # 3. Apresentação e Confirmação
    apresentador = ApresentadorProposta(proposta)
    # Se a flag --yes não for passada, pede a confirmação do usuário.
    if not yes and not apresentador.apresentar_e_confirmar():
        console.print("[yellow]Operação cancelada pelo usuário.[/yellow]")
        return

    # 4. Execução da Reorganização
    with console.status("[bold green]Executando reorganização..."):
        executor = ExecutorReorganizacao(project_path, proposta)
        sucesso_exec = executor.executar()
    if not sucesso_exec:
        console.print("[bold red]Erro ao reorganizar o projeto. Rollback executado.[/bold red]")
        # O log do executor pode ter mais detalhes
        return
    console.print("[green](+)[/green] Reorganização concluída.")

    # 5. Geração dos Arquivos de IA
    with console.status("[bold green]Gerando arquivos de configuração de IA..."):
        try:
            gerador_claude = GeradorClaude(project_path, analise_result, tipo_projeto_detectado)
            claude_md_content = gerador_claude.gerar()
            (base_path / "CLAUDE.md").write_text(claude_md_content, encoding="utf-8")

            gerador_gemini = GeradorGemini(project_path, analise_result, tipo_projeto_detectado)
            gemini_md_content = gerador_gemini.gerar()
            (base_path / "GEMINI.md").write_text(gemini_md_content, encoding="utf-8")
        except Exception as e:
            console.print(f"[bold red]Erro durante a geração dos arquivos de configuração: {e}[/bold red]")
            return
    console.print("[green](+)[/green] Arquivos CLAUDE.md e GEMINI.md gerados.")

    console.print(Panel("[bold green]>> Projeto configurado com sucesso! <<[/bold green]", expand=False))

if __name__ == "__main__":
    main()

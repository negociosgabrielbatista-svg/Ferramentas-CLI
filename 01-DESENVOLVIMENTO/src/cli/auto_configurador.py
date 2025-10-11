import click
import questionary
from pydantic import BaseModel
from rich.console import Console

class DocConfig(BaseModel):
    project_type: str
    project_name: str
    git_workflow: str
    num_phases: int
    team_size: int
    include_contributing: bool
    include_ci_examples: bool
    doc_language: str
    detail_level: str

def coletar_config_interativa() -> DocConfig:
    """Coleta configuração via perguntas interativas."""
    console = Console()
    console.print("\n[bold cyan]📝 Vamos personalizar a documentação do seu projeto![/]\n")

    # 1. Tipo de projeto
    tipo_projeto = questionary.select(
        "Qual o tipo do seu projeto?",
        choices=[
            "RAG System (LangChain, ChromaDB)",
            "Full-Stack (Backend + Frontend)",
            "Data Pipeline (ETL, Airflow)",
            "API REST (FastAPI, Django)",
            "CLI Tool",
            "Library/Package",
            "Outro"
        ]
    ).ask()

    # 2. Nome do projeto
    nome_projeto = questionary.text(
        "Nome do projeto:",
        default=Path.cwd().name
    ).ask()

    # 3. Git workflow
    git_workflow = questionary.select(
        "Qual workflow Git você prefere?",
        choices=[
            "GitFlow (branches: main, develop, feature/*, release/*)",
            "GitHub Flow (branches: main, feature/*)",
            "Trunk-Based (somente main)"
        ]
    ).ask()

    # 4. Número de fases
    num_fases = questionary.text(
        "Quantas fases você espera no desenvolvimento?",
        default="6"
    ).ask()

    # 5. Tamanho da equipe
    team_size = questionary.text(
        "Tamanho da equipe (número de desenvolvedores)?",
        default="5"
    ).ask()

    # 6. Features opcionais
    include_contributing = questionary.confirm(
        "Gerar CONTRIBUTING.md (para projetos open-source)?",
        default=False
    ).ask()

    include_ci_examples = questionary.confirm(
        "Incluir exemplos de CI/CD (GitHub Actions)?",
        default=True
    ).ask()

    # 7. Linguagem de documentação
    doc_language = questionary.select(
        "Idioma da documentação?",
        choices=["Português (PT-BR)", "English (EN)", "Español (ES)"]
    ).ask()

    # 8. Nível de detalhe
    detail_level = questionary.select(
        "Nível de detalhe dos documentos?",
        choices=[
            "Mínimo (roadmap básico, checklist simples)",
            "Padrão (completo, recomendado)",
            "Máximo (tudo + exemplos + diagramas)"
        ]
    ).ask()

    return DocConfig(
        project_type=tipo_projeto,
        project_name=nome_projeto,
        git_workflow=git_workflow,
        num_phases=int(num_fases),
        team_size=int(team_size),
        include_contributing=include_contributing,
        include_ci_examples=include_ci_examples,
        doc_language=doc_language,
        detail_level=detail_level
    )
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
            try:
                doc_config = coletar_config_interativa()
                console.print("\n[bold green]Configuração coletada:[/bold green]")
                console.print(str(doc_config.model_dump()))

                # Template path está na raiz de 01-DESENVOLVIMENTO/templates/docs
                # __file__ está em 01-DESENVOLVIMENTO/src/cli/auto_configurador.py
                # parent.parent.parent vai para 01-DESENVOLVIMENTO
                template_path = Path(__file__).parent.parent.parent / "templates" / "docs"
                gerador = GeradorDocs(doc_config.model_dump(), template_path)

                with console.status("[bold green]Gerando documentos...[/bold green]"):
                    documentos = gerador.gerar_todos()
                    
                    # O project_path no modo --init será o diretório atual
                    init_path = Path.cwd() 
                    
                    for file_name, content in documentos.items():
                        # Garante que o subdiretório .github exista, se necessário
                        if file_name.startswith('.github'):
                            (init_path / '.github').mkdir(exist_ok=True)
                        
                        file_path = init_path / file_name
                        file_path.write_text(content, encoding="utf-8")
                        console.log(f"Arquivo gerado: [cyan]{file_path}[/cyan]")

                console.print(Panel("[bold green]>> Documentação inicial do projeto gerada com sucesso! <<[/bold green]"))

            except Exception as e:
                console.print(f"[bold red]Ocorreu um erro durante o modo --init: {e}[/bold red]")
            
            return
        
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
        import json
        # Escrever analise_result para um arquivo temporário para depuração em testes
        (base_path / ".analise_result.json").write_text(json.dumps(analise_result), encoding="utf-8")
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

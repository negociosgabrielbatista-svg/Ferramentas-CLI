import sys
from pathlib import Path
import cProfile
import pstats

# Adicionar o caminho do src ao sys.path
sys.path.insert(0, str(Path(__file__).parent.parent))

from core.analisador_projeto import AnalisadorProjeto

def run_analysis(project_path):
    """Função wrapper para executar a análise do projeto."""
    print(f"Analisando o projeto em: {project_path}")
    try:
        analisador = AnalisadorProjeto(project_path)
        resultado = analisador.analisar()
        print("Análise concluída.")
        # print("Resultado:", resultado)
    except FileNotFoundError as e:
        print(f"Erro: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        project_to_analyze = sys.argv[1]
    else:
        # Usar o diretório pai do diretório '01-DESENVOLVIMENTO' como padrão
        project_to_analyze = str(Path(__file__).parent.parent.parent)

    # Criar o profiler
    profiler = cProfile.Profile()
    profiler.enable()

    # Executar a análise
    run_analysis(project_to_analyze)

    # Parar o profiler e imprimir os resultados
    profiler.disable()
    print("\n--- Resultados do Profiling (cProfile) ---")
    stats = pstats.Stats(profiler).sort_stats('cumulative')
    stats.print_stats(20) # Imprime as 20 funções mais lentas

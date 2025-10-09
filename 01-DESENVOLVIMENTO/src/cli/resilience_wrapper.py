# src/cli/resilience_wrapper.py

import time
import sys
import re

# Adiciona o diretório raiz do projeto ao sys.path para garantir que a importação funcione
# Isso permite que módulos como 'cli.auto_configurador' sejam encontrados.
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

# Importa a função principal do nosso core
from cli.auto_configurador import main as core_main

MAX_RETRIES = 3
BASE_DELAY_SECONDS = 2

API_ERROR_PATTERNS = [
    r"API Error", r"Resource exhausted", r"quota limitations",
    r"rateLimitExceeded", r"Connection reset by peer", r"Service Unavailable",
    r"Internal Server Error",
]

def run_with_resilience():
    """Executa a função core_main com retries automáticos em caso de falha de API."""
    for attempt in range(1, MAX_RETRIES + 1):
        print(f"\n➔ Tentativa {attempt} de {MAX_RETRIES} para executar o comando...", file=sys.stderr)
        try:
            # Chama a função core_main diretamente.
            # O Click usará automaticamente os argumentos de sys.argv.
            # O standalone_mode=False evita que o Click feche a aplicação.
            core_main(standalone_mode=False)

            # Se a função terminar sem levantar exceção, consideramos sucesso.
            print(f"\n✅ Sucesso na tentativa {attempt}!", file=sys.stderr)
            return

        except Exception as e:
            error_str = str(e)
            api_error_detected = any(re.search(pattern, error_str, re.IGNORECASE) for pattern in API_ERROR_PATTERNS)

            # Se o erro não for um erro de API conhecido, não tenta novamente.
            if not api_error_detected:
                print(f"\n❌ Erro não relacionado à API detectado. Abortando retries.", file=sys.stderr)
                # Re-levanta a exceção original para vermos o stack trace completo
                raise e

            print(f"\n❌ Falha na tentativa {attempt}. Motivo: {e}", file=sys.stderr)
            if attempt < MAX_RETRIES:
                delay = BASE_DELAY_SECONDS * (2 ** (attempt - 1))
                print(f"⌛ Aguardando {delay} segundos antes de re-tentar...", file=sys.stderr)
                time.sleep(delay)
            else:
                print(f"\n⛑ Falha final após {MAX_RETRIES} tentativas.", file=sys.stderr)
                sys.exit(1)

def main():
    """Entry point principal que invoca a lógica de resiliência."""
    # Os argumentos da linha de comando já estão em sys.argv.
    # A função run_with_resilience chamará o core_main, que o Click irá processar.
    run_with_resilience()

if __name__ == "__main__":
    main()
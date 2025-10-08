"""
[MODULO]: Resilience Wrapper para Gemini CLI
[OBJETIVO]: Envolve a execução do comando principal do CLI com lógica de retry automático e backoff exponencial em caso de falhas de API.
[INPUT]: Comando original do CLI e seus argumentos.
[OUTPUT]: Saída do comando original, com tentativas automáticas em caso de erro.
"""

import subprocess
import time
import sys
import re
from typing import List

MAX_RETRIES = 3
BASE_DELAY_SECONDS = 2

API_ERROR_PATTERNS = [
    r"API Error",
    r"Resource exhausted",
    r"quota limitations",
    r"rateLimitExceeded",
    r"Connection reset by peer",
    r"Service Unavailable",
    r"Internal Server Error",
]

def run_with_resilience(command_args: List[str]):
    """Executa um comando com retries automáticos em caso de falha de API."""
    for attempt in range(1, MAX_RETRIES + 1):
        print(f"\n➡️ Tentativa {attempt} de {MAX_RETRIES} para executar o comando...", file=sys.stderr)
        try:
            # Executa o comando como um subprocesso
            process = subprocess.run(
                command_args,
                capture_output=True,
                text=True, # Captura stdout e stderr como texto
                check=False # Não levanta exceção para códigos de saída diferentes de zero
            )

            stdout = process.stdout
            stderr = process.stderr

            # Verifica se há padrões de erro de API na saída
            api_error_detected = False
            for pattern in API_ERROR_PATTERNS:
                if re.search(pattern, stdout, re.IGNORECASE) or re.search(pattern, stderr, re.IGNORECASE):
                    api_error_detected = True
                    break
            
            if api_error_detected:
                raise Exception(f"Erro de API detectado na saída: {stdout}\n{stderr}")

            # Se não houve erro de API e o processo saiu com sucesso, imprime e retorna
            if process.returncode == 0:
                print(stdout, end='')
                print(stderr, end='')
                print(f"✅ Sucesso na tentativa {attempt}!", file=sys.stderr)
                return
            else:
                # Se o processo falhou por outro motivo, imprime o erro e tenta novamente
                print(f"❌ Comando falhou com código de saída {process.returncode}.", file=sys.stderr)
                print(stdout, end='', file=sys.stderr)
                print(stderr, end='', file=sys.stderr)
                raise Exception(f"Comando falhou com código de saída {process.returncode}")

        except Exception as e:
            print(f"❌ Falha na tentativa {attempt}. Motivo: {e}", file=sys.stderr)
            if attempt < MAX_RETRIES:
                delay = BASE_DELAY_SECONDS * (2 ** (attempt - 1)) # Exponential backoff
                print(f"⏳ Aguardando {delay} segundos antes de re-tentar...", file=sys.stderr)
                time.sleep(delay)
            else:
                print(f"⛔ Falha final após {MAX_RETRIES} tentativas.", file=sys.stderr)
                sys.exit(1) # Sai com código de erro

def main():
    # O primeiro argumento é o nome do script, os demais são os argumentos passados
    # para o comando original do CLI.
    # Precisamos invocar o 'ai-config' real.
    # O 'ai-config' é um entry_point, então precisamos encontrá-lo ou chamá-lo diretamente.
    # Por simplicidade, vamos assumir que o 'ai-config' está no PATH ou pode ser invocado
    # via 'python -m cli.auto_configurador'.
    
    # Para o MVP, vamos invocar o 'auto_configurador' diretamente via módulo Python.
    # O comando real a ser executado será algo como: python -m cli.auto_configurador [args]
    
    # Construir o comando real a ser executado
    # sys.argv[0] é o nome do script resilience_wrapper.py
    # sys.argv[1:] são os argumentos para o ai-config
    
    # O comando real será 'python -m cli.auto_configurador' seguido dos argumentos.
    # Precisamos garantir que o 'cli.auto_configurador' seja importável.
    # Para isso, o diretório 'src' precisa estar no PYTHONPATH.
    
    # Para este wrapper, vamos invocar o 'ai-config' como um subprocesso
    # usando o entry_point que será definido no setup.py.
    # O nome do comando será 'ai-config'.
    
    # O comando real a ser executado pelo wrapper será 'ai-config' + argumentos.
    
    # No setup.py, o entry_point será 'ai-config = cli.resilience_wrapper:main'
    # E o resilience_wrapper chamará o 'ai-config-core' (novo entry_point para o auto_configurador)
    
    # Para evitar recursão infinita, o wrapper precisa chamar um nome diferente.
    # Vamos definir um novo entry_point 'ai-config-core' para o auto_configurador.
    # E o 'ai-config' chamará este wrapper.
    
    # O comando real a ser executado pelo wrapper será 'ai-config-core' + argumentos.
    
    core_command = ["ai-config-core"] + sys.argv[1:]
    run_with_resilience(core_command)

if __name__ == "__main__":
    main()

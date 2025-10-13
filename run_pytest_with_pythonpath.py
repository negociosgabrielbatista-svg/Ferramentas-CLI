import os
import subprocess
import sys

# Caminho absoluto para o diretório src
src_path = os.path.abspath('01-DESENVOLVIMENTO/src')

# Caminho para o executável pytest no venv
pytest_executable = os.path.join('01-DESENVOLVIMENTO', 'venv', 'Scripts', 'pytest.exe')

# Definir PYTHONPATH
env = os.environ.copy()
env['PYTHONPATH'] = src_path + os.pathsep + env.get('PYTHONPATH', '')

# Comando para executar o pytest
command = [
    pytest_executable,
    '01-DESENVOLVIMENTO/tests/integration/test_mcp_integration.py',
    '-v',
    '-s'
]

print(f"Executando pytest com PYTHONPATH={env['PYTHONPATH']}")
result = subprocess.run(command, env=env, capture_output=True, text=True)

print(result.stdout)
print(result.stderr)
sys.exit(result.returncode)
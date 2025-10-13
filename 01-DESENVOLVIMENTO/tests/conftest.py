import sys
from pathlib import Path
import logging

# Adicionar o diretório 'src' ao sys.path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

# Configurar o logger raiz para DEBUG
logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')

# Configurar o logger 'mcp' para DEBUG também
logging.getLogger('mcp').setLevel(logging.DEBUG)
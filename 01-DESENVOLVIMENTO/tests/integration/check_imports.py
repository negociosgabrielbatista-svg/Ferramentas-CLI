import sys
import os

# Adicionar o diretório raiz do projeto ao PYTHONPATH
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'src')))

try:
    from mcp import ClaudeMCPClient, GeminiMCPClient
    from mcp.protocol import JSONRPCError
    from mcp.auth import DEV_TOKENS
    from mcp.server import app
    from fastapi.testclient import TestClient
    from httpx import AsyncClient
    import websockets
    import websockets.exceptions
    import uvicorn
    import pytest_asyncio
    import threading
    import logging
    from starlette.websockets import WebSocketState

    print("Todas as importações foram bem-sucedidas!")
except ImportError as e:
    print(f"Erro de importação: {e}")
except Exception as e:
    print(f"Ocorreu um erro inesperado: {e}")

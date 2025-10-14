import os
import pytest_asyncio
import threading
import logging
import pytest
import asyncio
import socket
from src.mcp import ClaudeMCPClient, GeminiMCPClient
from src.mcp.protocol import JSONRPCError
from src.mcp.auth import DEV_TOKENS
from src.mcp.server import app
from fastapi.testclient import TestClient
from httpx import AsyncClient
import websockets
import websockets.exceptions
import uvicorn
from starlette.websockets import WebSocketState

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
handler = logging.StreamHandler()
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)
logger.addHandler(handler)

def find_free_port():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(('localhost', 0))
        return s.getsockname()[1]

@pytest_asyncio.fixture(scope="session")
async def mcp_server():
    """Provides a FastAPI TestClient for the MCP server."""
    with TestClient(app) as client:
        yield client

@pytest.mark.asyncio
async def test_handoff_claude_to_gemini(mcp_server):
    """Test complete handoff flow: Claude → Gemini."""
    # Use the TestClient to connect to the WebSocket
    with mcp_server.websocket_connect(f"/ws/claude?token={DEV_TOKENS["claude"]}") as claude_ws:
        logger.info("[Test] Claude connected via TestClient.")
        # 1. Claude client conecta (simulado via TestClient)
        # ClaudeMCPClient is not needed for direct TestClient interaction

        with mcp_server.websocket_connect(f"/ws/gemini?token={DEV_TOKENS["gemini"]}") as gemini_ws:
            logger.info("[Test] Gemini connected via TestClient.")
            # 2. Gemini client conecta (simulado via TestClient)

            # 3. Claude faz handoff (simulado via TestClient)
            context = {"task": "test", "data": "importante"}
            request_id = "claude-req-1"
            message = {
                "jsonrpc": "2.0",
                "method": "handoff",
                "params": {
                    "to": "gemini",
                    "context": context,
                    "priority": "high",
                    "expires_in": 3600,
                },
                "id": request_id
            }
            claude_ws.send_json(message)
            logger.info(f"[Test] Claude sent handoff request: {message}")

            # Esperar a resposta do handoff para Claude
            claude_response = claude_ws.receive_json()
            logger.info(f"[Test] Claude received handoff response: {claude_response}")
            assert claude_response["result"]["status"] == "success"
            context_id = claude_response["result"]["context_id"]

            # Esperar a notificação de handoff para Gemini
            gemini_notification = gemini_ws.receive_json()
            logger.info(f"[Test] Gemini received handoff notification: {gemini_notification}")
            assert gemini_notification["method"] == "handoff_received"
            assert gemini_notification["params"]["context_id"] == context_id

            # 5. Gemini busca context (simulado via TestClient)
            request_id_gemini = "gemini-req-1"
            get_context_message = {
                "jsonrpc": "2.0",
                "method": "get_context",
                "params": {
                    "context_id": context_id,
                },
                "id": request_id_gemini
            }
            gemini_ws.send_json(get_context_message)
            logger.info(f"[Test] Gemini sent get_context request: {get_context_message}")

            gemini_context_response = gemini_ws.receive_json()
            logger.info(f"[Test] Gemini received get_context response: {gemini_context_response}")
            assert gemini_context_response["result"]["context"] == context

    # Desconectar clientes (TestClient gerencia automaticamente)

@pytest.mark.asyncio
async def test_authentication_invalid_token(mcp_server):
    """Test authentication with invalid token."""
    with pytest.raises(websockets.exceptions.InvalidStatus) as exc:
        with mcp_server.websocket_connect(
            f"/ws/claude?token=invalid_token"
        ) as ws:
            # A conexão deve falhar antes de chegar aqui
            pass
    assert exc.value.status_code == 401 # Ou o código de erro apropriado do FastAPI

@pytest.mark.asyncio
async def test_context_expiration(mcp_server):
    """Test context expiration."""
    with mcp_server.websocket_connect(f"/ws/claude?token={DEV_TOKENS["claude"]}") as claude_ws:
        with mcp_server.websocket_connect(f"/ws/gemini?token={DEV_TOKENS["gemini"]}") as gemini_ws:
            # Handoff com expires_in=1 segundo
            context = {"test": "data"}
            request_id = "claude-req-exp-1"
            message = {
                "jsonrpc": "2.0",
                "method": "handoff",
                "params": {
                    "to": "gemini",
                    "context": context,
                    "priority": "high",
                    "expires_in": 1,
                },
                "id": request_id
            }
            claude_ws.send_json(message)
            claude_response = claude_ws.receive_json()
            context_id = claude_response["result"]["context_id"]

            # Aguardar expiração
            await asyncio.sleep(2)

            # Tentar get_context (deve falhar)
            request_id_gemini = "gemini-req-exp-1"
            get_context_message = {
                "jsonrpc": "2.0",
                "method": "get_context",
                "params": {
                    "context_id": context_id,
                },
                "id": request_id_gemini
            }
            gemini_ws.send_json(get_context_message)
            gemini_context_response = gemini_ws.receive_json()

            assert "error" in gemini_context_response
            assert gemini_context_response["error"]["code"] == JSONRPCError.CONTEXT_EXPIRED.value
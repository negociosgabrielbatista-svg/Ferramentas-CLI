import pytest
import asyncio
import socket
from src.mcp import ClaudeMCPClient, GeminiMCPClient
from src.mcp.protocol import JSONRPCError
from src.mcp.auth import DEV_TOKENS # Adicionar
from src.mcp.server import app
from fastapi.testclient import TestClient
from httpx import AsyncClient
import websockets
import websockets.exceptions
import uvicorn
import pytest_asyncio

# Função auxiliar para encontrar uma porta livre
def find_free_port():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(('localhost', 0))
        return s.getsockname()[1]

@pytest_asyncio.fixture(scope="session")
async def mcp_server():
    """Start MCP server for testing."""
    port = find_free_port()
    server_url = f"ws://localhost:{port}" # URL para websockets
    http_url = f"http://localhost:{port}" # URL para HTTP (FastAPI TestClient)

    config = uvicorn.Config(app, host="127.0.0.1", port=port, log_level="info")
    server = uvicorn.Server(config)

    # Iniciar o servidor em segundo plano
    server_task = asyncio.create_task(server.serve())

    # Aguardar o servidor iniciar usando um mecanismo de espera ativo
    async with AsyncClient(base_url=http_url) as client:
        for _ in range(50): # Tentar por até 5 segundos (50 * 0.1s)
            try:
                response = await client.get("/health")
                if response.status_code == 200:
                    break
            except Exception:
                pass
            await asyncio.sleep(0.1)
        else:
            raise RuntimeError("MCP Server failed to start")

    yield server_url # Retornar a URL do servidor

    # Parar o servidor após os testes
    server_task.cancel()
    try:
        await server_task # Aguardar a tarefa ser cancelada
    except asyncio.CancelledError:
        pass # Esperado quando a tarefa é cancelada
    except SystemExit:
        pass # Capturar SystemExit do uvicorn

@pytest.mark.asyncio
async def test_handoff_claude_to_gemini(mcp_server):
    """Test complete handoff flow: Claude → Gemini."""
    server_url = mcp_server # Obter a URL do servidor da fixture
    # 1. Claude client conecta
    claude = ClaudeMCPClient(server_url=server_url, token=DEV_TOKENS["claude"]) # Usar token
    await claude.connect()

    # 2. Gemini client conecta
    gemini = GeminiMCPClient(server_url=server_url, token=DEV_TOKENS["gemini"]) # Usar token
    await gemini.connect()

    # 3. Claude faz handoff
    context = {"task": "test", "data": "importante"}
    result = await claude.handoff_to_gemini(context, priority="high")

    assert result["result"]["status"] == "success"
    context_id = result["result"]["context_id"]

    # 4. Gemini recebe notificação (async) - Mocking ou escuta real
    # Por enquanto, vamos assumir que a notificação foi recebida e Gemini sabe o context_id

    # 5. Gemini busca context
    ctx_result = await gemini.get_context(context_id)
    assert ctx_result["result"]["context"] == context

    # Desconectar clientes
    await claude.disconnect()
    await gemini.disconnect()

@pytest.mark.asyncio
async def test_authentication_invalid_token(mcp_server):
    """Test authentication with invalid token."""
    server_url = mcp_server # Obter a URL do servidor da fixture
    # Tentar conectar com token inválido
    # Tentar conectar com token inválido
    with pytest.raises(websockets.exceptions.InvalidStatus) as exc: # Mudar para InvalidStatus
        # Usar um token inválido que não seja um DEV_TOKEN
        await websockets.connect(
            f"{server_url}/ws/claude?token=invalid_token", # Usar a URL do servidor
            open_timeout=5 # Timeout curto para falhar rápido
        )

@pytest.mark.asyncio
async def test_context_expiration(mcp_server):
    """Test context expiration."""
    server_url = mcp_server # Obter a URL do servidor da fixture
    claude = ClaudeMCPClient(server_url=server_url, token=DEV_TOKENS["claude"]) # Usar token
    await claude.connect()

    gemini = GeminiMCPClient(server_url=server_url, token=DEV_TOKENS["gemini"]) # Usar token
    await gemini.connect()

    # Handoff com expires_in=1 segundo
    result = await claude.handoff_to_gemini(
        context={"test": "data"},
        expires_in=1
    )
    context_id = result["result"]["context_id"]

    # Aguardar expiração
    await asyncio.sleep(2)

    # Tentar get_context (deve falhar)
    ctx_result = await gemini.get_context(context_id)
    assert "error" in ctx_result
    assert ctx_result["error"]["code"] == JSONRPCError.CONTEXT_EXPIRED.value

    await claude.disconnect()
    await gemini.disconnect()

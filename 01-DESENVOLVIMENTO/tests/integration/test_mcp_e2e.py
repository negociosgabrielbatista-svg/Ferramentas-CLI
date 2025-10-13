"""
Testes E2E para MCP Server.
Valida handoff real entre Claude e Gemini.
"""

import pytest
import asyncio
import json
from src.mcp import ClaudeMCPClient, GeminiMCPClient
from src.mcp.server import app
import multiprocessing
import time

def run_server():
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=3000, log_level="error")

# Fixture para iniciar server em background
@pytest.fixture(scope="module")
def mcp_server():
    """Start MCP server for E2E tests."""
    # Start server em processo separado
    server_process = multiprocessing.Process(target=run_server)
    server_process.start()
    time.sleep(2)  # Aguardar server iniciar

    yield "http://127.0.0.1:3000"

    # Cleanup
    server_process.terminate()
    server_process.join()

@pytest.mark.asyncio
async def test_handoff_claude_to_gemini_e2e(mcp_server):
    """
    Teste E2E completo:
    1. Claude conecta
    2. Gemini conecta
    3. Claude faz handoff para Gemini
    4. Gemini recebe notificação
    5. Gemini busca context
    6. Validar dados recebidos
    """
    # 1. Claude conecta
    claude = ClaudeMCPClient(server_url="ws://127.0.0.1:3000")
    await claude.connect()

    # 2. Gemini conecta
    gemini = GeminiMCPClient(server_url="ws://127.0.0.1:3000")
    await gemini.connect()

    # 3. Claude faz handoff
    context_data = {
        "task": "test_e2e",
        "data": "importante",
        "timestamp": "2025-10-11"
    }

    result = await claude.handoff_to_gemini(
        context=context_data,
        priority="high"
    )

    # Validar resposta de handoff
    assert "result" in result
    assert result["result"]["status"] == "success"
    
    # 4. Gemini recebe notificação (async)
    # Consumir a notificação para evitar a race condition
    notification = json.loads(await gemini.ws.recv())
    assert notification["method"] == "handoff_received"
    context_id = notification["params"]["context_id"]


    # 5. Gemini busca context
    ctx_result = await gemini.get_context(context_id)

    # 6. Validar dados
    assert "result" in ctx_result
    assert ctx_result["result"]["context"] == context_data
    assert ctx_result["result"]["priority"] == "high"
    assert ctx_result["result"]["from"] == "claude"
    assert ctx_result["result"]["to"] == "gemini"

    # Cleanup
    await claude.disconnect()
    await gemini.disconnect()

@pytest.mark.asyncio
async def test_context_expiration_e2e(mcp_server):
    """Teste de expiração de contexto."""
    claude = ClaudeMCPClient(server_url="ws://127.0.0.1:3000")
    await claude.connect()

    gemini = GeminiMCPClient(server_url="ws://127.0.0.1:3000")
    await gemini.connect()

    # Handoff com expiração de 1 segundo
    result = await claude.handoff_to_gemini(
        context={"test": "expiration"},
        expires_in=1
    )

    # Consumir a notificação para evitar a race condition
    notification = json.loads(await gemini.ws.recv())
    assert notification["method"] == "handoff_received"
    context_id = notification["params"]["context_id"]

    # Aguardar expiração
    await asyncio.sleep(2)

    # Tentar buscar context expirado
    ctx_result = await gemini.get_context(context_id)

    # Deve retornar erro de context expirado
    assert "error" in ctx_result
    assert ctx_result["error"]["code"] == -32004  # CONTEXT_EXPIRED

    await claude.disconnect()
    await gemini.disconnect()

@pytest.mark.asyncio
async def test_authentication_failure_e2e(mcp_server):
    """Teste de autenticação inválida."""
    # Tentar conectar com token inválido
    claude = ClaudeMCPClient(
        server_url="ws://127.0.0.1:3000",
        token="token_invalido_123"
    )

    # Deve falhar ao conectar
    with pytest.raises(Exception):  # WebSocket close exception
        await claude.connect()

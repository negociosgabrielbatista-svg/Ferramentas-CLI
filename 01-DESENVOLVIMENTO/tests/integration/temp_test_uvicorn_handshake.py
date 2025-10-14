import pytest
import asyncio
import uvicorn
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from websockets.exceptions import ConnectionClosedOK
import websockets
import threading
import time
import logging

# Configurar logging para ver mais detalhes
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

app = FastAPI()

@app.websocket("/ws/test")
async def websocket_endpoint(websocket: WebSocket):
    logger.info("WebSocket endpoint hit.")
    await websocket.accept()
    logger.info("WebSocket accepted.")
    try:
        while True:
            data = await websocket.receive_text()
            logger.debug(f"Received: {data}")
            await websocket.send_text(f"Echo: {data}")
    except WebSocketDisconnect:
        logger.info("WebSocket disconnected.")
    except Exception as e:
        logger.error(f"Error in websocket_endpoint: {e}", exc_info=True)

async def run_server():
    """Runs the Uvicorn server in a separate thread."""
    config = uvicorn.Config(app, host="127.0.0.1", port=8000, log_level="info")
    server = uvicorn.Server(config)
    logger.info("Starting Uvicorn server...")
    await server.serve()
    logger.info("Uvicorn server stopped.")

@pytest.mark.asyncio
async def test_basic_websocket_handshake():
    """Tests if a basic WebSocket handshake can be completed."""
    server_task = None
    try:
        # Start server in a separate thread to not block the test's event loop
        server_loop = asyncio.new_event_loop()
        server_thread = threading.Thread(target=lambda: server_loop.run_until_complete(run_server()), daemon=True)
        server_thread.start()
        logger.info("Server thread started.")

        # Give server a moment to start up
        await asyncio.sleep(2)

        uri = "ws://127.0.0.1:8000/ws/test"
        logger.info(f"Client attempting to connect to {uri}")
        async with websockets.connect(uri, open_timeout=5) as ws:
            logger.info("Client connected successfully.")
            await ws.send("Hello from client")
            response = await ws.recv()
            logger.info(f"Client received: {response}")
            assert response == "Echo: Hello from client"
            logger.info("Test passed: received echo.")

    except asyncio.TimeoutError:
        pytest.fail("Client connection timed out during handshake.")
    except ConnectionClosedOK:
        pytest.fail("Client connection closed unexpectedly (OK).")
    except Exception as e:
        pytest.fail(f"An unexpected error occurred: {e}")
    finally:
        # Attempt to gracefully shut down the server
        if server_task:
            server_task.cancel()
            try:
                await server_task
            except asyncio.CancelledError:
                logger.info("Server task cancelled.")
            except Exception as e:
                logger.error(f"Error during server shutdown: {e}")
        logger.info("Test finished, attempting server shutdown.")
        # Give server a moment to shut down
        await asyncio.sleep(1)

"""
Gemini CLI MCP Client
Cliente MCP para integração com Gemini CLI.

Implementa JSON-RPC 2.0 client com autenticação.

Author: Claude Code (Elite System Architect)
Date: 2025-10-11
"""

import logging

logger = logging.getLogger(__name__)

import asyncio
import websockets
import json
import uuid
from typing import Dict, Any, Optional

from .auth import DEV_TOKENS

class GeminiMCPClient:
    """MCP Client for Gemini CLI com JSON-RPC 2.0 e autenticação."""

    def __init__(
        self,
        server_url: str = "ws://localhost:3000",
        client_id: str = "gemini",
        token: Optional[str] = None
    ):
        self.client_id = client_id
        self.token = token or DEV_TOKENS.get(client_id, "")
        self.server_url = f"{server_url}/ws/{client_id}?token={self.token}"
        self.ws: Optional[websockets.WebSocketClientProtocol] = None
        self.request_counter = 0
        self.pending_requests: Dict[str, asyncio.Future] = {}
        self.listener_task: Optional[asyncio.Task] = None

    async def connect(self):
        logger.debug(f"[{self.client_id}] Attempting to connect to {self.server_url} with open_timeout=5.")
        try:
            self.ws = await websockets.connect(self.server_url, open_timeout=5)
            logger.info(f"[{self.client_id}] Successfully connected to MCP Server: {self.server_url}")
            self.listener_task = asyncio.create_task(self._listen_for_messages())
            logger.debug(f"[{self.client_id}] Listener task created.")
        except asyncio.TimeoutError as e:
            logger.error(f"[{self.client_id}] Connection timed out after 5 seconds: {e}", exc_info=True)
            raise
        except websockets.exceptions.InvalidStatus as e:
            logger.error(f"[{self.client_id}] Connection failed with invalid status: {e.status_code} - {e.headers}", exc_info=True)
            raise
        except Exception as e:
            logger.error(f"[{self.client_id}] Unexpected error during connection: {e}", exc_info=True)
            raise

    async def disconnect(self):
        logger.debug(f"[{self.client_id}] Attempting to disconnect.")
        if self.ws:
            if self.listener_task:
                self.listener_task.cancel()
                try:
                    await self.listener_task
                    logger.debug(f"[{self.client_id}] Listener task cancelled and awaited.")
                except asyncio.CancelledError:
                    logger.debug(f"[{self.client_id}] Listener task was already cancelled.")
                except Exception as e:
                    logger.error(f"[{self.client_id}] Error awaiting listener task during disconnect: {e}", exc_info=True)
            await self.ws.close()
            logger.info(f"[{self.client_id}] Disconnected from MCP Server.")
        else:
            logger.debug(f"[{self.client_id}] No active WebSocket connection to disconnect.")

    async def _listen_for_messages(self):
        logger.debug(f"[{self.client_id}] Listener task started.")
        try:
            async for message in self.ws:
                logger.debug(f"[{self.client_id}] Received raw message: {message}")
                data = json.loads(message)
                logger.debug(f"[{self.client_id}] Received parsed data: {data}")
                request_id = data.get("id")
                if request_id and request_id in self.pending_requests and ("result" in data or "error" in data):
                    logger.debug(f"[{self.client_id}] Dispatching response for request_id: {request_id}")
                    future = self.pending_requests.pop(request_id)
                    if not future.done():
                        future.set_result(data)
                elif data.get("method") == "handoff_received":
                    logger.info(f"[{self.client_id}] 📥 Received handoff notification: {data['params']}")
                else:
                    logger.warning(f"[{self.client_id}] 🤷 Unhandled message: {data}")
        except asyncio.CancelledError:
            logger.info(f"[{self.client_id}] Listener task cancelled gracefully.")
        except websockets.exceptions.ConnectionClosedOK:
            logger.info(f"[{self.client_id}] Connection closed gracefully by server.")
        except websockets.exceptions.ConnectionClosedError as e:
            logger.error(f"[{self.client_id}] Connection closed with error: {e.code} - {e.reason}", exc_info=True)
        except Exception as e:
            logger.error(f"[{self.client_id}] Error in listener task: {e}", exc_info=True)

    def _generate_request_id(self) -> str:
        """Generate unique request ID."""
        self.request_counter += 1
        return f"gemini-req-{self.request_counter}"

    async def handoff_to_claude(
        self,
        context: Dict[str, Any],
        priority: str = "normal",
        expires_in: int = 3600
    ) -> Dict[str, Any]:
        """Handoff task to Claude Code usando JSON-RPC 2.0."""
        request_id = self._generate_request_id()
        future = asyncio.Future()
        self.pending_requests[request_id] = future

        # JSON-RPC 2.0 request
        message = {
            "jsonrpc": "2.0",
            "method": "handoff",
            "params": {
                "to": "claude",
                "context": context,
                "priority": priority,
                "expires_in": expires_in,
            },
            "id": request_id
        }

        await self.ws.send(json.dumps(message))
        response = await future
        return response

    async def get_context(self, context_id: str) -> Dict[str, Any]:
        """Retrieve context from MCP server."""
        request_id = self._generate_request_id()
        future = asyncio.Future()
        self.pending_requests[request_id] = future

        # JSON-RPC 2.0 request
        message = {
            "jsonrpc": "2.0",
            "method": "get_context",
            "params": {
                "context_id": context_id,
            },
            "id": request_id
        }

        await self.ws.send(json.dumps(message))
        response = await future
        return response

# Example usage
async def main():
    client = GeminiMCPClient()
    await client.connect()

    # Handoff task to Claude
    result = await client.handoff_to_claude({
        "task": "implement_feature",
        "feature": "semantic_search",
        "instructions": "Implement vector similarity search with ChromaDB",
        "files": [
            "src/search/vector_store.py",
            "src/search/embeddings.py"
        ]
    }, priority="high")

    print(f"Handoff result: {result}")

    # Listen for responses
    # async for handoff in client.listen_for_handoffs(): # Removido
    #     print(f"Processing handoff: {handoff}")
    #     # Process the handoff context
    #     break  # Exit after first handoff for demo

    await client.disconnect()

if __name__ == "__main__":
    asyncio.run(main())

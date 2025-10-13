"""
Gemini CLI MCP Client
Cliente MCP para integração com Gemini CLI.

Implementa JSON-RPC 2.0 client com autenticação.

Author: Claude Code (Elite System Architect)
Date: 2025-10-11
"""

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
        """Connect to MCP server."""
        self.ws = await websockets.connect(self.server_url)
        self.listener_task = asyncio.create_task(self._listen_for_messages())
        print(f"Connected to MCP Server: {self.server_url}")

    async def disconnect(self):
        """Disconnect from MCP server."""
        if self.ws:
            if self.listener_task:
                self.listener_task.cancel()
                try:
                    await self.listener_task
                except asyncio.CancelledError:
                    pass
            await self.ws.close()

    async def _listen_for_messages(self):
        """Listen for all incoming messages and dispatch them."""
        try:
            async for message in self.ws:
                data = json.loads(message)
                request_id = data.get("id")
                if request_id and request_id in self.pending_requests and ("result" in data or "error" in data):
                    # É uma resposta para uma requisição pendente
                    future = self.pending_requests.pop(request_id)
                    if not future.done():
                        future.set_result(data)
                elif data.get("method") == "handoff_received":
                    # É uma notificação de handoff
                    print(f"📥 Received handoff notification: {data['params']}")
                    # Aqui você pode enfileirar a notificação para processamento posterior
                else:
                    print(f"🤷 Unhandled message: {data}")
        except asyncio.CancelledError:
            print("Listener task cancelled.")
        except websockets.exceptions.ConnectionClosedOK:
            print("Connection closed gracefully.")
        except Exception as e:
            print(f"Error in listener task: {e}")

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

    async def listen_for_handoffs(self):
        """Listen for incoming handoffs from Claude."""
        async for message in self.ws:
            data = json.loads(message)
            if data.get("method") == "handoff_received":
                print(f"📥 Received handoff from Claude")
                print(f"Context ID: {data['params']['context_id']}")
                print(f"Context: {data['params']['context']}")
                print(f"Priority: {data['params']['priority']}")
                print(f"Expires at: {data['params']['expires_at']}")
                # Process handoff...
                yield data["params"]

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
    async for handoff in client.listen_for_handoffs():
        print(f"Processing handoff: {handoff}")
        # Process the handoff context
        break  # Exit after first handoff for demo

    await client.disconnect()

if __name__ == "__main__":
    asyncio.run(main())

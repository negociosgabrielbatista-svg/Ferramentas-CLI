"""
Claude Code MCP Client
Cliente MCP para integração com Claude Code.
"""

import asyncio
import websockets
import json
from typing import Dict, Any, Optional

class ClaudeMCPClient:
    """MCP Client for Claude Code."""

    def __init__(self, server_url: str = "ws://localhost:3000/ws/claude"):
        self.server_url = server_url
        self.ws: Optional[websockets.WebSocketClientProtocol] = None

    async def connect(self):
        """Connect to MCP server."""
        self.ws = await websockets.connect(self.server_url)
        print(f"✅ Connected to MCP Server: {self.server_url}")

    async def disconnect(self):
        """Disconnect from MCP server."""
        if self.ws:
            await self.ws.close()

    async def handoff_to_gemini(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Handoff task to Gemini CLI."""
        message = {
            "method": "handoff",
            "params": {
                "to": "gemini",
                "context": context
            }
        }

        await self.ws.send(json.dumps(message))
        response = await self.ws.recv()
        return json.loads(response)

    async def listen_for_handoffs(self):
        """Listen for incoming handoffs from Gemini."""
        async for message in self.ws:
            data = json.loads(message)
            if data.get("method") == "handoff_received":
                print(f"📥 Received handoff from Gemini")
                print(f"Context: {data['params']['context']}")
                # Process handoff...

# Example usage
async def main():
    client = ClaudeMCPClient()
    await client.connect()

    # Handoff task to Gemini
    result = await client.handoff_to_gemini({
        "task": "optimize_performance",
        "file": "src/core/analisador_projeto.py",
        "instructions": "Reduce analysis time by 50%"
    })

    print(f"Handoff result: {result}")

    # Listen for responses
    await client.listen_for_handoffs()

if __name__ == "__main__":
    asyncio.run(main())

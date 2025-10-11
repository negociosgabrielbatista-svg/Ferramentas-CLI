"""
MCP Server - Model Context Protocol Server
Gerencia handoffs entre Claude Code e Gemini CLI.
"""

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from typing import Dict, Any, Optional
import json
import asyncio
from datetime import datetime
import uuid

app = FastAPI(title="MCP Server V2.0")

class MCPServer:
    """MCP Server para handoff entre AIs."""

    def __init__(self):
        self.connections: Dict[str, WebSocket] = {}
        self.contexts: Dict[str, Dict[str, Any]] = {}

    async def handle_connection(self, websocket: WebSocket, client_id: str):
        """Handle WebSocket connection."""
        await websocket.accept()
        self.connections[client_id] = websocket

        try:
            while True:
                data = await websocket.receive_text()
                message = json.loads(data)
                response = await self.handle_message(client_id, message)
                await websocket.send_json(response)
        except WebSocketDisconnect:
            del self.connections[client_id]

    async def handle_message(self, client_id: str, message: Dict[str, Any]) -> Dict[str, Any]:
        """Handle JSON-RPC message."""
        method = message.get("method")
        params = message.get("params", {})

        if method == "handoff":
            return await self.handle_handoff(client_id, params)
        elif method == "get_context":
            return await self.get_context(params.get("context_id"))
        else:
            return {"error": f"Unknown method: {method}"}

    async def handle_handoff(self, from_client: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """Handle handoff request."""
        to_client = params.get("to")
        context = params.get("context")

        # Store context
        context_id = str(uuid.uuid4())
        self.contexts[context_id] = {
            "from": from_client,
            "to": to_client,
            "context": context,
            "timestamp": datetime.now().isoformat()
        }

        # Notify target client
        if to_client in self.connections:
            await self.connections[to_client].send_json({
                "method": "handoff_received",
                "params": {
                    "context_id": context_id,
                    "from": from_client,
                    "context": context
                }
            })

        return {"result": {"context_id": context_id, "status": "success"}}

    async def get_context(self, context_id: str) -> Dict[str, Any]:
        """Get stored context."""
        if context_id in self.contexts:
            return {"result": self.contexts[context_id]}
        else:
            return {"error": "Context not found"}

mcp_server = MCPServer()

@app.websocket("/ws/{client_id}")
async def websocket_endpoint(websocket: WebSocket, client_id: str):
    """WebSocket endpoint for MCP clients."""
    await mcp_server.handle_connection(websocket, client_id)

@app.get("/health")
async def health():
    """Health check endpoint."""
    return {"status": "healthy", "connections": len(mcp_server.connections)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=3000)

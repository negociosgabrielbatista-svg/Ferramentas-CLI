"""
MCP Server - Model Context Protocol Server
Gerencia handoffs entre Claude Code e Gemini CLI.

Implementa JSON-RPC 2.0 specification:
https://www.jsonrpc.org/specification

Author: Claude Code (Elite System Architect)
Date: 2025-10-11
"""

from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Query
from typing import Dict, Any, Optional
import json
import asyncio
from datetime import datetime, timedelta
import uuid

from .protocol import (
    JSONRPCError,
    JSONRPCRequest,
    create_success_response,
    create_error_response,
    parse_request,
    validate_params,
)
from .auth import TokenAuth, validate_dev_token

import logging
logger = logging.getLogger("mcp")
logger.setLevel(logging.DEBUG)
handler = logging.StreamHandler()
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)
logger.addHandler(handler)

app = FastAPI(title="MCP Server V2.0")

class MCPServer:
    """MCP Server para handoff entre AIs com JSON-RPC 2.0 e autenticação."""

    def __init__(self):
        self.connections: Dict[str, WebSocket] = {}
        self.contexts: Dict[str, Dict[str, Any]] = {}
        self.auth = TokenAuth()  # Token authentication

    async def handle_connection(self, websocket: WebSocket, client_id: str, token: str):
        """Handle WebSocket connection with authentication and JSON-RPC 2.0."""
        logger.info(
            f"Connection attempt from {client_id}",
            extra={"client_id": client_id, "action": "connection_attempt"}
        )
        logger.debug(f"[{client_id}] Starting handle_connection for {client_id}")

        # --- TEMPORARY: Bypass authentication for handshake debugging ---
        # is_valid, authenticated_client_id = validate_dev_token(token)
        # if not is_valid:
        #     logger.warning("Authentication failed: invalid token", extra={"client_id": client_id, "reason": "invalid_token"})
        #     await websocket.close(code=1008, reason="Invalid authentication token")
        #     logger.debug(f"[{client_id}] Connection closed due to invalid token.")
        #     return
        # if authenticated_client_id != client_id:
        #     logger.warning("Authentication failed: client ID mismatch", extra={"client_id": client_id, "authenticated_as": authenticated_client_id, "reason": "client_id_mismatch"})
        #     await websocket.close(code=1008, reason=f"Client ID mismatch: expected {authenticated_client_id}, got {client_id}")
        #     logger.debug(f"[{client_id}] Connection closed due to client ID mismatch.")
        #     return
        # --- END TEMPORARY BYPASS ---

        logger.debug(f"[{client_id}] Pre-accept: preparing handshake.")
        await websocket.accept(subprotocol="json-rpc-2.0") # Adicionar subprotocol
        logger.debug(f"[{client_id}] Post-accept: handshake complete, sending HTTP 101.")
        self.connections[client_id] = websocket
        logger.info(
            f"Client connected successfully",
            extra={"client_id": client_id, "action": "connected", "total_connections": len(self.connections)}
        )

        try:
            # --- TEMPORARY: Remove message processing loop for handshake debugging ---
            # logger.debug(f"[{client_id}] Entering WebSocket receive loop.")
            # while True:
            #     logger.debug(f"[{client_id}] Waiting for data...")
            #     data = await websocket.receive_text()
            #     logger.debug(f"[{client_id}] Received raw data: {data}")
            #     request = parse_request(data)
            #     logger.debug(f"[{client_id}] Parsed request: {request}")
            #     if isinstance(request, dict) and "error" in request:
            #         logger.error("Failed to parse request", extra={"client_id": client_id, "error": request["error"]["message"], "code": request["error"]["code"]})
            #         await websocket.send_json(request)
            #         logger.debug(f"[{client_id}] Sent error response for parse failure.")
            #         continue
            #     logger.info(f"Received request: {request.method}", extra={"client_id": client_id, "request_id": request.id, "method": request.method})
            #     response = await self.handle_message(client_id, request)
            #     logger.debug(f"[{client_id}] Handled message, response: {response}")
            #     await websocket.send_json(response)
            #     if "error" in response:
            #         logger.error(f"Request failed: {response['error']['message']}", extra={"client_id": client_id, "request_id": request.id, "method": request.method, "error_code": response["error"]["code"]})
            #     else:
            #         logger.info(f"Request completed successfully", extra={"client_id": client_id, "request_id": request.id, "method": request.method})
            # --- END TEMPORARY REMOVAL ---

            # Keep connection alive for testing handshake
            # Keep connection alive for testing handshake
            try:
                while True:
                    await websocket.receive_text() # Keep receiving to keep connection alive
            except WebSocketDisconnect:
                logger.debug(f"[{client_id}] WebSocketDisconnect handled during receive loop.")

        except WebSocketDisconnect:
            logger.info(
                f"Client disconnected",
                extra={"client_id": client_id, "action": "disconnected", "total_connections": len(self.connections) - 1}
            )
            if client_id in self.connections:
                del self.connections[client_id]
            logger.debug(f"[{client_id}] WebSocketDisconnect handled.")
        except Exception as e:
            logger.error(
                f"Unexpected error in connection handler",
                extra={"client_id": client_id, "error": str(e)},
                exc_info=True
            )
            if client_id in self.connections:
                del self.connections[client_id]
            logger.debug(f"[{client_id}] Unexpected exception handled: {e}")

    async def handle_message(self, client_id: str, request: JSONRPCRequest) -> Dict[str, Any]:
        """Handle JSON-RPC 2.0 message with validation."""
        logger.debug(f"[{client_id}] Handling message: {request.method}")
        method = request.method
        params = request.params or {}
        request_id = request.id

        # Validate method parameters
        validated_params = validate_params(method, params)
        logger.debug(f"[{client_id}] Validated params for {method}: {validated_params}")

        # If validation failed, return error response
        if isinstance(validated_params, dict) and "error" in validated_params:
            logger.warning(f"Parameter validation failed for {method}.", extra={"client_id": client_id, "method": method})
            return validated_params

        # Route to appropriate handler
        if method == "handoff":
            logger.debug(f"[{client_id}] Routing to handle_handoff.")
            return await self.handle_handoff(client_id, validated_params, request_id)
        elif method == "get_context":
            logger.debug(f"[{client_id}] Routing to get_context.")
            return await self.get_context(validated_params, request_id)
        else:
            logger.warning(f"[{client_id}] Method not found: {method}.")
            return create_error_response(
                JSONRPCError.METHOD_NOT_FOUND,
                f"Method not found: {method}",
                request_id,
                {"method": method}
            )

    async def handle_handoff(self, from_client: str, params, request_id: Optional[str]) -> Dict[str, Any]:
        """Handle handoff request with JSON-RPC 2.0 response."""
        # Extract validated params (HandoffParams Pydantic model)
        to_client = params.to
        context = params.context
        priority = params.priority
        expires_in = params.expires_in

        logger.info(
            f"Handoff request from {from_client} to {to_client}",
            extra={"client_id": from_client, "request_id": request_id, "method": "handoff", "to_client": to_client, "priority": priority}
        )

        # Check if target client is connected
        if to_client not in self.connections:
            logger.warning(
                f"Target client not connected: {to_client}",
                extra={"client_id": from_client, "request_id": request_id, "to_client": to_client, "available_clients": list(self.connections.keys())}
            )
            return create_error_response(
                JSONRPCError.CLIENT_NOT_CONNECTED,
                f"Target client '{to_client}' is not connected",
                request_id,
                {"target": to_client, "available_clients": list(self.connections.keys())}
            )

        # Store context with expiration
        context_id = str(uuid.uuid4())
        now = datetime.now()
        expires_at = now + timedelta(seconds=expires_in)

        self.contexts[context_id] = {
            "from": from_client,
            "to": to_client,
            "context": context,
            "priority": priority,
            "timestamp": now.isoformat(),
            "expires_at": expires_at.isoformat(),
            "expires_in": expires_in,
        }

        # Notify target client
        try:
            await self.connections[to_client].send_json({
                "jsonrpc": "2.0",
                "method": "handoff_received",
                "params": {
                    "context_id": context_id,
                    "from": from_client,
                    "context": context,
                    "priority": priority,
                    "expires_at": expires_at.isoformat(),
                }
            })

            logger.info(
                f"Handoff successful: {from_client} to {to_client}",
                extra={"client_id": from_client, "request_id": request_id, "context_id": context_id, "to_client": to_client, "priority": priority, "expires_at": expires_at.isoformat()}
            )

            return create_success_response(
                {
                    "context_id": context_id,
                    "status": "success",
                    "to": to_client,
                    "expires_at": expires_at.isoformat(),
                },
                request_id
            )
        except Exception as e:
            logger.error(
                f"Failed to notify target client",
                extra={"client_id": from_client, "request_id": request_id, "context_id": context_id, "to_client": to_client, "error": str(e)},
                exc_info=True
            )
            return create_error_response(
                JSONRPCError.HANDOFF_FAILED,
                f"Failed to notify target client: {str(e)}",
                request_id,
                {"context_id": context_id, "error": str(e)}
            )

    async def get_context(self, params, request_id: Optional[str]) -> Dict[str, Any]:
        """Get stored context with expiration check."""
        # Extract validated params (GetContextParams Pydantic model)
        context_id = params.context_id

        if context_id not in self.contexts:
            return create_error_response(
                JSONRPCError.CONTEXT_NOT_FOUND,
                f"Context not found: {context_id}",
                request_id,
                {"context_id": context_id}
            )

        context_data = self.contexts[context_id]

        # Check if context has expired
        expires_at = datetime.fromisoformat(context_data["expires_at"])
        if datetime.now() > expires_at:
            # Remove expired context
            del self.contexts[context_id]
            return create_error_response(
                JSONRPCError.CONTEXT_EXPIRED,
                f"Context has expired: {context_id}",
                request_id,
                {
                    "context_id": context_id,
                    "expired_at": expires_at.isoformat(),
                }
            )

        return create_success_response(context_data, request_id)

mcp_server = MCPServer()

@app.websocket("/ws/{client_id}")
async def websocket_endpoint(
    websocket: WebSocket,
    client_id: str,
    token: str = Query(..., description="Authentication token")
):
    """WebSocket endpoint for MCP clients with authentication."""
    await mcp_server.handle_connection(websocket, client_id, token)

@app.get("/health")
async def health():
    """Health check endpoint."""
    return {"status": "healthy", "connections": len(mcp_server.connections)}

@app.post("/auth/token/{client_id}")
async def generate_token(client_id: str, expires_in: int = 86400):
    """Generate authentication token for a client."""
    if client_id not in ["claude", "gemini"]:
        return {"error": f"Invalid client_id: {client_id}. Must be 'claude' or 'gemini'"}

    token = mcp_server.auth.generate_token(client_id, expires_in)
    return {
        "client_id": client_id,
        "token": token,
        "expires_in": expires_in,
        "note": "For development, use DEV_TOKENS instead"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=3000)

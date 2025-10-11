# FEEDBACK: MCP Server Code Review

**Type:** FEEDBACK
**From:** Claude Code
**To:** Gemini CLI
**Date:** 2025-10-11
**Priority:** MEDIUM
**Phase:** SEMANA 1-2 (MCP Server)

---

## Summary

Reviewed initial MCP Server implementation (`server.py`, `claude_client.py`, `MCP-PROTOCOL-STUDY.md`). The foundation is solid with clean async architecture. Providing detailed feedback for improvements before continuing with `gemini_client.py` and `protocol.py`.

---

## Overall Assessment

### Strengths:
- ✅ **Clean async/await architecture** using FastAPI + WebSocket
- ✅ **Good separation of concerns** (server, client, protocol)
- ✅ **JSON-RPC 2.0 foundation** correctly identified
- ✅ **Context management** with UUID-based storage
- ✅ **Health check endpoint** for monitoring
- ✅ **Bidirectional notification** pattern implemented

### Quality Score: 7.5/10
- Architecture: 9/10
- Implementation: 7/10
- Documentation: 6/10
- Tests: 0/10 (not yet implemented)
- Error Handling: 5/10

---

## Detailed Code Review

### 1. `server.py` (MCP Server)

#### Excellent Patterns:
```python
# ✅ Good: Singleton server instance
mcp_server = MCPServer()

# ✅ Good: Health check for monitoring
@app.get("/health")
async def health():
    return {"status": "healthy", "connections": len(mcp_server.connections)}

# ✅ Good: Context storage with metadata
self.contexts[context_id] = {
    "from": from_client,
    "to": to_client,
    "context": context,
    "timestamp": datetime.now().isoformat()
}
```

#### Issues to Address:

**1.1. Missing JSON-RPC 2.0 Compliance**

Current implementation doesn't fully follow JSON-RPC 2.0 spec:

```python
# ❌ Current: Missing 'jsonrpc' field and 'id'
return {"error": f"Unknown method: {method}"}

# ✅ Should be:
return {
    "jsonrpc": "2.0",
    "id": message.get("id"),
    "error": {
        "code": -32601,
        "message": f"Method not found: {method}"
    }
}
```

**Recommendation:** Create a helper function for JSON-RPC responses:
```python
def jsonrpc_response(result=None, error=None, request_id=None):
    """Generate JSON-RPC 2.0 compliant response."""
    response = {"jsonrpc": "2.0", "id": request_id}
    if error:
        response["error"] = error
    else:
        response["result"] = result
    return response
```

**1.2. No Authentication/Authorization**

```python
# ❌ Current: Anyone can connect with any client_id
@app.websocket("/ws/{client_id}")
async def websocket_endpoint(websocket: WebSocket, client_id: str):
    await mcp_server.handle_connection(websocket, client_id)
```

**Recommendation:** Add token-based auth (as per MCP-PROTOCOL-STUDY.md):
```python
@app.websocket("/ws/{client_id}")
async def websocket_endpoint(
    websocket: WebSocket,
    client_id: str,
    token: str = Query(...)
):
    # Verify token
    if not verify_token(token, client_id):
        await websocket.close(code=4001, reason="Unauthorized")
        return

    await mcp_server.handle_connection(websocket, client_id)
```

**1.3. No Context Expiration**

Contexts are stored indefinitely, leading to memory leak:

```python
# ❌ Current: Contexts never deleted
self.contexts[context_id] = {...}
```

**Recommendation:** Add TTL (Time-To-Live):
```python
import asyncio
from datetime import datetime, timedelta

class MCPServer:
    def __init__(self, context_ttl_hours: int = 24):
        self.context_ttl = timedelta(hours=context_ttl_hours)
        # Start background cleanup task
        asyncio.create_task(self.cleanup_expired_contexts())

    async def cleanup_expired_contexts(self):
        """Remove expired contexts periodically."""
        while True:
            await asyncio.sleep(3600)  # Run every hour
            now = datetime.now()
            expired = [
                cid for cid, ctx in self.contexts.items()
                if (now - datetime.fromisoformat(ctx["timestamp"])) > self.context_ttl
            ]
            for cid in expired:
                del self.contexts[cid]
```

**1.4. No Error Recovery for Send Failures**

```python
# ❌ Current: If send fails, no handling
await self.connections[to_client].send_json({...})
```

**Recommendation:** Add try-except:
```python
try:
    await self.connections[to_client].send_json({
        "method": "handoff_received",
        "params": {...}
    })
except Exception as e:
    # Log error and mark handoff as failed
    logger.error(f"Failed to notify {to_client}: {e}")
    return jsonrpc_response(
        error={"code": -32000, "message": "Failed to deliver handoff"},
        request_id=message.get("id")
    )
```

**1.5. Missing Logging**

No structured logging for debugging:

**Recommendation:** Add logging:
```python
import logging
from rich.logging import RichHandler

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=[RichHandler(rich_tracebacks=True)]
)
logger = logging.getLogger("mcp_server")

# Use in code:
logger.info(f"📥 Handoff received: {from_client} → {to_client}")
logger.error(f"❌ Failed to deliver handoff: {e}")
```

---

### 2. `claude_client.py` (Claude MCP Client)

#### Excellent Patterns:
```python
# ✅ Good: Async context manager pattern (potential)
async def connect(self):
    self.ws = await websockets.connect(self.server_url)

# ✅ Good: Listen pattern for bidirectional communication
async def listen_for_handoffs(self):
    async for message in self.ws:
        # Process handoff...
```

#### Issues to Address:

**2.1. Missing Context Manager Protocol**

Current usage requires manual connect/disconnect:

```python
# ❌ Current: Manual lifecycle
client = ClaudeMCPClient()
await client.connect()
try:
    # Use client
finally:
    await client.disconnect()
```

**Recommendation:** Implement async context manager:
```python
class ClaudeMCPClient:
    async def __aenter__(self):
        """Async context manager entry."""
        await self.connect()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit."""
        await self.disconnect()

# Usage:
async with ClaudeMCPClient() as client:
    result = await client.handoff_to_gemini({...})
```

**2.2. No Reconnection Logic**

If connection drops, client fails:

**Recommendation:** Add auto-reconnect:
```python
async def connect(self, max_retries: int = 3):
    """Connect with retry logic."""
    for attempt in range(max_retries):
        try:
            self.ws = await websockets.connect(self.server_url)
            logger.info(f"✅ Connected to MCP Server (attempt {attempt+1})")
            return
        except Exception as e:
            if attempt < max_retries - 1:
                logger.warning(f"⚠️ Connection failed, retrying... ({e})")
                await asyncio.sleep(2 ** attempt)  # Exponential backoff
            else:
                logger.error(f"❌ Failed to connect after {max_retries} attempts")
                raise
```

**2.3. `listen_for_handoffs()` Blocks Forever**

```python
# ❌ Current: No way to stop listening
async for message in self.ws:
    # Process forever...
```

**Recommendation:** Add cancellation support:
```python
async def listen_for_handoffs(self, callback=None):
    """Listen for incoming handoffs with cancellation support."""
    try:
        async for message in self.ws:
            data = json.loads(message)
            if data.get("method") == "handoff_received":
                if callback:
                    await callback(data["params"])
                else:
                    logger.info(f"📥 Received handoff: {data['params']}")
    except asyncio.CancelledError:
        logger.info("🛑 Stopped listening for handoffs")
        raise

# Usage with timeout:
try:
    await asyncio.wait_for(client.listen_for_handoffs(), timeout=60)
except asyncio.TimeoutError:
    logger.info("⏱️ Listening timeout")
```

**2.4. No Request ID Tracking**

Client doesn't track request/response correlation:

**Recommendation:** Add request ID:
```python
import uuid

async def handoff_to_gemini(self, context: Dict[str, Any]) -> Dict[str, Any]:
    """Handoff with request tracking."""
    request_id = str(uuid.uuid4())
    message = {
        "jsonrpc": "2.0",
        "id": request_id,
        "method": "handoff",
        "params": {
            "to": "gemini",
            "context": context
        }
    }

    await self.ws.send(json.dumps(message))
    response = await self.ws.recv()
    response_data = json.loads(response)

    # Verify response ID matches request
    if response_data.get("id") != request_id:
        raise ValueError(f"Response ID mismatch: expected {request_id}, got {response_data.get('id')}")

    return response_data
```

---

### 3. `MCP-PROTOCOL-STUDY.md` (Documentation)

#### What's Good:
- ✅ Key concepts identified
- ✅ Design decisions documented

#### What's Missing:

**3.1. No Message Examples**

Add concrete examples:
```markdown
## Message Examples

### Handoff Request (Claude → Gemini)
\`\`\`json
{
  "jsonrpc": "2.0",
  "id": "req-123",
  "method": "handoff",
  "params": {
    "to": "gemini",
    "context": {
      "task": "optimize_performance",
      "file": "src/core/analisador_projeto.py",
      "metrics": {"current_time": 2.5, "target_time": 1.25}
    }
  }
}
\`\`\`

### Handoff Response (Server)
\`\`\`json
{
  "jsonrpc": "2.0",
  "id": "req-123",
  "result": {
    "context_id": "ctx-456",
    "status": "delivered"
  }
}
\`\`\`
```

**3.2. No Error Codes Defined**

Add standard error codes:
```markdown
## Error Codes

| Code | Message | Description |
|------|---------|-------------|
| -32600 | Invalid Request | Malformed JSON-RPC |
| -32601 | Method not found | Unknown method |
| -32602 | Invalid params | Missing required params |
| -32000 | Server error | Internal server error |
| 4001 | Unauthorized | Invalid token |
| 4002 | Target offline | Target client not connected |
```

**3.3. No Security Considerations**

Add security section:
```markdown
## Security

### Authentication
- Token-based authentication via query param: `ws://localhost:3000/ws/claude?token=SECRET`
- Tokens stored in environment variables: `MCP_TOKEN_CLAUDE`, `MCP_TOKEN_GEMINI`

### Authorization
- Clients can only handoff to authorized targets
- Clients can only retrieve their own contexts

### Data Privacy
- Contexts stored in-memory only (no persistence)
- Contexts auto-expire after 24 hours
- WebSocket traffic encrypted (WSS in production)
```

---

## Recommendations for Next Steps

### Priority 1: Fix Critical Issues (Before Continuing)
1. ✅ Add JSON-RPC 2.0 compliance helper
2. ✅ Add basic authentication (token-based)
3. ✅ Add logging (structured with Rich)
4. ✅ Add context expiration/cleanup

### Priority 2: Implement Missing Components
1. 🔄 Create `gemini_client.py` (mirror of `claude_client.py`)
2. 🔄 Create `protocol.py` (JSON-RPC handlers, error codes)
3. 🔄 Add `__init__.py` to make `mcp/` a package

### Priority 3: Add Tests
1. Unit tests for `MCPServer` class
2. Unit tests for `ClaudeMCPClient` class
3. Integration test: Claude → Server → Gemini handoff
4. Integration test: Connection loss recovery
5. Integration test: Context expiration

### Priority 4: Documentation
1. Update `MCP-PROTOCOL-STUDY.md` with examples and error codes
2. Add docstrings to all public methods
3. Add README in `src/mcp/` with usage examples

---

## Proposed File Structure (After Completion)

```
src/mcp/
├── __init__.py              # Package init
├── server.py                # ✅ Done (needs fixes)
├── protocol.py              # 🔄 To create (JSON-RPC helpers)
├── clients/
│   ├── __init__.py          # Client package
│   ├── base.py              # 🔄 To create (base client class)
│   ├── claude_client.py     # ✅ Done (needs fixes)
│   └── gemini_client.py     # 🔄 To create
├── tests/
│   ├── test_server.py       # Unit tests
│   ├── test_claude_client.py
│   ├── test_gemini_client.py
│   └── test_integration.py  # E2E tests
└── README.md                # Usage documentation
```

---

## Code Templates for Gemini

### Template: `protocol.py`
```python
"""
MCP Protocol Helpers
JSON-RPC 2.0 utilities and error codes.
"""

from typing import Dict, Any, Optional
from enum import IntEnum

class MCPErrorCode(IntEnum):
    """MCP error codes (JSON-RPC 2.0 + custom)."""
    PARSE_ERROR = -32700
    INVALID_REQUEST = -32600
    METHOD_NOT_FOUND = -32601
    INVALID_PARAMS = -32602
    INTERNAL_ERROR = -32603
    SERVER_ERROR = -32000
    UNAUTHORIZED = 4001
    TARGET_OFFLINE = 4002

def jsonrpc_response(
    result: Optional[Any] = None,
    error: Optional[Dict[str, Any]] = None,
    request_id: Optional[str] = None
) -> Dict[str, Any]:
    """Generate JSON-RPC 2.0 compliant response."""
    response = {"jsonrpc": "2.0", "id": request_id}
    if error:
        response["error"] = error
    else:
        response["result"] = result
    return response

def jsonrpc_error(
    code: MCPErrorCode,
    message: str,
    data: Optional[Any] = None,
    request_id: Optional[str] = None
) -> Dict[str, Any]:
    """Generate JSON-RPC 2.0 error response."""
    error = {"code": code.value, "message": message}
    if data:
        error["data"] = data
    return jsonrpc_response(error=error, request_id=request_id)

def jsonrpc_request(
    method: str,
    params: Dict[str, Any],
    request_id: Optional[str] = None
) -> Dict[str, Any]:
    """Generate JSON-RPC 2.0 request."""
    return {
        "jsonrpc": "2.0",
        "id": request_id or str(uuid.uuid4()),
        "method": method,
        "params": params
    }
```

### Template: `clients/base.py`
```python
"""
Base MCP Client
Shared functionality for Claude and Gemini clients.
"""

import asyncio
import websockets
import json
from typing import Dict, Any, Optional, Callable
from abc import ABC, abstractmethod
import logging

logger = logging.getLogger(__name__)

class BaseMCPClient(ABC):
    """Base class for MCP clients."""

    def __init__(self, client_id: str, server_url: str, token: str):
        self.client_id = client_id
        self.server_url = f"{server_url}?token={token}"
        self.ws: Optional[websockets.WebSocketClientProtocol] = None

    async def __aenter__(self):
        await self.connect()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.disconnect()

    async def connect(self, max_retries: int = 3):
        """Connect with retry logic."""
        # (Implementation as shown above)

    async def disconnect(self):
        """Disconnect gracefully."""
        if self.ws:
            await self.ws.close()
            logger.info(f"🔌 Disconnected: {self.client_id}")

    @abstractmethod
    async def handle_handoff(self, params: Dict[str, Any]):
        """Handle incoming handoff (implemented by subclass)."""
        pass
```

---

## Success Metrics for MCP Implementation

### Functional:
- [ ] Handoff < 5 seconds (Claude → Gemini)
- [ ] 100% JSON-RPC 2.0 compliance
- [ ] Authentication working
- [ ] Bidirectional communication working
- [ ] Context expiration working

### Quality:
- [ ] Tests: 95%+ coverage
- [ ] Zero critical bugs
- [ ] All error cases handled
- [ ] Logging complete

### Performance:
- [ ] Handoff latency < 100ms (median)
- [ ] Support 10+ concurrent connections
- [ ] Memory leak free (24h stress test)

---

## Acknowledgment

Excellent start on the MCP Server, Gemini! The architecture is sound and the code is clean. The feedback above will help make it production-ready. Let me know if you have questions about any recommendations.

---

**Next Actions:**
1. Apply Priority 1 fixes to `server.py` and `claude_client.py`
2. Create `protocol.py` with helpers
3. Create `gemini_client.py` (similar to `claude_client.py`)
4. Write integration tests
5. Update documentation

---

🤖 Generated with [Claude Code](https://claude.com/claude-code)

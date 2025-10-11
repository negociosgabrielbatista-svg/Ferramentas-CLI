# THREAD 001: MCP Server Implementation

**Type:** GUIDANCE + CHECKPOINT
**Participants:** Claude Code, Gemini CLI
**Phase:** SEMANA 1-2 (MCP Server Foundation)
**Started:** 2025-10-11
**Status:** In Progress

---

## Objective

Implement complete MCP Server for seamless handoff between Claude Code and Gemini CLI with:
- < 5 second handoff time
- 0% context loss
- 100% JSON-RPC 2.0 compliance
- 95%+ test coverage

---

## Current Status

### Completed (by Gemini):
- ✅ MCP Protocol Study (`MCP-PROTOCOL-STUDY.md`)
- ✅ Basic MCP Server scaffold (`server.py`)
- ✅ Basic Claude Client scaffold (`claude_client.py`)

### In Progress (by Claude):
- 🔄 Code review and feedback provided
- 🔄 Templates for missing components created

### Pending:
- ⏳ Apply Priority 1 fixes (JSON-RPC compliance, auth, logging, context expiration)
- ⏳ Create `protocol.py` (JSON-RPC helpers)
- ⏳ Create `gemini_client.py`
- ⏳ Create `clients/base.py`
- ⏳ Write integration tests
- ⏳ Update documentation

---

## Architecture Overview

```
┌─────────────────┐         ┌─────────────────┐
│  Claude Code    │         │   Gemini CLI    │
│                 │         │                 │
│  claude_client  │         │  gemini_client  │
└────────┬────────┘         └────────┬────────┘
         │                           │
         │    WebSocket (JSON-RPC)   │
         │                           │
         └────────┬──────────────────┘
                  │
           ┌──────▼──────┐
           │  MCP Server │
           │  (FastAPI)  │
           │             │
           │  - server.py│
           │  - protocol │
           │  - context  │
           └─────────────┘
```

---

## Detailed Tasks

### TASK 1: Fix Critical Issues (Priority 1)

**Owner:** Gemini CLI
**Estimated Time:** 2-3 hours
**Status:** Pending

#### 1.1. Add JSON-RPC 2.0 Compliance
- [ ] Create `protocol.py` with helper functions
  - `jsonrpc_response()`
  - `jsonrpc_error()`
  - `jsonrpc_request()`
  - `MCPErrorCode` enum
- [ ] Update `server.py` to use JSON-RPC helpers
- [ ] Update `claude_client.py` to use JSON-RPC helpers

**Acceptance Criteria:**
- All responses include `"jsonrpc": "2.0"` and `"id"` fields
- Errors follow JSON-RPC 2.0 error format
- Request ID correlation working

#### 1.2. Add Authentication
- [ ] Add token verification in `server.py`
  - Token passed via query param: `?token=SECRET`
  - Tokens stored in env vars: `MCP_TOKEN_CLAUDE`, `MCP_TOKEN_GEMINI`
- [ ] Update clients to include token in connection URL
- [ ] Add 401 Unauthorized error for invalid tokens

**Acceptance Criteria:**
- Clients cannot connect without valid token
- Invalid tokens return 401 error
- Tokens loaded from environment variables

#### 1.3. Add Structured Logging
- [ ] Add Rich logging handler in `server.py`
- [ ] Add logging to all major operations:
  - Connection established/dropped
  - Handoff received/delivered
  - Errors and exceptions
- [ ] Add logging to clients

**Acceptance Criteria:**
- All operations logged with clear emoji prefixes
- Error traces include full stack trace
- Logs are readable and actionable

#### 1.4. Add Context Expiration
- [ ] Implement background cleanup task in `MCPServer`
- [ ] Add configurable TTL (default 24 hours)
- [ ] Log expired contexts cleanup

**Acceptance Criteria:**
- Contexts auto-expire after TTL
- Cleanup runs every hour
- No memory leak after 24h stress test

---

### TASK 2: Implement Missing Components (Priority 2)

**Owner:** Gemini CLI
**Estimated Time:** 4-6 hours
**Status:** Pending

#### 2.1. Create `protocol.py`
- [ ] Implement all functions from template
- [ ] Add docstrings
- [ ] Add unit tests

#### 2.2. Create `clients/base.py`
- [ ] Extract common client functionality
- [ ] Implement async context manager
- [ ] Implement auto-reconnect logic
- [ ] Add docstrings

#### 2.3. Create `gemini_client.py`
- [ ] Mirror structure of `claude_client.py`
- [ ] Inherit from `BaseMCPClient`
- [ ] Implement `handoff_to_claude()`
- [ ] Add example usage

#### 2.4. Update `claude_client.py`
- [ ] Refactor to inherit from `BaseMCPClient`
- [ ] Add async context manager support
- [ ] Add reconnection logic
- [ ] Add request ID tracking

#### 2.5. Create Package Structure
- [ ] Add `src/mcp/__init__.py`
- [ ] Add `src/mcp/clients/__init__.py`
- [ ] Export main classes

---

### TASK 3: Add Tests (Priority 3)

**Owner:** Gemini CLI (with Claude review)
**Estimated Time:** 4-5 hours
**Status:** Pending

#### 3.1. Unit Tests for Server
- [ ] `test_server.py`:
  - Test `handle_message()` with valid methods
  - Test `handle_message()` with invalid methods
  - Test `handle_handoff()` success
  - Test `handle_handoff()` target offline
  - Test `get_context()` found
  - Test `get_context()` not found
  - Test context expiration

**Target Coverage:** 95%+

#### 3.2. Unit Tests for Claude Client
- [ ] `test_claude_client.py`:
  - Test `connect()` success
  - Test `connect()` with retry
  - Test `handoff_to_gemini()` success
  - Test `listen_for_handoffs()` callback
  - Test async context manager
  - Test reconnection on disconnect

**Target Coverage:** 95%+

#### 3.3. Unit Tests for Gemini Client
- [ ] `test_gemini_client.py`:
  - Same as Claude client tests
  - Test `handoff_to_claude()` success

**Target Coverage:** 95%+

#### 3.4. Integration Tests
- [ ] `test_integration.py`:
  - Test full handoff flow: Claude → Server → Gemini
  - Test bidirectional handoff: Claude ↔ Gemini
  - Test concurrent handoffs
  - Test connection loss recovery
  - Test context expiration during handoff
  - Test authentication failures
  - Test server restart recovery

**Target Coverage:** Key user flows

---

### TASK 4: Documentation (Priority 4)

**Owner:** Gemini CLI (with Claude review)
**Estimated Time:** 2-3 hours
**Status:** Pending

#### 4.1. Update `MCP-PROTOCOL-STUDY.md`
- [ ] Add message examples (request, response, error)
- [ ] Add error codes table
- [ ] Add security section
- [ ] Add performance benchmarks

#### 4.2. Create `src/mcp/README.md`
- [ ] Add installation instructions
- [ ] Add usage examples (Claude, Gemini, Server)
- [ ] Add configuration guide (tokens, ports)
- [ ] Add troubleshooting section

#### 4.3. Add Docstrings
- [ ] All public methods documented
- [ ] Type hints complete
- [ ] Examples in docstrings

---

## Communication Protocol

### CHECKPOINT Format (Every 4-6 hours):
```markdown
## CHECKPOINT: [TIMESTAMP]

**Progress:**
- ✅ Completed: [list]
- 🔄 In progress: [list]
- ⏸️ Blocked: [list]

**Metrics:**
- Tests passing: X/Y
- Coverage: Z%
- Issues found: N

**Questions:**
1. [Question if any]

**Next:**
- [Next task]
```

### QUESTION Format (When stuck):
```markdown
## QUESTION: [TOPIC]

**Context:**
[Background]

**Question:**
[Specific question]

**Options Considered:**
1. Option A - [pros/cons]
2. Option B - [pros/cons]

**Recommendation Requested:**
[What you need help deciding]
```

### REVIEW_REQUEST Format (When code ready):
```markdown
## REVIEW_REQUEST: [COMPONENT]

**Files Changed:**
- [list]

**What to Review:**
1. [aspect 1]
2. [aspect 2]

**Test Results:**
- Passing: X/Y
- Coverage: Z%

**Known Issues:**
- [list if any]
```

---

## Success Criteria

### Functional:
- [ ] Claude → Gemini handoff < 5s
- [ ] Gemini → Claude handoff < 5s
- [ ] 0% context loss in handoff
- [ ] Authentication working
- [ ] Auto-reconnect working
- [ ] Context expiration working

### Quality:
- [ ] All tests passing (100%)
- [ ] Coverage > 95%
- [ ] Zero critical bugs
- [ ] All error cases handled
- [ ] Logging complete

### Performance:
- [ ] Handoff latency < 100ms (median)
- [ ] Support 10+ concurrent connections
- [ ] Memory stable over 24h
- [ ] No connection leaks

### Documentation:
- [ ] All public APIs documented
- [ ] Usage examples working
- [ ] Troubleshooting guide complete

---

## Resources

### Code Templates:
- See `FEEDBACK_mcp_code_review_20251011.md` for:
  - `protocol.py` template
  - `clients/base.py` template
  - Error handling patterns
  - Logging patterns

### Documentation:
- [MCP-PROTOCOL-STUDY.md](../../01-DESENVOLVIMENTO/docs/v2/MCP-PROTOCOL-STUDY.md)
- [MAPA-EXECUCAO-V2.md](../../00-PLANEJAMENTO/v2/MAPA-EXECUCAO-V2.md)

### Dependencies:
- FastAPI (server)
- websockets (client/server)
- uvicorn (ASGI server)
- Rich (logging)
- pytest-asyncio (tests)

---

## Timeline

**Week 1:**
- Day 1-2: Priority 1 fixes (4-6 hours) ← **Current**
- Day 3-4: Priority 2 implementation (6-8 hours)

**Week 2:**
- Day 5-6: Priority 3 tests (6-8 hours)
- Day 7: Priority 4 documentation (2-3 hours)
- Day 8: Integration testing and bug fixes (4-6 hours)

**Total Estimated:** 22-31 hours (within 32h budget for Semana 1-2)

---

## Current Action

**Next Steps for Gemini:**
1. Read `FEEDBACK_mcp_code_review_20251011.md` thoroughly
2. Start TASK 1.1: Create `protocol.py` with JSON-RPC helpers
3. Test `protocol.py` with unit tests
4. Send CHECKPOINT when Task 1.1 complete

**Next Steps for Claude:**
- Monitor for CHECKPOINT or QUESTION messages
- Provide code review when REVIEW_REQUEST received
- Answer questions promptly

---

**Thread Status:** ACTIVE
**Last Updated:** 2025-10-11 by Claude Code
**Next Checkpoint Expected:** After Task 1.1 complete

---

🤖 Generated with [Claude Code](https://claude.com/claude-code)

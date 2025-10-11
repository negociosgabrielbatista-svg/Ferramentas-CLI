"""
MCP (Model Context Protocol) Package
Sistema de handoff entre Claude Code e Gemini CLI.

Implementa JSON-RPC 2.0 com autenticação e logging estruturado.

Author: Claude Code (Elite System Architect)
Date: 2025-10-11
"""

from .protocol import (
    JSONRPCError,
    JSONRPCRequest,
    JSONRPCResponse,
    JSONRPCErrorResponse,
    HandoffParams,
    GetContextParams,
    create_success_response,
    create_error_response,
    parse_request,
    validate_params,
)

from .auth import (
    TokenAuth,
    DEV_TOKENS,
    validate_dev_token,
)

from .logger import (
    MCPLogger,
    StructuredFormatter,
    default_logger,
)

from .server import (
    MCPServer,
    mcp_server,
    app,
)

from .claude_client import ClaudeMCPClient
from .gemini_client import GeminiMCPClient

__version__ = "2.0.0"

__all__ = [
    # Protocol
    'JSONRPCError',
    'JSONRPCRequest',
    'JSONRPCResponse',
    'JSONRPCErrorResponse',
    'HandoffParams',
    'GetContextParams',
    'create_success_response',
    'create_error_response',
    'parse_request',
    'validate_params',

    # Auth
    'TokenAuth',
    'DEV_TOKENS',
    'validate_dev_token',

    # Logger
    'MCPLogger',
    'StructuredFormatter',
    'default_logger',

    # Server
    'MCPServer',
    'mcp_server',
    'app',

    # Clients
    'ClaudeMCPClient',
    'GeminiMCPClient',
]
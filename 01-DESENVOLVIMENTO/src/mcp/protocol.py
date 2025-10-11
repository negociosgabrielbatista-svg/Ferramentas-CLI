"""
JSON-RPC 2.0 Protocol Implementation for MCP Server

Implements JSON-RPC 2.0 specification:
https://www.jsonrpc.org/specification

Author: Claude Code (Elite System Architect)
Date: 2025-10-11
"""

from typing import Dict, Any, Optional, Union, Literal
from pydantic import BaseModel, Field, field_validator, ConfigDict
from enum import Enum


class JSONRPCError(Enum):
    """JSON-RPC 2.0 Error Codes."""
    PARSE_ERROR = -32700
    INVALID_REQUEST = -32600
    METHOD_NOT_FOUND = -32601
    INVALID_PARAMS = -32602
    INTERNAL_ERROR = -32603

    # MCP-specific error codes (application-defined: -32000 to -32099)
    HANDOFF_FAILED = -32000
    CONTEXT_NOT_FOUND = -32001
    CLIENT_NOT_CONNECTED = -32002
    AUTHENTICATION_FAILED = -32003
    CONTEXT_EXPIRED = -32004


class JSONRPCRequest(BaseModel):
    """JSON-RPC 2.0 Request."""
    jsonrpc: Literal["2.0"]
    method: str
    params: Optional[Dict[str, Any]] = None
    id: Optional[Union[str, int]] = None

    @field_validator('jsonrpc')
    def validate_version(cls, v):
        if v != "2.0":
            raise ValueError("Only JSON-RPC 2.0 is supported")
        return v

    model_config = ConfigDict(json_schema_extra={
            "example": {
                "jsonrpc": "2.0",
                "method": "handoff",
                "params": {
                    "to": "gemini",
                    "context": {"task": "optimize code"}
                },
                "id": "req-123"
            }
        })


class JSONRPCResponse(BaseModel):
    jsonrpc: Literal["2.0"]
    result: Any
    id: Optional[Union[str, int]]

    model_config = ConfigDict(json_schema_extra={
            "example": {
                "jsonrpc": "2.0",
                "result": {"context_id": "ctx-abc", "status": "success"},
                "id": "req-123"
            }
        })


class JSONRPCErrorResponse(BaseModel):
    """JSON-RPC 2.0 Error Response."""
    jsonrpc: Literal["2.0"]
    error: Dict[str, Any]
    id: Optional[Union[str, int]]

    model_config = ConfigDict(json_schema_extra={
            "example": {
                "jsonrpc": "2.0",
                "error": {
                    "code": -32601,
                    "message": "Method not found",
                    "data": {"method": "unknown_method"}
                },
                "id": "req-123"
            }
        })


class HandoffParams(BaseModel):
    """Parameters for handoff method."""
    to: str = Field(..., description="Target client ID (claude or gemini)")
    context: Dict[str, Any] = Field(..., description="Context data to transfer")
    priority: Optional[str] = Field(default="normal", description="Priority: low, normal, high")
    expires_in: Optional[int] = Field(default=3600, description="Context expiration in seconds")

    @field_validator('to')
    def validate_target(cls, v):
        valid_targets = ['claude', 'gemini']
        if v not in valid_targets:
            raise ValueError(f"Target must be one of {valid_targets}")
        return v

    @field_validator('priority')
    def validate_priority(cls, v):
        valid_priorities = ['low', 'normal', 'high']
        if v and v not in valid_priorities:
            raise ValueError(f"Priority must be one of {valid_priorities}")
        return v


class GetContextParams(BaseModel):
    """Parameters for get_context method."""
    context_id: str = Field(..., description="Context ID to retrieve")


def create_success_response(result: Any, request_id: Optional[Union[str, int]]) -> Dict[str, Any]:
    """
    Create JSON-RPC 2.0 success response.

    Args:
        result: The result data
        request_id: The original request ID

    Returns:
        JSON-RPC 2.0 formatted success response
    """
    return JSONRPCResponse(jsonrpc="2.0", result=result, id=request_id).model_dump()


def create_error_response(
    error_code: JSONRPCError,
    message: str,
    request_id: Optional[Union[str, int]] = None,
    data: Optional[Any] = None
) -> Dict[str, Any]:
    """
    Create JSON-RPC 2.0 error response.

    Args:
        error_code: The error code (from JSONRPCError enum)
        message: Human-readable error message
        request_id: The original request ID (None for parse errors)
        data: Additional error data (optional)

    Returns:
        JSON-RPC 2.0 formatted error response
    """
    error_dict = {
        "code": error_code.value,
        "message": message
    }

    if data is not None:
        error_dict["data"] = data

    return JSONRPCErrorResponse(jsonrpc="2.0", error=error_dict, id=request_id).model_dump()


def parse_request(raw_data: str) -> Union[JSONRPCRequest, Dict[str, Any]]:
    """
    Parse and validate JSON-RPC 2.0 request.

    Args:
        raw_data: Raw JSON string

    Returns:
        Validated JSONRPCRequest or error response dict
    """
    import json

    try:
        data = json.loads(raw_data)
    except json.JSONDecodeError as e:
        return create_error_response(
            JSONRPCError.PARSE_ERROR,
            "Parse error",
            data={"details": str(e)}
        )

    try:
        return JSONRPCRequest(**data)
    except Exception as e:
        return create_error_response(
            JSONRPCError.INVALID_REQUEST,
            "Invalid request",
            request_id=data.get("id"),
            data={"details": str(e)}
        )


def validate_params(method: str, params: Optional[Dict[str, Any]]) -> Union[BaseModel, Dict[str, Any]]:
    """
    Validate method parameters.

    Args:
        method: The RPC method name
        params: The parameters dict

    Returns:
        Validated params model or error response dict
    """
    if method == "handoff":
        try:
            return HandoffParams(**params or {})
        except Exception as e:
            return create_error_response(
                JSONRPCError.INVALID_PARAMS,
                f"Invalid params for {method}",
                data={"details": str(e)}
            )

    elif method == "get_context":
        try:
            return GetContextParams(**params or {})
        except Exception as e:
            return create_error_response(
                JSONRPCError.INVALID_PARAMS,
                f"Invalid params for {method}",
                data={"details": str(e)}
            )

    # Unknown method
    return create_error_response(
        JSONRPCError.METHOD_NOT_FOUND,
        f"Method not found: {method}",
        data={"method": method}
    )


# Export all public APIs
__all__ = [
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
]

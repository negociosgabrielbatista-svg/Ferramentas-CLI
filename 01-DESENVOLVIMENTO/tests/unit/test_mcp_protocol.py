import pytest
import json
from pathlib import Path

# Adicionar o caminho do src ao sys.path para importar o módulo mcp
import sys
sys.path.insert(0, str(Path(__file__).parent.parent.parent / 'src'))

from mcp.protocol import (
    JSONRPCRequest, JSONRPCResponse, JSONRPCErrorResponse,
    HandoffParams, GetContextParams,
    create_success_response, create_error_response, parse_request, validate_params,
    JSONRPCError
)

# Fixture para um request ID válido
@pytest.fixture
def valid_request_id():
    return "test-req-123"

# --- Testes para parse_request ---

def test_parse_request_valid_jsonrpc_request(valid_request_id):
    request_data = {
        "jsonrpc": "2.0",
        "method": "handoff_to_gemini",
        "params": {"task": "optimize_code", "file": "src/analyzer.py"},
        "id": valid_request_id
    }
    request_str = json.dumps(request_data)
    parsed_request = parse_request(request_str)
    assert isinstance(parsed_request, JSONRPCRequest)
    assert parsed_request.jsonrpc == "2.0"
    assert parsed_request.method == "handoff_to_gemini"
    assert parsed_request.id == valid_request_id
    assert parsed_request.params == {"task": "optimize_code", "file": "src/analyzer.py"}

def test_parse_request_invalid_json():
    invalid_json_str = "{invalid json"
    error_response = parse_request(invalid_json_str)
    assert isinstance(error_response, dict)
    assert error_response["jsonrpc"] == "2.0"
    assert error_response["error"]["code"] == JSONRPCError.PARSE_ERROR.value
    assert "Parse error" in error_response["error"]["message"]

def test_parse_request_missing_jsonrpc_field():
    request_data = {
        "method": "handoff_to_gemini",
        "params": {"task": "optimize_code", "file": "src/analyzer.py"},
        "id": "test-req-123"
    }
    request_str = json.dumps(request_data)
    error_response = parse_request(request_str)
    assert isinstance(error_response, dict)
    assert error_response["jsonrpc"] == "2.0"
    assert error_response["error"]["code"] == JSONRPCError.INVALID_REQUEST.value
    assert "Invalid request" in error_response["error"]["message"]

def test_parse_request_invalid_jsonrpc_version():
    request_data = {
        "jsonrpc": "1.0",
        "method": "handoff_to_gemini",
        "params": {"task": "optimize_code", "file": "src/analyzer.py"},
        "id": "test-req-123"
    }
    request_str = json.dumps(request_data)
    error_response = parse_request(request_str)
    assert isinstance(error_response, dict)
    assert error_response["jsonrpc"] == "2.0"
    assert error_response["error"]["code"] == JSONRPCError.INVALID_REQUEST.value
    assert "Invalid request" in error_response["error"]["message"]

def test_parse_request_missing_method_field():
    request_data = {
        "jsonrpc": "2.0",
        "params": {"task": "optimize_code", "file": "src/analyzer.py"},
        "id": "test-req-123"
    }
    request_str = json.dumps(request_data)
    error_response = parse_request(request_str)
    assert isinstance(error_response, dict)
    assert error_response["jsonrpc"] == "2.0"
    assert error_response["error"]["code"] == JSONRPCError.INVALID_REQUEST.value
    assert "Invalid request" in error_response["error"]["message"]

def test_parse_request_null_id_for_notification():
    request_data = {
        "jsonrpc": "2.0",
        "method": "notification_method",
        "params": {"message": "hello"},
        "id": None
    }
    request_str = json.dumps(request_data)
    parsed_request = parse_request(request_str)
    assert isinstance(parsed_request, JSONRPCRequest)
    assert parsed_request.id is None

# --- Testes para validate_params ---

def test_validate_params_handoff_valid_params():
    method = "handoff"
    params = {"to": "gemini", "context": {"task": "debug"}, "priority": "high", "expires_in": 3600}
    validated_params = validate_params(method, params)
    assert isinstance(validated_params, HandoffParams)
    assert validated_params.to == "gemini"
    assert validated_params.priority == "high"

def test_validate_params_handoff_missing_required_field():
    method = "handoff"
    params = {"to": "gemini", "priority": "high"} # Missing 'context'
    error_response = validate_params(method, params)
    assert isinstance(error_response, dict)
    assert error_response["jsonrpc"] == "2.0"
    assert error_response["error"]["code"] == JSONRPCError.INVALID_PARAMS.value
    assert "Invalid params for handoff" in error_response["error"]["message"]

def test_validate_params_get_context_valid_params():
    method = "get_context"
    params = {"context_id": "test-ctx-123"}
    validated_params = validate_params(method, params)
    assert isinstance(validated_params, GetContextParams)
    assert validated_params.context_id == "test-ctx-123"

def test_validate_params_get_context_missing_required_field():
    method = "get_context"
    params = {} # Missing 'context_id'
    error_response = validate_params(method, params)
    assert isinstance(error_response, dict)
    assert error_response["jsonrpc"] == "2.0"
    assert error_response["error"]["code"] == JSONRPCError.INVALID_PARAMS.value
    assert "Invalid params for get_context" in error_response["error"]["message"]

def test_validate_params_unknown_method():
    method = "unknown_method"
    params = {"some": "param"}
    error_response = validate_params(method, params)
    assert isinstance(error_response, dict)
    assert error_response["jsonrpc"] == "2.0"
    assert error_response["error"]["code"] == JSONRPCError.METHOD_NOT_FOUND.value
    assert "Method not found: unknown_method" in error_response["error"]["message"]

# --- Testes para create_success_response e create_error_response ---

def test_create_success_response(valid_request_id):
    result_data = {"status": "success", "message": "Handoff received"}
    response = create_success_response(result_data, valid_request_id)
    assert isinstance(response, dict)
    assert response["jsonrpc"] == "2.0"
    assert response["result"] == result_data
    assert response["id"] == valid_request_id

def test_create_error_response(valid_request_id):
    error_code = JSONRPCError.INVALID_PARAMS
    error_message = "Invalid parameters provided"
    response = create_error_response(error_code, error_message, valid_request_id)
    assert isinstance(response, dict)
    assert response["jsonrpc"] == "2.0"
    assert response["error"]["code"] == error_code.value
    assert response["error"]["message"] == error_message
    assert response["id"] == valid_request_id

def test_create_error_response_no_id():
    error_code = JSONRPCError.INTERNAL_ERROR
    error_message = "Internal server error"
    response = create_error_response(error_code, error_message, None)
    assert isinstance(response, dict)
    assert response["jsonrpc"] == "2.0"
    assert response["error"]["code"] == error_code.value
    assert response["error"]["message"] == error_message
    assert response["id"] is None

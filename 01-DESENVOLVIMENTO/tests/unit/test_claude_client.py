import pytest
import asyncio
from unittest.mock import AsyncMock, MagicMock, patch
from src.mcp.claude_client import ClaudeMCPClient
from src.mcp.auth import DEV_TOKENS
import json

# Mock websockets.connect for all tests in this module
@pytest.fixture(autouse=True)
def mock_websockets_connect():
    with patch("websockets.connect", new_callable=AsyncMock) as mock_connect:
        yield mock_connect

# Fixture for a ClaudeMCPClient instance
@pytest.fixture
def claude_client():
    return ClaudeMCPClient(server_url="ws://localhost:3000", client_id="claude")

@pytest.mark.asyncio
async def test_client_initialization(claude_client):
    assert claude_client.client_id == "claude"
    assert claude_client.token == DEV_TOKENS.get("claude")
    assert "ws://localhost:3000/ws/claude?token=" in claude_client.server_url
    assert claude_client.ws is None
    assert claude_client.request_counter == 0
    assert claude_client.pending_requests == {}
    assert claude_client.listener_task is None

@pytest.mark.asyncio
async def test_connect_success(claude_client, mock_websockets_connect):
    mock_websocket = AsyncMock()
    mock_websockets_connect.return_value = mock_websocket
    
    # Mock the _listen_for_messages to prevent it from running indefinitely
    with patch.object(claude_client, "_listen_for_messages", new_callable=AsyncMock) as mock_listen:
        await claude_client.connect()
        mock_websockets_connect.assert_awaited_once_with(claude_client.server_url, open_timeout=5)
        assert claude_client.ws == mock_websocket
        assert claude_client.listener_task is not None
        mock_listen.assert_not_awaited() # Should not be awaited during connect, but created as a task

@pytest.mark.asyncio
async def test_connect_timeout(claude_client, mock_websockets_connect):
    mock_websockets_connect.side_effect = asyncio.TimeoutError
    with pytest.raises(asyncio.TimeoutError):
        await claude_client.connect()
    assert claude_client.ws is None
    assert claude_client.listener_task is None

@pytest.mark.asyncio
async def test_disconnect_no_active_connection(claude_client):
    await claude_client.disconnect()
    assert claude_client.ws is None # Should remain None

@pytest.mark.asyncio
async def test_disconnect_active_connection(claude_client, mock_websockets_connect):
    mock_websocket = AsyncMock()
    mock_websockets_connect.return_value = mock_websocket
    
    # Connect first
    with patch.object(claude_client, "_listen_for_messages", new_callable=AsyncMock):
        await claude_client.connect()
    
    # Disconnect
    await claude_client.disconnect()
    mock_websocket.close.assert_awaited_once()
    assert claude_client.ws is None # Now this assertion should pass

@pytest.mark.asyncio
async def test_handoff_to_gemini_sends_message_and_awaits_response(claude_client, mock_websockets_connect):
    mock_websocket = AsyncMock()
    mock_websockets_connect.return_value = mock_websocket
    
    # Connect first
    # We need the actual _listen_for_messages to run, so we don't patch it here
    await claude_client.connect()

    test_context = {"task": "test", "data": "some_data"}
    
    # Simulate a response coming back from the server
    response_message = {
        "jsonrpc": "2.0",
        "result": {"context_id": "123", "status": "success"},
        "id": "claude-req-1"
    }

    # Configure the mock websocket to return the response message
    # when _listen_for_messages tries to receive a message
    mock_websocket.receive_text.return_value = json.dumps(response_message)

    # Call handoff_to_gemini. This will send a message and then await a response.
    # The _listen_for_messages task (created during connect) will receive this response.
    response = await claude_client.handoff_to_gemini(test_context)
    
    mock_websocket.send.assert_awaited_once()
    sent_message = json.loads(mock_websocket.send.call_args[0][0])
    assert sent_message["method"] == "handoff"
    assert sent_message["params"]["to"] == "gemini"
    assert sent_message["params"]["context"] == test_context
    assert response["result"]["status"] == "success"
    assert "claude-req-1" not in claude_client.pending_requests

@pytest.mark.asyncio
async def test_listen_for_messages_handles_response(claude_client, mock_websockets_connect):
    mock_websocket = AsyncMock()
    mock_websockets_connect.return_value = mock_websocket
    
    # Connect first
    await claude_client.connect()
    
    # Simulate a pending request
    request_id = "test-req-1"
    future = asyncio.Future()
    claude_client.pending_requests[request_id] = future

    # Simulate receiving a response message
    response_message = {
        "jsonrpc": "2.0",
        "result": {"status": "ok"},
        "id": request_id
    }
    mock_websocket.__aiter__.return_value = [json.dumps(response_message)]

    # Run the listener task
    await claude_client._listen_for_messages()

    assert future.done()
    assert future.result() == response_message
    assert request_id not in claude_client.pending_requests

@pytest.mark.asyncio
async def test_listen_for_messages_handles_handoff_notification(claude_client, mock_websockets_connect):
    mock_websocket = AsyncMock()
    mock_websockets_connect.return_value = mock_websocket
    
    # Connect first
    await claude_client.connect()

    # Simulate receiving a handoff notification
    handoff_notification = {
        "jsonrpc": "2.0",
        "method": "handoff_received",
        "params": {"context_id": "abc", "from": "gemini", "context": {"task": "review"}}
    }
    mock_websocket.__aiter__.return_value = [json.dumps(handoff_notification)]

    # Run the listener task
    await claude_client._listen_for_messages()
    # No assertion needed for pending_requests as it's a notification, not a response

@pytest.mark.asyncio
async def test_listen_for_messages_handles_unhandled_message(claude_client, mock_websockets_connect):
    mock_websocket = AsyncMock()
    mock_websockets_connect.return_value = mock_websocket
    
    # Connect first
    await claude_client.connect()

    # Simulate receiving an unhandled message
    unhandled_message = {
        "jsonrpc": "2.0",
        "method": "unknown_method",
        "params": {}
    }
    mock_websocket.__aiter__.return_value = [json.dumps(unhandled_message)]

    # Run the listener task
    await claude_client._listen_for_messages()
    # Check if a warning was logged (requires mocking logging, but for now, just ensure no crash)

@pytest.mark.asyncio
async def test_generate_request_id(claude_client):
    first_id = claude_client._generate_request_id()
    second_id = claude_client._generate_request_id()
    assert first_id == "claude-req-1"
    assert second_id == "claude-req-2"
    assert claude_client.request_counter == 2

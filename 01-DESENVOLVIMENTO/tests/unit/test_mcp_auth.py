import pytest
from datetime import datetime, timedelta
from pathlib import Path

# Adicionar o caminho do src ao sys.path para importar o módulo mcp
import sys
sys.path.insert(0, str(Path(__file__).parent.parent.parent / 'src'))

from mcp.auth import TokenAuth, DEV_TOKENS, validate_dev_token

# Fixture para uma instância de TokenAuth
@pytest.fixture
def token_auth_instance():
    return TokenAuth()

# --- Testes para TokenAuth.generate_token ---

def test_generate_token_creates_valid_token(token_auth_instance):
    client_id = "test_client"
    token = token_auth_instance.generate_token(client_id, expires_in=1)
    assert isinstance(token, str)
    assert len(token) > 0

def test_generate_token_stores_token(token_auth_instance):
    client_id = "test_client_store"
    token = token_auth_instance.generate_token(client_id, expires_in=1)
    assert token in token_auth_instance.valid_tokens
    assert token_auth_instance.valid_tokens[token]["client_id"] == client_id

def test_generate_token_stores_expiration(token_auth_instance):
    client_id = "test_client_expire"
    token = token_auth_instance.generate_token(client_id, expires_in=1)
    expiration_time = datetime.fromisoformat(token_auth_instance.valid_tokens[token]["expires_at"])
    assert isinstance(expiration_time, datetime)
    assert expiration_time > datetime.now()

# --- Testes para TokenAuth.validate_token ---

def test_validate_token_valid_token(token_auth_instance):
    client_id = "valid_client"
    token = token_auth_instance.generate_token(client_id, expires_in=10)
    is_valid, returned_client_id = token_auth_instance.validate_token(token)
    assert is_valid is True
    assert returned_client_id == client_id


def test_validate_token_invalid_token_string(token_auth_instance):
    client_id = "valid_client_string"
    token_auth_instance.generate_token(client_id, expires_in=10)
    is_valid, returned_client_id = token_auth_instance.validate_token("invalid_token_string")
    assert is_valid is False
    assert returned_client_id is None

def test_validate_token_expired_token(token_auth_instance):
    client_id = "expired_client"
    token = token_auth_instance.generate_token(client_id, expires_in=-1) # Token já expirado
    is_valid, returned_client_id = token_auth_instance.validate_token(token)
    assert is_valid is False
    assert returned_client_id is None

def test_validate_token_removes_expired_token(token_auth_instance):
    client_id = "remove_expired_client"
    token = token_auth_instance.generate_token(client_id, expires_in=-1)
    token_auth_instance.validate_token(token)
    assert client_id not in token_auth_instance.valid_tokens

# --- Testes para TokenAuth.revoke_token ---

def test_revoke_token_removes_token(token_auth_instance):
    client_id = "revoke_client"
    token = token_auth_instance.generate_token(client_id, expires_in=10)
    assert token in token_auth_instance.valid_tokens
    token_auth_instance.revoke_token(token)
    assert token not in token_auth_instance.valid_tokens

def test_revoke_token_non_existent_client_id(token_auth_instance):
    token = "non_existent_token"
    token_auth_instance.revoke_token(token) # Should not raise an error
    assert token not in token_auth_instance.valid_tokens

# --- Testes para validate_dev_token ---

def test_validate_dev_token_valid_claude_token():
    is_valid, client_id = validate_dev_token(DEV_TOKENS["claude"])
    assert is_valid is True
    assert client_id == "claude"

def test_validate_dev_token_valid_gemini_token():
    is_valid, client_id = validate_dev_token(DEV_TOKENS["gemini"])
    assert is_valid is True
    assert client_id == "gemini"

def test_validate_dev_token_invalid_client_id():
    is_valid, client_id = validate_dev_token("some_token")
    assert is_valid is False
    assert client_id is None

def test_validate_dev_token_invalid_token_string():
    is_valid, client_id = validate_dev_token("invalid_token_string")
    assert is_valid is False
    assert client_id is None

def test_validate_dev_token_non_existent_dev_token():
    # Simulate a client_id that is not in DEV_TOKENS
    is_valid, client_id = validate_dev_token("some_token")
    assert is_valid is False
    assert client_id is None

"""
MCP Authentication Module
Token-based authentication for MCP Server.

Author: Claude Code (Elite System Architect)
Date: 2025-10-11
"""

import hashlib
import hmac
import secrets
from typing import Optional, Dict
from datetime import datetime, timedelta


class TokenAuth:
    """Simple token-based authentication for MCP clients."""

    def __init__(self, secret_key: Optional[str] = None):
        """
        Initialize token authentication.

        Args:
            secret_key: Secret key for token generation/validation.
                       If None, generates a random key.
        """
        self.secret_key = secret_key or secrets.token_urlsafe(32)
        self.valid_tokens: Dict[str, Dict[str, str]] = {}

    def generate_token(self, client_id: str, expires_in: int = 86400) -> str:
        """
        Generate authentication token for a client.

        Args:
            client_id: Client identifier (claude or gemini)
            expires_in: Token expiration in seconds (default: 24h)

        Returns:
            Authentication token string
        """
        # Create token payload
        timestamp = datetime.now().isoformat()
        expires_at = (datetime.now() + timedelta(seconds=expires_in)).isoformat()

        # Generate token using HMAC
        message = f"{client_id}:{timestamp}:{expires_at}".encode()
        token = hmac.new(
            self.secret_key.encode(),
            message,
            hashlib.sha256
        ).hexdigest()

        # Store token metadata
        self.valid_tokens[token] = {
            "client_id": client_id,
            "timestamp": timestamp,
            "expires_at": expires_at,
        }

        return token

    def validate_token(self, token: str) -> tuple[bool, Optional[str]]:
        """
        Validate authentication token.

        Args:
            token: Token to validate

        Returns:
            Tuple of (is_valid, client_id)
        """
        if token not in self.valid_tokens:
            return False, None

        token_data = self.valid_tokens[token]

        # Check expiration
        expires_at = datetime.fromisoformat(token_data["expires_at"])
        if datetime.now() > expires_at:
            # Remove expired token
            del self.valid_tokens[token]
            return False, None

        return True, token_data["client_id"]

    def revoke_token(self, token: str) -> bool:
        """
        Revoke a token.

        Args:
            token: Token to revoke

        Returns:
            True if token was revoked, False if not found
        """
        if token in self.valid_tokens:
            del self.valid_tokens[token]
            return True
        return False

    def list_tokens(self) -> Dict[str, Dict[str, str]]:
        """
        List all valid tokens.

        Returns:
            Dictionary of tokens and their metadata
        """
        # Clean up expired tokens first
        now = datetime.now()
        expired = [
            token for token, data in self.valid_tokens.items()
            if datetime.fromisoformat(data["expires_at"]) <= now
        ]
        for token in expired:
            del self.valid_tokens[token]

        return self.valid_tokens.copy()


# Pre-configured tokens for development
# In production, these should be loaded from environment variables
DEV_TOKENS = {
    "claude": "claude_dev_token_2025",
    "gemini": "gemini_dev_token_2025",
}


def validate_dev_token(token: str) -> tuple[bool, Optional[str]]:
    """
    Validate development token.

    Args:
        token: Token to validate

    Returns:
        Tuple of (is_valid, client_id)
    """
    for client_id, valid_token in DEV_TOKENS.items():
        if token == valid_token:
            return True, client_id
    return False, None


# Export public APIs
__all__ = [
    'TokenAuth',
    'DEV_TOKENS',
    'validate_dev_token',
]

"""
MCP Structured Logging Module
Provides structured logging with context for MCP Server.

Author: Claude Code (Elite System Architect)
Date: 2025-10-11
"""

import logging
import json
import sys
from datetime import datetime, UTC
from typing import Dict, Any, Optional
from pathlib import Path


class StructuredFormatter(logging.Formatter):
    """Custom formatter for structured JSON logs."""

    def format(self, record: logging.LogRecord) -> str:
        """Format log record as structured JSON."""
        log_data = {
            "timestamp": datetime.now(UTC).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "module": record.module,
            "function": record.funcName,
            "line": record.lineno,
        }

        # Add extra context if available
        if hasattr(record, "client_id"):
            log_data["client_id"] = record.client_id
        if hasattr(record, "request_id"):
            log_data["request_id"] = record.request_id
        if hasattr(record, "method"):
            log_data["method"] = record.method
        if hasattr(record, "context"):
            log_data["context"] = record.context

        # Add exception info if present
        if record.exc_info:
            log_data["exception"] = self.formatException(record.exc_info)

        return json.dumps(log_data)


class MCPLogger:
    """Structured logger for MCP Server."""

    def __init__(
        self,
        name: str = "mcp",
        level: int = logging.INFO,
        log_file: Optional[str] = None,
        console_output: bool = True
    ):
        """
        Initialize MCP Logger.

        Args:
            name: Logger name
            level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
            log_file: Optional file path for log output
            console_output: Whether to output to console
        """
        self.logger = logging.getLogger(name)
        self.logger.setLevel(level)
        self.logger.handlers = []  # Clear existing handlers

        # Structured formatter
        formatter = StructuredFormatter()

        # Console handler
        if console_output:
            console_handler = logging.StreamHandler(sys.stdout)
            console_handler.setFormatter(formatter)
            self.logger.addHandler(console_handler)

        # File handler
        if log_file:
            log_path = Path(log_file)
            log_path.parent.mkdir(parents=True, exist_ok=True)
            file_handler = logging.FileHandler(log_file)
            file_handler.setFormatter(formatter)
            self.logger.addHandler(file_handler)

    def _add_context(
        self,
        extra: Optional[Dict[str, Any]] = None,
        **kwargs
    ) -> Dict[str, Any]:
        """Add context to log record."""
        context = extra or {}
        context.update(kwargs)
        return context

    def debug(
        self,
        message: str,
        client_id: Optional[str] = None,
        request_id: Optional[str] = None,
        method: Optional[str] = None,
        **kwargs
    ):
        """Log debug message with context."""
        extra = self._add_context(
            client_id=client_id,
            request_id=request_id,
            method=method,
            context=kwargs
        )
        self.logger.debug(message, extra=extra)

    def info(
        self,
        message: str,
        client_id: Optional[str] = None,
        request_id: Optional[str] = None,
        method: Optional[str] = None,
        **kwargs
    ):
        """Log info message with context."""
        extra = self._add_context(
            client_id=client_id,
            request_id=request_id,
            method=method,
            context=kwargs
        )
        self.logger.info(message, extra=extra)

    def warning(
        self,
        message: str,
        client_id: Optional[str] = None,
        request_id: Optional[str] = None,
        method: Optional[str] = None,
        **kwargs
    ):
        """Log warning message with context."""
        extra = self._add_context(
            client_id=client_id,
            request_id=request_id,
            method=method,
            context=kwargs
        )
        self.logger.warning(message, extra=extra)

    def error(
        self,
        message: str,
        client_id: Optional[str] = None,
        request_id: Optional[str] = None,
        method: Optional[str] = None,
        exc_info: bool = False,
        **kwargs
    ):
        """Log error message with context."""
        extra = self._add_context(
            client_id=client_id,
            request_id=request_id,
            method=method,
            context=kwargs
        )
        self.logger.error(message, extra=extra, exc_info=exc_info)

    def critical(
        self,
        message: str,
        client_id: Optional[str] = None,
        request_id: Optional[str] = None,
        method: Optional[str] = None,
        exc_info: bool = False,
        **kwargs
    ):
        """Log critical message with context."""
        extra = self._add_context(
            client_id=client_id,
            request_id=request_id,
            method=method,
            context=kwargs
        )
        self.logger.critical(message, extra=extra, exc_info=exc_info)


# Default logger instance
default_logger = MCPLogger(
    name="mcp",
    level=logging.INFO,
    log_file="01-DESENVOLVIMENTO/logs/mcp_server.log",
    console_output=True
)


# Export public APIs
__all__ = [
    'MCPLogger',
    'StructuredFormatter',
    'default_logger',
]

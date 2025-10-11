import pytest
import logging
from pathlib import Path
import os
import json

# Adicionar o caminho do src ao sys.path para importar o módulo mcp
import sys
sys.path.insert(0, str(Path(__file__).parent.parent.parent / 'src'))

from mcp.logger import MCPLogger, StructuredFormatter

# Fixture para configurar um logger temporário para testes
@pytest.fixture
def temp_logger(tmp_path):
    log_file = tmp_path / "test.log"
    logger_instance = MCPLogger(name="test_logger", log_file=str(log_file), level=logging.DEBUG, console_output=False)
    yield logger_instance.logger, log_file
    # Limpar handlers após o teste para evitar duplicação
    for handler in logger_instance.logger.handlers[:]:
        logger_instance.logger.removeHandler(handler)
        handler.close()

# --- Testes para setup_logger ---

def test_setup_logger_returns_logger_instance(temp_logger):
    logger, _ = temp_logger
    assert isinstance(logger, logging.Logger)
    assert logger.name == "test_logger"

def test_setup_logger_sets_correct_level(temp_logger):
    logger, _ = temp_logger
    assert logger.level == logging.DEBUG

def test_setup_logger_creates_file_handler(temp_logger):
    logger, log_file = temp_logger
    file_handlers = [h for h in logger.handlers if isinstance(h, logging.FileHandler)]
    assert len(file_handlers) == 1
    assert file_handlers[0].baseFilename == str(log_file)


# --- Testes para logging levels e conteúdo ---

def test_logger_logs_info_message(temp_logger):
    logger, log_file = temp_logger
    message = "This is an info message."
    logger.info(message)
    
    with open(log_file, "r") as f:
        content = f.read()
    log_entry = json.loads(content)
    assert log_entry["message"] == message
    assert log_entry["level"] == "INFO"

def test_logger_logs_warning_message(temp_logger):
    logger, log_file = temp_logger
    message = "This is a warning message."
    logger.warning(message)
    
    with open(log_file, "r") as f:
        content = f.read()
    log_entry = json.loads(content)
    assert log_entry["message"] == message
    assert log_entry["level"] == "WARNING"

def test_logger_logs_error_message(temp_logger):
    logger, log_file = temp_logger
    message = "This is an error message."
    logger.error(message)
    
    with open(log_file, "r") as f:
        content = f.read()
    log_entry = json.loads(content)
    assert log_entry["message"] == message
    assert log_entry["level"] == "ERROR"

def test_logger_logs_debug_message(temp_logger):
    logger, log_file = temp_logger
    message = "This is a debug message."
    logger.debug(message)
    
    with open(log_file, "r") as f:
        content = f.read()
    log_entry = json.loads(content)
    assert log_entry["message"] == message
    assert log_entry["level"] == "DEBUG"

# --- Testes para log formatting ---

def test_logger_uses_correct_format(temp_logger):
    logger, log_file = temp_logger
    message = "Formatted message."
    logger.info(message)
    
    with open(log_file, "r") as f:
        content = f.read()
    log_entry = json.loads(content)
    assert "timestamp" in log_entry
    assert log_entry["level"] == "INFO"
    assert log_entry["logger"] == "test_logger"
    assert log_entry["message"] == message
    assert "module" in log_entry
    assert "function" in log_entry
    assert "line" in log_entry

# --- Testes para file logging ---

def test_logger_writes_to_file(temp_logger):
    logger, log_file = temp_logger
    message = "This message should go to file."
    logger.info(message)
    # Forçar o handler a descarregar o buffer
    for handler in logger.handlers:
        if isinstance(handler, logging.FileHandler):
            handler.flush()
    
    with open(log_file, "r") as f:
        content = f.read()
    log_entry = json.loads(content)
    assert log_entry["message"] == message
    assert log_entry["level"] == "INFO"

def test_logger_file_contains_multiple_messages(temp_logger):
    logger, log_file = temp_logger
    message1 = "First message."
    message2 = "Second message."
    logger.info(message1)
    logger.warning(message2)
    
    for handler in logger.handlers:
        if isinstance(handler, logging.FileHandler):
            handler.flush()

    with open(log_file, "r") as f:
        content = f.read()
    
    # O arquivo deve conter duas linhas JSON
    log_entries = [json.loads(line) for line in content.strip().split('\n')]
    assert len(log_entries) == 2
    assert log_entries[0]["message"] == message1
    assert log_entries[0]["level"] == "INFO"
    assert log_entries[1]["message"] == message2
    assert log_entries[1]["level"] == "WARNING"

# --- Teste para garantir que o logger não duplica mensagens ---

def test_logger_does_not_duplicate_messages(tmp_path):
    log_file = tmp_path / "duplicate.log"
    logger_instance = MCPLogger("duplicate_test_logger", log_file=str(log_file), level=logging.INFO, console_output=False)
    logger = logger_instance.logger
    message = "Duplicate message test."
    logger.info(message)
    logger.info(message)
    
    # Verificar o arquivo de log
    for handler in logger.handlers:
        if isinstance(handler, logging.FileHandler):
            handler.flush()
    with open(log_file, "r") as f:
        content = f.read()
    log_entries = [json.loads(line) for line in content.strip().split('\n')]
    assert len(log_entries) == 2
    assert log_entries[0]["message"] == message
    assert log_entries[1]["message"] == message

    # Limpar handlers
    for handler in logger.handlers[:]:
        logger.removeHandler(handler)
        handler.close()

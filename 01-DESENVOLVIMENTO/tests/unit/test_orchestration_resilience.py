import pytest
import unittest.mock
import logging
import sys
import os
from pathlib import Path
import requests

# Add the src directory to sys.path to allow importing client_application
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "src"))

from client_application import run_client_application
from orchestration_resilience import _make_gemini_api_call, MAX_RETRIES

# --- QA Engineer Persona: Designing tests for resilience ---
# As a QA Engineer, my goal is to verify that the resilient client application
# behaves as expected under various failure conditions.
# I will use patching to simulate API failures without modifying the actual code.

# Configure logging for the test run
logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class TestOrchestrationResilience:

    @pytest.fixture(autouse=True)
    def setup_method(self):
        """Setup method to reset any state before each test."""
        # Ensure the environment variable is set for tests that might call the real API
        os.environ["GEMINI_API_KEY"] = "TEST_API_KEY" # Use a dummy key for tests

    def test_resilience_succeeds_after_transient_failures(self, caplog):
        """
        QA Engineer: Test that the client application succeeds after transient API failures.
        Simulates 2 failures, then success on the 3rd attempt.
        """
        logger.info("QA Engineer: Running test_resilience_succeeds_after_transient_failures")
        
        # Simulate _make_gemini_api_call to fail twice, then succeed
        call_count = 0
        def mock_make_gemini_api_call_transient(*args, **kwargs):
            nonlocal call_count
            call_count += 1
            if call_count <= 2: # Fail for the first 2 calls
                raise requests.exceptions.RequestException(f"Simulated transient failure {call_count}")
            else:
                return {"candidates": [{"content": {"parts": [{"text": "Successful response"}]}}]}
        
        with unittest.mock.patch('orchestration_resilience._make_gemini_api_call', side_effect=mock_make_gemini_api_call_transient) as mock_api_call:
            with caplog.at_level(logging.INFO):
                result = run_client_application("Test prompt for transient failures")
                
                # Assertions
                assert result == "Successful response"
                assert mock_api_call.call_count == 3 # Should have been called 3 times
                assert "Gemini API call successful on attempt 3." in caplog.text
                assert "Retrying in 2 seconds..." in caplog.text
                assert "Retrying in 4 seconds..." in caplog.text
                logger.info("QA Engineer: Test passed: Client succeeded after transient failures.")

    def test_resilience_fails_after_max_retries(self, caplog):
        """
        QA Engineer: Test that the client application fails after exhausting max retries.
        Simulates MAX_RETRIES failures.
        """
        logger.info("QA Engineer: Running test_resilience_fails_after_max_retries")

        call_count = 0
        def mock_make_gemini_api_call_persistent(*args, **kwargs):
            nonlocal call_count
            call_count += 1
            raise requests.exceptions.RequestException(f"Simulated persistent failure {call_count}")
        
        with unittest.mock.patch('orchestration_resilience._make_gemini_api_call', side_effect=mock_make_gemini_api_call_persistent) as mock_api_call:
            with pytest.raises(requests.exceptions.RequestException):
                with caplog.at_level(logging.INFO):
                    run_client_application("Test prompt for persistent failures")
                
                # Assertions
                assert mock_api_call.call_count == MAX_RETRIES # Should have been called MAX_RETRIES times
                assert f"Gemini API call failed after {MAX_RETRIES} attempts." in caplog.text
                assert "Critical Error in Client Application: Could not complete request due to API issues" in caplog.text
                logger.info("QA Engineer: Test passed: Client failed gracefully after max retries.")

    def test_resilience_handles_invalid_response_structure(self, caplog):
        """
        QA Engineer: Test that the client application handles invalid response structures.
        Simulates an empty response or missing 'candidates'.
        """
        logger.info("QA Engineer: Running test_resilience_handles_invalid_response_structure")

        call_count = 0
        def mock_make_gemini_api_call_invalid_response(*args, **kwargs):
            nonlocal call_count
            call_count += 1
            if call_count == 1:
                return {} # Empty response
            elif call_count == 2:
                return {"candidates": []} # Empty candidates
            else:
                return {"candidates": [{"content": {"parts": [{"text": "Valid response"}]}}]}

        with unittest.mock.patch('orchestration_resilience._make_gemini_api_call', side_effect=mock_make_gemini_api_call_invalid_response) as mock_api_call:
            with caplog.at_level(logging.INFO):
                result = run_client_application("Test prompt for invalid response")
                
                # Assertions
                assert result == "Valid response"
                assert mock_api_call.call_count == 3 # Should have been called 3 times
                assert "Invalid response structure, retrying." in caplog.text
                logger.info("QA Engineer: Test passed: Client handled invalid response structures.")

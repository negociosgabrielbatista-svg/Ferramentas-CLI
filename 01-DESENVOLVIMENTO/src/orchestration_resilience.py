import os
import time
import logging
import requests
from dotenv import load_dotenv
from typing import Dict, Any, Optional

# --- Configuration ---
load_dotenv() # Load environment variables from .env file

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_API_ENDPOINT = "https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key=" # Example endpoint

MAX_RETRIES = 5
BASE_DELAY_SECONDS = 2
RETRY_HTTP_STATUSES = [429, 500, 502, 503, 504] # HTTP status codes to retry on

# --- Logging Setup ---
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# --- Core Resilience Logic ---

def _make_gemini_api_call(prompt: str) -> Dict[str, Any]:
    """
    Makes a direct API call to the Gemini model.
    This function should be adapted to use the actual Gemini SDK if available.
    """
    if not GEMINI_API_KEY:
        logger.error("GEMINI_API_KEY not found in environment variables.")
        raise ValueError("GEMINI_API_KEY is not set.")

    headers = {
        "Content-Type": "application/json",
    }
    payload = {
        "contents": [
            {"parts": [{"text": prompt}]}
        ]
    }
    
    try:
        # Simulate an API call. In a real scenario, this would be the actual SDK call.
        # For testing resilience, we might introduce artificial failures here.
        response = requests.post(
            f"{GEMINI_API_ENDPOINT}{GEMINI_API_KEY}",
            headers=headers,
            json=payload,
            timeout=30 # Set a timeout for the request
        )
        response.raise_for_status() # Raise HTTPError for bad responses (4xx or 5xx)
        return response.json()
    except requests.exceptions.RequestException as e:
        logger.error(f"HTTP Request failed: {e}")
        raise
    except Exception as e:
        logger.error(f"An unexpected error occurred during API call: {e}")
        raise

def call_gemini_api_with_resilience(prompt: str, task_context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """
    Calls the Gemini API with retry logic and exponential backoff.
    Includes basic state management for context.
    """
    if task_context:
        logger.info(f"Resuming task with context: {task_context.get('task_id', 'N/A')}")

    for attempt in range(1, MAX_RETRIES + 1):
        logger.info(f"Attempt {attempt}/{MAX_RETRIES} to call Gemini API for prompt: '{prompt[:50]}...'")
        try:
            # --- State Management: Checkpoint before critical operation ---
            # In a real application, you might save task_context to a persistent store here.
            logger.debug(f"Checkpointing state before attempt {attempt}.")

            response_data = _make_gemini_api_call(prompt)
            
            # --- Verification of Response ---
            if not response_data or not response_data.get("candidates"):
                logger.warning(f"Empty or invalid response structure from Gemini API on attempt {attempt}.")
                # Treat as a soft failure that might be retried if it's not a definitive error
                if attempt < MAX_RETRIES:
                    raise ValueError("Invalid response structure, retrying.")
                else:
                    raise ValueError("Invalid response structure after max retries.")

            logger.info(f"Gemini API call successful on attempt {attempt}.")
            return response_data

        except (requests.exceptions.RequestException, ValueError) as e:
            # Catch network errors, HTTP errors, and custom response validation errors
            is_retryable_http_error = False
            if isinstance(e, requests.exceptions.HTTPError) and e.response.status_code in RETRY_HTTP_STATUSES:
                is_retryable_http_error = True
            
            if isinstance(e, requests.exceptions.ConnectionError) or isinstance(e, requests.exceptions.Timeout) or isinstance(e, requests.exceptions.RequestException):
                is_retryable_http_error = True # Network issues and general request exceptions are generally retryable

            if is_retryable_http_error or isinstance(e, ValueError): # Also retry on custom validation errors
                logger.warning(f"Gemini API call failed on attempt {attempt} (Retryable): {e}")
                if attempt < MAX_RETRIES:
                    delay = BASE_DELAY_SECONDS * (2 ** (attempt - 1))
                    logger.info(f"Retrying in {delay} seconds...")
                    time.sleep(delay)
                else:
                    logger.error(f"Gemini API call failed after {MAX_RETRIES} attempts. Final error: {e}")
                    raise # Re-raise the exception if all retries fail
            else:
                logger.error(f"Gemini API call failed on attempt {attempt} (Non-retryable): {e}")
                raise # Re-raise immediately for non-retryable errors
        except Exception as e:
            logger.error(f"An unexpected error occurred during resilient API call on attempt {attempt}: {e}")
            raise # Re-raise for any other unexpected exceptions

# --- Example Usage in Orchestration Layer ---
if __name__ == "__main__":
    # --- Backend Developer's Role: Integrate this into the client application ---
    # This is where the client application would call the Gemini model.

    # Example of a task context (can be anything relevant to the task)
    current_task_context = {"task_id": "project_analysis_001", "phase": "FASE 1"}

    try:
        logger.info("Starting project analysis request...")
        # The actual prompt to send to the Gemini model
        analysis_prompt = "Analyze the project structure and suggest improvements for FASE 1."
        
        # Call the resilient API function
        gemini_response = call_gemini_api_with_resilience(analysis_prompt, task_context=current_task_context)
        
        logger.info("Received successful response from Gemini API.")
        # Process the Gemini response here
        # For example, extract the generated content
        generated_content = gemini_response.get("candidates", [{}])[0].get("content", {}).get("parts", [{}])[0].get("text", "")
        print("\n--- Gemini's Analysis (Resilient) ---")
        print(generated_content)
        print("------------------------------------")

    except Exception as e:
        logger.critical(f"Application failed to get a response from Gemini API after all retries: {e}")
        print(f"\n❌ Critical Error: Could not complete request due to API issues: {e}")

    # --- QA Engineer's Role: How to test this implementation ---
    # To test, the QA Engineer would need to simulate API failures.
    # This can be done by:
    # 1. Temporarily modifying the _make_gemini_api_call function to raise exceptions.
    # 2. Using a network proxy tool (e.g., Charles Proxy, Fiddler) to block/delay requests.
    # 3. Temporarily setting GEMINI_API_ENDPOINT to an invalid URL.
    # 4. Forcing specific HTTP status codes (e.g., 429, 500) if the API client allows.
    
    logger.info("\n--- QA Testing Guidance ---")
    logger.info("To test this resilience implementation, the QA Engineer should:")
    logger.info("1. Ensure 'python-dotenv' and 'requests' are installed: pip install python-dotenv requests")
    logger.info("2. Temporarily modify the '_make_gemini_api_call' function to simulate transient failures (e.g., raise requests.exceptions.RequestException on first few calls).")
    logger.info("3. Run this script and observe the retry mechanism and logging output.")
    logger.info("4. Verify that the script eventually succeeds or fails gracefully after max retries.")
    logger.info("5. Check logs for retry attempts, delays, and final outcome.")

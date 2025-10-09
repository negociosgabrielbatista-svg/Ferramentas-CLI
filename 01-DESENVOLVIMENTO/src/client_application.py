import logging
import sys
from pathlib import Path

from orchestration_resilience import call_gemini_api_with_resilience

# Add the src directory to sys.path to allow importing orchestration_resilience
sys.path.insert(0, str(Path(__file__).parent))

# --- Backend Developer Persona: Implementing the core client logic ---
# As a Backend Developer, my goal is to ensure the client application
# can reliably communicate with the Gemini API, even with transient failures.
# I will integrate the resilient API call mechanism here.

logging.basicConfig(level=logging.INFO, format='%Y-%m-%d %H:%M:%S - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


def run_client_application(prompt: str):
    """
    Simulates a client application making a request to the Gemini API.
    """
    logger.info("Backend Developer: Starting client application request.")

    # Example of a task context (can be anything relevant to the task)
    current_task_context = {"task_id": "client_request_001", "feature": "project_analysis"}
    # Using the resilient API call mechanism here.
    # Using the resilient API call function
    gemini_response = call_gemini_api_with_resilience(prompt, task_context=current_task_context)

    logger.info("Backend Developer: Received successful response from Gemini API.")

    # Process the Gemini response
    generated_content = (
        gemini_response.get("candidates", [{}])[0]
        .get("content", {})
        .get("parts", [{}])[0]
        .get("text", "")
    )

    print("\n--- Client Application Output (Resilient) ---")
    print(f"Prompt: {prompt}")
    print(f"Response: {generated_content}")
    print("--------------------------------------------")
    return generated_content


if __name__ == "__main__":
    # This part simulates the main execution flow of the client application
    analysis_prompt = "Analyze the project structure and suggest improvements for FASE 1."
    run_client_application(analysis_prompt)

# src/core/services/llm_service.py (Updated)

import requests
import json
import logging
from pydantic import BaseModel

logger = logging.getLogger(__name__)

OLLAMA_API_URL = "http://localhost:11434/api/generate"

def get_structured_data(text_content: str, pydantic_schema: BaseModel) -> dict:
    """
    Uses a local LLM via Ollama to extract structured data from text.
    """
    # Get the example from the Pydantic V2 compliant method
    schema_json = json.dumps(pydantic_schema.model_json_schema()['example'], indent=2)
    
    prompt = f"""
    From the following document text, extract the information and provide it as a JSON object that strictly follows this schema:
    
    Schema:
    {schema_json}

    Document Text:
    ---
    {text_content}
    ---
    
    Please provide only the JSON object as a response, with no additional commentary.
    """

    payload = {
        "model": "llama3:8b",
        "prompt": prompt,
        "format": "json",
        "stream": False
    }

    try:
        logger.info("Sending request to Ollama for data extraction...")
        response = requests.post(OLLAMA_API_URL, json=payload)
        response.raise_for_status()

        response_json_str = response.json().get("response", "{}")
        
        structured_data = json.loads(response_json_str)
        
        logger.info("Successfully extracted structured data from Ollama.")
        return structured_data

    except requests.exceptions.RequestException as e:
        logger.error(f"Error communicating with Ollama: {e}")
        return {"error": "Failed to connect to Ollama service."}
    except json.JSONDecodeError as e:
        logger.error(f"Error decoding JSON from Ollama response: {e}")
        logger.error(f"Raw response received: {response.text}")
        return {"error": "Failed to decode JSON from Ollama."}
    
def generate_recommendation_text(applicant_details: dict, eligibility: dict) -> str:
    """
    Uses the LLM to generate a final recommendation text.
    """
    decision = eligibility.get("decision")
    
    prompt = f"""
    You are a helpful and empathetic case worker for a social support department. 
    An application has been assessed with the following details:
    - Name: {applicant_details.get('full_name')}
    - Monthly Income: {applicant_details.get('total_monthly_income')}
    - Eligibility Decision: {decision}

    Based on this, please write a brief, supportive, and clear recommendation message for the applicant.
    
    If the decision is "Eligible":
    - Congratulate them on the preliminary approval.
    - Suggest one or two economic enablement opportunities, like a "resume building workshop" or "local job fair."

    If the decision is "Not Eligible":
    - Provide a soft decline, explaining that based on the initial assessment, they do not meet the criteria for financial support at this time.
    - Crucially, still provide positive and helpful suggestions for economic enablement, like "career counseling services" or "upskilling programs in high-demand fields."
    
    Keep the entire message concise, under 150 words.
    """

    payload = {
        "model": "llama3:8b",
        "prompt": prompt,
        "stream": False
    }

    try:
        logger.info("Sending request to Ollama for recommendation text...")
        response = requests.post(OLLAMA_API_URL, json=payload)
        response.raise_for_status()
        recommendation = response.json().get("response", "Could not generate recommendation.")
        logger.info("Successfully generated recommendation text.")
        return recommendation
    except Exception as e:
        logger.error(f"Error generating recommendation: {e}")
        return "There was an error generating the final recommendation."
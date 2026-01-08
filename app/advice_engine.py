import json
import re
from app.llm_client import call_gemini
from app.prompts import SYSTEM_PROMPT

def extract_json(text: str) -> dict:
    """
    Extract first valid JSON object from Gemini response
    """
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if not match:
        raise ValueError("No JSON found in Gemini response")

    return json.loads(match.group())

def generate_advice(payload: dict) -> dict:
    prompt = f"""
{SYSTEM_PROMPT}

INPUT:
{json.dumps(payload, indent=2)}

RETURN ONLY THIS JSON STRUCTURE:
{{
  "detectedIssue": "",
  "severity": "",
  "confidenceText": "",
  "steps": [],
  "warnings": [],
  "explanation": "",
  "followUpQuestions": []
}}
"""

    raw = call_gemini(prompt)

    try:
        return extract_json(raw)
    except Exception as e:
        return {
            "detectedIssue": "Unable to determine clearly",
            "severity": "Uncertain",
            "confidenceText": "Low confidence",
            "steps": [
                "Please retake the photo in good lighting",
                "Ensure the affected area is clearly visible"
            ],
            "warnings": [
                "Avoid spraying or irrigation until confirmed"
            ],
            "explanation": "The system could not confidently generate advice from the current input.",
            "followUpQuestions": [
                "Can you upload a clearer photo?",
                "When did the symptoms start?"
            ]
        }

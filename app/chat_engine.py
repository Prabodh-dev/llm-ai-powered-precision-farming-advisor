import json
import re
from app.llm_client import call_gemini
from app.prompts import CHAT_PROMPT

def extract_json(text: str) -> dict:
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if not match:
        raise ValueError("No JSON found")
    return json.loads(match.group())

def chat_answer(context: dict, question: str) -> dict:
    prompt = f"""
{CHAT_PROMPT}

ANALYSIS CONTEXT:
{json.dumps(context, indent=2)}

USER QUESTION:
"{question}"

RESPONSE JSON FORMAT:
{{
  "answer": "",
  "actionBullets": [],
  "needMoreInfo": false,
  "suggestedQuestions": []
}}
"""

    raw = call_gemini(prompt)

    try:
        return extract_json(raw)
    except Exception:
        return {
            "answer": "I’m not fully sure with the current information.",
            "actionBullets": [
                "Please share more details or a clearer photo"
            ],
            "needMoreInfo": True,
            "suggestedQuestions": [
                "When did the symptoms start?",
                "Has it spread to nearby plants?"
            ]
        }

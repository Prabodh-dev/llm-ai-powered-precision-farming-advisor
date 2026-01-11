import json
import re
from typing import Any, Dict

from app.llm_client import call_gemini
from app.prompts import CHAT_PROMPT


def _strip_code_fences(text: str) -> str:
    t = text.strip()
    # remove ```json ... ``` or ``` ... ```
    if t.startswith("```"):
        t = re.sub(r"^```[a-zA-Z]*\s*", "", t)
        t = re.sub(r"\s*```$", "", t)
    return t.strip()


def extract_json(text: str) -> Dict[str, Any]:
    """
    Best-effort JSON parser for Gemini outputs.
    1) Try direct JSON parse
    2) Strip fences and try again
    3) Extract first JSON object block and parse
    """
    if not text:
        raise ValueError("Empty response from Gemini")

    raw = text.strip()

    
    try:
        return json.loads(raw)
    except Exception:
        pass

   
    raw2 = _strip_code_fences(raw)
    try:
        return json.loads(raw2)
    except Exception:
        pass

    match = re.search(r"\{[\s\S]*\}", raw2)
    if not match:
        raise ValueError("No JSON found in Gemini response")

    return json.loads(match.group(0))


def chat_answer(context: dict, question: str) -> dict:
    response_schema = {
        "answer": "",
        "actionBullets": [],
        "needMoreInfo": False,
        "suggestedQuestions": [],
        "source": "diagnosis_context",  
    }

    prompt = f"""
{CHAT_PROMPT}

ANALYSIS CONTEXT (JSON):
{json.dumps(context, indent=2, ensure_ascii=False)}

USER QUESTION:
{question}

Return ONLY valid JSON in exactly this schema (no extra keys, no markdown):
{json.dumps(response_schema, indent=2, ensure_ascii=False)}
""".strip()

    raw = call_gemini(prompt)

    try:
        out = extract_json(raw)

       
        out.setdefault("answer", "")
        out.setdefault("actionBullets", [])
        out.setdefault("needMoreInfo", False)
        out.setdefault("suggestedQuestions", [])
        out.setdefault("source", "diagnosis_context")

        
        if not isinstance(out["actionBullets"], list):
            out["actionBullets"] = []
        if not isinstance(out["suggestedQuestions"], list):
            out["suggestedQuestions"] = []
        if out["source"] not in ["diagnosis_context", "general_guidance"]:
            out["source"] = "diagnosis_context"

        return out

    except Exception:
        return {
            "answer": "I’m not fully sure with the current information.",
            "actionBullets": [
                "Tell me the crop stage (seedling/flowering/fruiting).",
                "Share if you recently watered, fertilized, or sprayed anything.",
            ],
            "needMoreInfo": True,
            "suggestedQuestions": [
                "When did the symptoms start?",
                "Is it spreading to nearby plants?",
            ],
            "source": "diagnosis_context",
        }

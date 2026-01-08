from google import genai
from app.config import settings

client = genai.Client(api_key=settings.GEMINI_API_KEY)

def call_gemini(prompt: str) -> str:
    response = client.models.generate_content(
        model=settings.MODEL_NAME,
        contents=prompt,
        config={
            "temperature": 0.2,
            "response_mime_type": "application/json"
        }
    )

    if not response.text:
        raise ValueError("Gemini returned empty response")

    return response.text

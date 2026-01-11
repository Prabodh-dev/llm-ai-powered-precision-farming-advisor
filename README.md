# LLM Advice Service – Precision Farming Advisor

Generates farmer-friendly, weather-aware agricultural advice and supports contextual chat using prior analysis. Accepts ML predictions plus weather summaries and responds with strict JSON for easy backend orchestration.

## Requirements

- Python 3.10+
- Google Gemini API access

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
pip install -r requirements.txt

# Configure environment
copy NUL .env  # or use a text editor
```

Add to `.env`:

```
GEMINI_API_KEY=your_key
MODEL_NAME=gemini-1.5-flash
```

## Run

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8002
```

The API will be available at http://localhost:8002.

## Endpoints

- POST /generate-advice – actionable advice from ML + weather payload.
- POST /chat – follow-up Q&A grounded in previous analysis.
- GET /health – simple readiness probe.

### /generate-advice

**Request (example)**

```json
{
  "language": "en",
  "cropType": "tomato",
  "question": "How to manage the spotting?",
  "ml": { "label": "early_blight", "confidence": 0.72, "top3": [] },
  "weather": { "temp_c": 30.5, "humidity_pct": 78, "rain_next_24h_mm": 5 },
  "rules": {
    "noDosage": true,
    "beWeatherAware": true,
    "handleUncertainty": true,
    "keepSimpleLanguage": true
  }
}
```

**Response (example)**

```json
{
  "detectedIssue": "Early blight likely",
  "severity": "Moderate",
  "confidenceText": "Confidence around 70% based on image and weather",
  "steps": ["Remove worst leaves", "Avoid overhead watering"],
  "warnings": ["Do not spray chemicals without local guidance"],
  "explanation": "Spots match early blight; humidity and rain support spread.",
  "followUpQuestions": ["Is the spotting on lower leaves first?"]
}
```

### /chat

**Request (example)**

```json
{
  "language": "en",
  "question": "Should I water tomorrow?",
  "analysisContext": {
    "detectedIssue": "Early blight likely",
    "weather": { "rain_next_24h_mm": 5 }
  }
}
```

**Response (example)**

```json
{
  "answer": "Rain expected. Skip watering; keep leaves dry.",
  "actionBullets": ["Check soil moisture after rain", "Avoid overhead spray"],
  "needMoreInfo": false,
  "suggestedQuestions": ["Do you see spread to new leaves?"],
  "source": "diagnosis_context"
}
```

## Notes

- All responses are JSON-only; markdown is stripped.
- If Gemini output cannot be parsed, the service returns safe fallback guidance.

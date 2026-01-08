# LLM Advice Service – Precision Farming Advisor

This service generates farmer-friendly, weather-aware agricultural advice and supports contextual chat based on prior analysis.

It consumes structured ML predictions and weather summaries and returns strict JSON responses suitable for backend orchestration.

## Features
- Structured advice generation (steps, warnings, severity, explanation)
- Contextual Q&A chatbot based on stored analysis
- Weather-aware reasoning
- Uncertainty handling for low-confidence cases
- Gemini API integration
- Strict JSON-only responses

## Tech Stack
- Python
- FastAPI
- Google Gemini API

## Endpoints
- POST /generate-advice  
  Generates actionable farming advice from ML and weather inputs.

- POST /chat  
  Answers follow-up questions using the existing analysis context.

## Running Locally
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload

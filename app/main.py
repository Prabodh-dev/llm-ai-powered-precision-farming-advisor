from fastapi import FastAPI
from app.schemas import (
    AdviceRequest,
    AdviceResponse,
    ChatRequest,
    ChatResponse
)
from app.advice_engine import generate_advice
from app.chat_engine import chat_answer
app = FastAPI(title="LLM Advice Service")

@app.post("/generate-advice", response_model=AdviceResponse)
def generate(payload: AdviceRequest):
    return generate_advice(payload.dict())

@app.post("/chat", response_model=ChatResponse)
def chat(payload: ChatRequest):
    return chat_answer(
        context=payload.analysisContext,
        question=payload.question
    )

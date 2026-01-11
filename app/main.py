from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.schemas import AdviceRequest, AdviceResponse, ChatRequest, ChatResponse
from app.advice_engine import generate_advice
from app.chat_engine import chat_answer

app = FastAPI(title="LLM Advice Service")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"ok": True}

@app.post("/generate-advice", response_model=AdviceResponse)
def generate(payload: AdviceRequest):
    return generate_advice(payload.model_dump())

@app.post("/chat", response_model=ChatResponse)
def chat(payload: ChatRequest):
    return chat_answer(
        context=payload.analysisContext,
        question=payload.question
    )

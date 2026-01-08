from pydantic import BaseModel
from typing import List, Optional, Dict

# ---------- ML ----------

class MLResult(BaseModel):
    label: str
    confidence: float
    top3: List[Dict[str, float]] = []

# ---------- WEATHER ----------

class Weather(BaseModel):
    tempC: float
    humidityPct: float
    rainNext48h: str
    windKph: float

# ---------- RULES ----------

class Rules(BaseModel):
    noDosage: bool = True
    beWeatherAware: bool = True
    handleUncertainty: bool = True
    keepSimpleLanguage: bool = True

# ---------- ADVICE ----------

class AdviceRequest(BaseModel):
    cropType: str
    location: Optional[dict] = None
    ml: MLResult
    weather: Weather
    question: Optional[str] = None
    rules: Rules
    language: str

class AdviceResponse(BaseModel):
    detectedIssue: str
    severity: str
    confidenceText: str
    steps: List[str]
    warnings: List[str]
    explanation: str
    followUpQuestions: List[str]
    chatAnswer: Optional[str] = None
    chatActionBullets: Optional[List[str]] = None

# ---------- CHAT ----------

class ChatRequest(BaseModel):
    analysisContext: dict
    question: str
    language: str

class ChatResponse(BaseModel):
    answer: str
    actionBullets: List[str]
    needMoreInfo: bool
    suggestedQuestions: List[str]

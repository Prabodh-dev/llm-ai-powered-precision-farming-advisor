from pydantic import BaseModel, Field, ConfigDict, model_validator
from typing import List, Optional, Dict, Any

# ---------- ML ----------

class MLTop(BaseModel):
    label: str
    confidence: float

class MLResult(BaseModel):
    label: str
    confidence: float
    top3: List[MLTop] = []  

# ---------- WEATHER ----------

class Weather(BaseModel):
    model_config = ConfigDict(populate_by_name=True, extra="allow")

    tempC: Optional[float] = Field(None, alias="temp_c")
    humidityPct: Optional[float] = Field(None, alias="humidity_pct")
    windKph: Optional[float] = Field(None, alias="wind_kph")
    rainNext24hMm: Optional[float] = Field(None, alias="rain_next_24h_mm")
    rainNext48hMm: Optional[float] = Field(None, alias="rain_next_48h_mm")

# ---------- RULES ----------

class Rules(BaseModel):
    noDosage: bool = True
    beWeatherAware: bool = True
    handleUncertainty: bool = True
    keepSimpleLanguage: bool = True

# ---------- ADVICE ----------

class AdviceRequest(BaseModel):
    model_config = ConfigDict(extra="allow")  
    language: str = "en"
    cropType: Optional[str] = None
    question: Optional[str] = None
    imageUrl: Optional[str] = None
    location: Optional[dict] = None
    ml: MLResult
    weather: Weather
    rules: Rules = Rules()

class AdviceResponse(BaseModel):
    detectedIssue: str
    severity: str
    confidenceText: str
    steps: List[str]
    warnings: List[str]
    explanation: str
    followUpQuestions: List[str]

# ---------- CHAT ----------

class ChatRequest(BaseModel):
    model_config = ConfigDict(extra="allow")

    language: str = "en"
    question: str
    analysisContext: dict

    @model_validator(mode="before")
    @classmethod
    def map_context(cls, data: Any):
        
        if isinstance(data, dict) and "analysisContext" not in data and "context" in data:
            data["analysisContext"] = data["context"]
        return data

class ChatResponse(BaseModel):
    answer: str
    actionBullets: List[str]
    needMoreInfo: bool
    suggestedQuestions: List[str]
    source: str  


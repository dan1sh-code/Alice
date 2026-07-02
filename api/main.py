"""FastAPI REST API for Alice"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import Alice
from core.nlp_engine import NLPEngine
from core.entity_extractor import EntityExtractor

app = FastAPI(
    title="Alice AI Assistant API",
    description="Intelligent AI Assistant Framework",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

alice = Alice()

class ChatRequest(BaseModel):
    """Chat request model"""
    text: str
    user_id: Optional[str] = "default"

class ChatResponse(BaseModel):
    """Chat response model"""
    response: str
    intent: str
    confidence: float
    entities: Optional[dict] = None

class AnalysisRequest(BaseModel):
    """Text analysis request"""
    text: str

class AnalysisResponse(BaseModel):
    """Text analysis response"""
    tokens: List[str]
    entities: dict
    sentiment: dict
    keywords: List[str]

@app.get("/", tags=["Root"])
async def root():
    """Root endpoint"""
    return {
        "name": "Alice AI Assistant",
        "version": "1.0.0",
        "status": "online"
    }

@app.get("/health", tags=["Health"])
async def health():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "message": "Alice is online and ready"
    }

@app.post("/chat", response_model=ChatResponse, tags=["Chat"])
async def chat(request: ChatRequest) -> ChatResponse:
    """Chat with Alice"""
    try:
        intent, confidence = alice.intent_classifier.classify(request.text)
        response = alice.process_input(request.text)
        entity_extractor = EntityExtractor()
        entities = entity_extractor.get_entities_dict(request.text)
        
        return ChatResponse(
            response=response,
            intent=intent,
            confidence=confidence,
            entities=entities if entities else None
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/analyze", response_model=AnalysisResponse, tags=["Analysis"])
async def analyze_text(request: AnalysisRequest) -> AnalysisResponse:
    """Analyze text using NLP"""
    try:
        nlp_result = alice.nlp_engine.process_text(request.text)
        entity_extractor = EntityExtractor()
        entities = entity_extractor.get_entities_dict(request.text)
        keywords = alice.nlp_engine.extract_keywords(request.text)
        
        return AnalysisResponse(
            tokens=nlp_result["tokens"],
            entities=entities,
            sentiment=nlp_result["sentiment"],
            keywords=keywords
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/classify", tags=["Classification"])
async def classify_intent(request: ChatRequest):
    """Classify user intent"""
    try:
        intent, confidence = alice.intent_classifier.classify(request.text)
        return {
            "text": request.text,
            "intent": intent,
            "confidence": confidence
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/intents", tags=["Classification"])
async def get_intents():
    """Get available intents"""
    return alice.intent_classifier.list_intents()

@app.get("/conversation", tags=["Memory"])
async def get_conversation():
    """Get conversation history"""
    return {
        "summary": alice.conversation.get_summary(),
        "context": alice.conversation.get_context(last_n=10)
    }

@app.post("/conversation/clear", tags=["Memory"])
async def clear_conversation():
    """Clear conversation history"""
    alice.conversation.clear()
    return {"message": "Conversation history cleared"}

@app.get("/tasks", tags=["Tasks"])
async def get_tasks():
    """Get available tasks"""
    return alice.task_executor.list_tasks()

@app.post("/tasks/{task_name}", tags=["Tasks"])
async def execute_task(task_name: str, params: Optional[dict] = None):
    """Execute a task"""
    try:
        result = alice.task_executor.execute(task_name, **(params or {}))
        return {
            "task": task_name,
            "result": result,
            "status": "success"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        log_level="info"
    )
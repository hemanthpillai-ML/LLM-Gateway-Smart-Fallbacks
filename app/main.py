
from fastapi import FastAPI

from app.api.chat import router as chat_router

app = FastAPI(
    title="LLM Gateway with Smart Fallbacks",
    description="Multi-provider LLM gateway with automatic fallback routing.",
    version="1.0.0"
)


app.include_router(chat_router)


@app.get("/")
async def home():
    return {
        "message": "LLM Gateway is running!",
        "status": "success",
        "version": "1.0.0"
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "LLM Gateway"
    }


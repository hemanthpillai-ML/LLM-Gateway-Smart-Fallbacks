
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.chat import router as chat_router


app = FastAPI(
    title="LLM Gateway with Smart Fallbacks",
    description="Multi-provider LLM gateway with automatic fallback routing.",
    version="1.0.0"
)


# CORS configuration for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Register Chat API router
app.include_router(chat_router)


# Home endpoint
@app.get("/")
async def home():
    return {
        "message": "LLM Gateway is running!",
        "status": "success",
        "version": "1.0.0"
    }


# Health check endpoint
@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "LLM Gateway"
    }

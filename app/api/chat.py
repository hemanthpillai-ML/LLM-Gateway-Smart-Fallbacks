
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.fallback_service import generate_with_fallback

router = APIRouter(prefix="/api/v1", tags=["Chat"])


class ChatRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=10000)


class ChatResponse(BaseModel):
    response: str
    provider: str
    fallback_used: bool


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):

    try:
        result = await generate_with_fallback(request.prompt)
        return result

    except RuntimeError:
        raise HTTPException(
            status_code=503,
            detail="All LLM providers are currently unavailable."
        )


from google import genai

from app.core.config import (
    GEMINI_API_KEY,
    GEMINI_MODEL,
)


async def generate_response(prompt: str) -> str:
    """
    Generate a response using Google Gemini.
    """

    if not GEMINI_API_KEY:
        raise RuntimeError("Gemini API key is not configured.")

    if not GEMINI_MODEL:
        raise RuntimeError("Gemini model is not configured.")

    client = genai.Client(api_key=GEMINI_API_KEY)

    response = await client.aio.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt,
    )

    if not response.text:
        raise RuntimeError("Gemini returned an empty response.")

    return response.text

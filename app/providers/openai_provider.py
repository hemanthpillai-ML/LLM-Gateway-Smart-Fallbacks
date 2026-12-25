
from openai import AsyncOpenAI

from app.core.config import (
    OPENAI_API_KEY,
    OPENAI_MODEL,
    REQUEST_TIMEOUT_SECONDS,
)


async def generate_response(prompt: str) -> str:
    """
    Generate a response using the OpenAI provider.
    """

    if not OPENAI_API_KEY:
        raise RuntimeError("OpenAI API key is not configured.")

    if not OPENAI_MODEL:
        raise RuntimeError("OpenAI model is not configured.")

    async with AsyncOpenAI(
        api_key=OPENAI_API_KEY,
        timeout=REQUEST_TIMEOUT_SECONDS,
        max_retries=0,
    ) as client:

        response = await client.responses.create(
            model=OPENAI_MODEL,
            input=prompt,
        )

        return response.output_text

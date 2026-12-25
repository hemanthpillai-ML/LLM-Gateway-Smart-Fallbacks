
import logging

from app.providers import openai_provider
from app.providers import gemini_provider

logger = logging.getLogger(__name__)


async def generate_with_fallback(prompt: str) -> dict:
    """
    Try OpenAI first.
    If OpenAI fails, switch to Gemini.
    """

    # Primary provider
    try:
        response = await openai_provider.generate_response(prompt)

        return {
            "response": response,
            "provider": "openai",
            "fallback_used": False
        }

    except Exception as primary_error:

        logger.warning(
            "OpenAI failed. Switching to Gemini. Error: %s",
            type(primary_error).__name__
        )

    # Backup provider
    try:
        response = await gemini_provider.generate_response(prompt)

        return {
            "response": response,
            "provider": "gemini",
            "fallback_used": True
        }

    except Exception as fallback_error:

        logger.error(
            "Both LLM providers failed. Error: %s",
            type(fallback_error).__name__
        )

        raise RuntimeError(
            "All configured LLM providers failed."
        ) from fallback_error

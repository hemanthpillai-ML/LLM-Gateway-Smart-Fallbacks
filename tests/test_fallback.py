import pytest

from app.services import fallback_service


@pytest.mark.asyncio
async def test_openai_success(monkeypatch):

    async def mock_openai(prompt):
        return "Response from OpenAI"

    async def mock_gemini(prompt):
        return "Response from Gemini"

    monkeypatch.setattr(
        fallback_service.openai_provider,
        "generate_response",
        mock_openai
    )

    monkeypatch.setattr(
        fallback_service.gemini_provider,
        "generate_response",
        mock_gemini
    )

    result = await fallback_service.generate_with_fallback(
        "Explain machine learning"
    )

    assert result["provider"] == "openai"
    assert result["fallback_used"] is False
    assert result["response"] == "Response from OpenAI"


@pytest.mark.asyncio
async def test_gemini_fallback_when_openai_fails(monkeypatch):

    async def mock_openai(prompt):
        raise RuntimeError("OpenAI unavailable")

    async def mock_gemini(prompt):
        return "Response from Gemini"

    monkeypatch.setattr(
        fallback_service.openai_provider,
        "generate_response",
        mock_openai
    )

    monkeypatch.setattr(
        fallback_service.gemini_provider,
        "generate_response",
        mock_gemini
    )

    result = await fallback_service.generate_with_fallback(
        "Explain machine learning"
    )

    assert result["provider"] == "gemini"
    assert result["fallback_used"] is True
    assert result["response"] == "Response from Gemini"

@pytest.mark.asyncio
async def test_both_providers_fail(monkeypatch):

    async def mock_openai(prompt):
        raise RuntimeError("OpenAI unavailable")

    async def mock_gemini(prompt):
        raise RuntimeError("Gemini unavailable")

    monkeypatch.setattr(
        fallback_service.openai_provider,
        "generate_response",
        mock_openai
    )

    monkeypatch.setattr(
        fallback_service.gemini_provider,
        "generate_response",
        mock_gemini
    )

    with pytest.raises(RuntimeError, match="All configured LLM providers failed"):
        await fallback_service.generate_with_fallback(
            "Explain machine learning"
        )
from fastapi.testclient import TestClient

from app.main import app
from app.api import chat

client = TestClient(app)


def test_chat_endpoint_success(monkeypatch):

    async def mock_generate(prompt):
        return {
            "response": "Machine learning is AI.",
            "provider": "gemini",
            "fallback_used": True
        }

    monkeypatch.setattr(
        chat,
        "generate_with_fallback",
        mock_generate
    )

    response = client.post(
        "/api/v1/chat",
        json={"prompt": "Explain machine learning"}
    )

    assert response.status_code == 200
    assert response.json()["provider"] == "gemini"
    assert response.json()["fallback_used"] is True


def test_chat_endpoint_empty_prompt():

    response = client.post(
        "/api/v1/chat",
        json={"prompt": ""}
    )

    assert response.status_code == 422

def test_health_endpoint():

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
    assert response.json()["service"] == "LLM Gateway"
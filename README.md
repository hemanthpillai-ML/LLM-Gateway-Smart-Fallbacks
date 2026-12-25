# LLM Gateway with Smart Fallbacks

## Overview

A multi-provider Large Language Model (LLM)
gateway built using FastAPI.

The gateway routes requests to configured LLM
providers and supports automatic fallback
when the primary provider fails.

## Features

- FastAPI REST API
- OpenAI provider integration
- Google Gemini integration
- Automatic provider fallback
- Request validation
- Error handling
- Health check endpoint
- Automated testing using Pytest

## Architecture


```mermaid
flowchart TD
    A["Client"] --> B["FastAPI Gateway"]
    B --> C["Fallback Service"]

    C --> D["OpenAI Provider"]
    D -->|Success| E["Return Response"]
    D -->|Failure| F["Gemini Provider"]

    F -->|Success| E
    F -->|Failure| G["Error Response"]
```


## Technology Stack

- Python 3.10
- FastAPI
- Google Gemini API
- OpenAI SDK
- Pytest
- Uvicorn

## API Endpoint

POST /api/v1/chat

GET /health

## Run Locally

Install dependencies:

pip install -r requirements.txt

Start server:

uvicorn app.main:app --reload

## Run Tests

pytest -v

## Project Status

Core gateway implementation and
six automated tests completed.

Further production hardening and
deployment are planned.

## Security

API keys are stored in environment
variables and must never be committed
to GitHub.
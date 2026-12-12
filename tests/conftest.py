import sys
import os
import pytest
from unittest.mock import patch

# Must set env vars BEFORE any backend imports
os.environ["DATABASE_URL"] = "sqlite://"
os.environ["JWT_SECRET_KEY"] = "test-secret-key"

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "backend"))

# Now import — database.py reads DATABASE_URL at import time
import database
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

# Override engine with StaticPool for in-memory SQLite (shared across threads)
database.engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
database.SessionLocal = sessionmaker(
    autocommit=False, autoflush=False, bind=database.engine
)

from database import Base, engine
from main import app
from httpx import AsyncClient, ASGITransport


@pytest.fixture(autouse=True)
def setup_database():
    """Create tables before each test, drop after."""
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def client():
    """Async test client."""
    transport = ASGITransport(app=app)
    return AsyncClient(transport=transport, base_url="http://test")


# Mock LLM responses for AI endpoints
MOCK_QUESTIONS = [
    {"type": "Technical", "question": "What is polymorphism?", "suggested_answer": "Polymorphism allows objects to take many forms."},
    {"type": "Behavioral", "question": "Tell me about a challenge.", "suggested_answer": "I faced a tight deadline..."},
    {"type": "Situational", "question": "How would you handle conflict?", "suggested_answer": "I would communicate openly..."},
]

MOCK_INTERVIEW_RESPONSE = {
    "feedback": "Good answer, but could be more specific.",
    "score": "Good",
    "next_question": "Can you elaborate on that?"
}

MOCK_TIPS = ["Practice coding daily", "Study system design", "Prepare STAR stories"]


@pytest.fixture
def mock_llm():
    """Patch call_llm to return predictable responses."""
    import json

    async def fake_call_llm(prompt, api_key=""):
        if "interview questions" in prompt.lower() or "generate" in prompt.lower():
            return json.dumps(MOCK_QUESTIONS)
        elif "mock interview" in prompt.lower() or "interviewer" in prompt.lower():
            return json.dumps(MOCK_INTERVIEW_RESPONSE)
        elif "preparation tips" in prompt.lower() or "career coach" in prompt.lower():
            return json.dumps(MOCK_TIPS)
        return "[]"

    with patch("main.call_llm", side_effect=fake_call_llm):
        yield

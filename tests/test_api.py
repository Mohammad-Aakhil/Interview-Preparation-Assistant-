import pytest
from httpx import AsyncClient


# ============================================================
# Helper: register + login, return auth headers
# ============================================================

async def register_and_login(client: AsyncClient, email="test@example.com", password="securepass123"):
    await client.post("/api/register", json={"email": email, "password": password})
    resp = await client.post("/api/login", json={"email": email, "password": password})
    token = resp.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


# ============================================================
# Auth: Register
# ============================================================

@pytest.mark.asyncio
async def test_register_success(client):
    resp = await client.post("/api/register", json={"email": "user@test.com", "password": "pass1234"})
    assert resp.status_code == 200
    data = resp.json()
    assert data["email"] == "user@test.com"
    assert "id" in data


@pytest.mark.asyncio
async def test_register_duplicate_email(client):
    await client.post("/api/register", json={"email": "dup@test.com", "password": "pass1234"})
    resp = await client.post("/api/register", json={"email": "dup@test.com", "password": "pass5678"})
    assert resp.status_code == 400
    assert "already registered" in resp.json()["detail"]


@pytest.mark.asyncio
async def test_register_short_password(client):
    resp = await client.post("/api/register", json={"email": "short@test.com", "password": "abc"})
    assert resp.status_code == 400
    assert "at least 6" in resp.json()["detail"]


@pytest.mark.asyncio
async def test_register_invalid_email(client):
    resp = await client.post("/api/register", json={"email": "not-an-email", "password": "pass1234"})
    assert resp.status_code == 422


# ============================================================
# Auth: Login
# ============================================================

@pytest.mark.asyncio
async def test_login_success(client):
    await client.post("/api/register", json={"email": "login@test.com", "password": "pass1234"})
    resp = await client.post("/api/login", json={"email": "login@test.com", "password": "pass1234"})
    assert resp.status_code == 200
    data = resp.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"


@pytest.mark.asyncio
async def test_login_wrong_password(client):
    await client.post("/api/register", json={"email": "wrong@test.com", "password": "pass1234"})
    resp = await client.post("/api/login", json={"email": "wrong@test.com", "password": "wrongpass"})
    assert resp.status_code == 401
    assert "Invalid" in resp.json()["detail"]


@pytest.mark.asyncio
async def test_login_nonexistent_user(client):
    resp = await client.post("/api/login", json={"email": "ghost@test.com", "password": "pass1234"})
    assert resp.status_code == 401


# ============================================================
# Protected routes: no token → 403
# ============================================================

@pytest.mark.asyncio
async def test_generate_questions_no_auth(client):
    resp = await client.post("/api/generate-questions", json={"target_role": "Engineer"})
    assert resp.status_code == 403


@pytest.mark.asyncio
async def test_mock_interview_no_auth(client):
    resp = await client.post("/api/mock-interview", json={"user_answer": "test"})
    assert resp.status_code == 403


@pytest.mark.asyncio
async def test_preparation_tips_no_auth(client):
    resp = await client.post("/api/preparation-tips", json={})
    assert resp.status_code == 403


@pytest.mark.asyncio
async def test_history_no_auth(client):
    resp = await client.get("/api/history")
    assert resp.status_code == 403


@pytest.mark.asyncio
async def test_stats_no_auth(client):
    resp = await client.get("/api/stats")
    assert resp.status_code == 403


@pytest.mark.asyncio
async def test_session_detail_no_auth(client):
    resp = await client.get("/api/sessions/1")
    assert resp.status_code == 403


# ============================================================
# Protected routes: invalid token → 401
# ============================================================

@pytest.mark.asyncio
async def test_generate_questions_bad_token(client):
    headers = {"Authorization": "Bearer totally-invalid-token"}
    resp = await client.post("/api/generate-questions", json={"target_role": "Engineer"}, headers=headers)
    assert resp.status_code == 401


@pytest.mark.asyncio
async def test_stats_bad_token(client):
    headers = {"Authorization": "Bearer garbage"}
    resp = await client.get("/api/stats", headers=headers)
    assert resp.status_code == 401


# ============================================================
# Generate questions: persists session + questions in DB
# ============================================================

@pytest.mark.asyncio
async def test_generate_questions_returns_session_id(client, mock_llm):
    headers = await register_and_login(client)
    resp = await client.post("/api/generate-questions", json={
        "resume_text": "5 years Python",
        "target_role": "Backend Engineer",
        "experience_level": "3-5 years",
        "skills": ["Python", "FastAPI"],
        "count": 3,
    }, headers=headers)
    assert resp.status_code == 200
    data = resp.json()
    assert "session_id" in data
    assert isinstance(data["session_id"], int)
    assert "questions" in data
    assert len(data["questions"]) == 3


@pytest.mark.asyncio
async def test_generate_questions_persists_to_history(client, mock_llm):
    headers = await register_and_login(client)
    # Generate
    await client.post("/api/generate-questions", json={
        "target_role": "Data Scientist",
        "skills": ["Python"],
    }, headers=headers)
    # Check history
    resp = await client.get("/api/history", headers=headers)
    data = resp.json()
    assert len(data["sessions"]) == 1
    s = data["sessions"][0]
    assert s["target_role"] == "Data Scientist"
    assert s["session_type"] == "questions"
    assert s["question_count"] == 3


@pytest.mark.asyncio
async def test_generate_questions_default_values(client, mock_llm):
    headers = await register_and_login(client)
    resp = await client.post("/api/generate-questions", json={}, headers=headers)
    assert resp.status_code == 200
    assert "session_id" in resp.json()
    assert "questions" in resp.json()


# ============================================================
# Mock interview: persists messages in DB
# ============================================================

@pytest.mark.asyncio
async def test_mock_interview_returns_session_id(client, mock_llm):
    headers = await register_and_login(client)
    resp = await client.post("/api/mock-interview", json={
        "target_role": "Backend Engineer",
        "user_answer": "REST is an architectural style.",
    }, headers=headers)
    assert resp.status_code == 200
    data = resp.json()
    assert "session_id" in data
    assert "feedback" in data
    assert "score" in data
    assert "next_question" in data


@pytest.mark.asyncio
async def test_mock_interview_reuses_session(client, mock_llm):
    headers = await register_and_login(client)
    # First message creates session
    resp1 = await client.post("/api/mock-interview", json={
        "target_role": "Engineer",
        "user_answer": "First answer",
    }, headers=headers)
    sid = resp1.json()["session_id"]

    # Second message reuses session
    resp2 = await client.post("/api/mock-interview", json={
        "target_role": "Engineer",
        "session_id": sid,
        "user_answer": "Second answer",
    }, headers=headers)
    assert resp2.json()["session_id"] == sid


@pytest.mark.asyncio
async def test_mock_messages_persist_in_session_detail(client, mock_llm):
    headers = await register_and_login(client)
    # Send a mock message
    resp = await client.post("/api/mock-interview", json={
        "target_role": "Engineer",
        "user_answer": "My answer",
    }, headers=headers)
    sid = resp.json()["session_id"]

    # Fetch session detail
    detail = await client.get(f"/api/sessions/{sid}", headers=headers)
    assert detail.status_code == 200
    data = detail.json()
    assert data["session_type"] == "mock"
    assert len(data["messages"]) == 2  # candidate + interviewer
    assert data["messages"][0]["role"] == "candidate"
    assert data["messages"][0]["content"] == "My answer"
    assert data["messages"][1]["role"] == "interviewer"


# ============================================================
# Session detail endpoint
# ============================================================

@pytest.mark.asyncio
async def test_session_detail_with_questions(client, mock_llm):
    headers = await register_and_login(client)
    resp = await client.post("/api/generate-questions", json={
        "target_role": "Frontend Dev",
        "skills": ["React"],
    }, headers=headers)
    sid = resp.json()["session_id"]

    detail = await client.get(f"/api/sessions/{sid}", headers=headers)
    assert detail.status_code == 200
    data = detail.json()
    assert data["target_role"] == "Frontend Dev"
    assert data["session_type"] == "questions"
    assert len(data["questions"]) == 3
    assert data["questions"][0]["type"] == "Technical"
    assert "question" in data["questions"][0]
    assert "suggested_answer" in data["questions"][0]


@pytest.mark.asyncio
async def test_session_detail_not_found(client):
    headers = await register_and_login(client)
    resp = await client.get("/api/sessions/9999", headers=headers)
    assert resp.status_code == 404


@pytest.mark.asyncio
async def test_session_detail_other_users_session(client, mock_llm):
    """User A cannot see User B's sessions."""
    headers_a = await register_and_login(client, "a@test.com", "pass1234")
    resp = await client.post("/api/generate-questions", json={
        "target_role": "Engineer",
    }, headers=headers_a)
    sid = resp.json()["session_id"]

    # User B tries to access User A's session
    headers_b = await register_and_login(client, "b@test.com", "pass5678")
    resp = await client.get(f"/api/sessions/{sid}", headers=headers_b)
    assert resp.status_code == 404


# ============================================================
# Stats: per-user counts from DB
# ============================================================

@pytest.mark.asyncio
async def test_stats_reflect_generated_questions(client, mock_llm):
    headers = await register_and_login(client)
    await client.post("/api/generate-questions", json={"target_role": "Engineer"}, headers=headers)
    await client.post("/api/generate-questions", json={"target_role": "Designer"}, headers=headers)

    resp = await client.get("/api/stats", headers=headers)
    data = resp.json()
    assert data["total_sessions"] == 2
    assert data["questions_generated"] == 6  # 3 per session


@pytest.mark.asyncio
async def test_stats_count_mock_sessions(client, mock_llm):
    headers = await register_and_login(client)
    await client.post("/api/mock-interview", json={
        "target_role": "Engineer",
        "user_answer": "answer",
    }, headers=headers)

    resp = await client.get("/api/stats", headers=headers)
    data = resp.json()
    assert data["mock_sessions"] == 1
    assert data["total_sessions"] == 1


@pytest.mark.asyncio
async def test_stats_empty_for_new_user(client):
    headers = await register_and_login(client)
    resp = await client.get("/api/stats", headers=headers)
    data = resp.json()
    assert data["questions_generated"] == 0
    assert data["mock_sessions"] == 0
    assert data["total_sessions"] == 0


# ============================================================
# History: per-user, ordered
# ============================================================

@pytest.mark.asyncio
async def test_history_returns_user_sessions(client, mock_llm):
    headers = await register_and_login(client)
    await client.post("/api/generate-questions", json={"target_role": "Engineer"}, headers=headers)
    await client.post("/api/mock-interview", json={"target_role": "Engineer", "user_answer": "test"}, headers=headers)

    resp = await client.get("/api/history", headers=headers)
    data = resp.json()
    assert len(data["sessions"]) == 2
    types = {s["session_type"] for s in data["sessions"]}
    assert types == {"questions", "mock"}


@pytest.mark.asyncio
async def test_history_isolated_per_user(client, mock_llm):
    """User A's history doesn't leak into User B's."""
    headers_a = await register_and_login(client, "a@test.com", "pass1234")
    await client.post("/api/generate-questions", json={"target_role": "Engineer"}, headers=headers_a)

    headers_b = await register_and_login(client, "b@test.com", "pass5678")
    resp = await client.get("/api/history", headers=headers_b)
    assert len(resp.json()["sessions"]) == 0


# ============================================================
# Preparation tips (still works with auth)
# ============================================================

@pytest.mark.asyncio
async def test_preparation_tips_authenticated(client, mock_llm):
    headers = await register_and_login(client)
    resp = await client.post("/api/preparation-tips", json={
        "target_role": "Frontend Engineer",
        "skills": ["React", "TypeScript"],
        "experience_level": "1-3 years",
    }, headers=headers)
    assert resp.status_code == 200
    data = resp.json()
    assert "tips" in data
    assert len(data["tips"]) >= 1


# ============================================================
# Edge cases
# ============================================================

@pytest.mark.asyncio
async def test_full_flow_register_generate_mock(client, mock_llm):
    """Full flow: register → login → generate → mock → check history."""
    # Register + login
    reg = await client.post("/api/register", json={"email": "flow@test.com", "password": "flowpass1"})
    assert reg.status_code == 200
    login = await client.post("/api/login", json={"email": "flow@test.com", "password": "flowpass1"})
    token = login.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Generate questions
    gen = await client.post("/api/generate-questions", json={
        "target_role": "Full Stack Developer",
        "skills": ["Python", "React"],
    }, headers=headers)
    assert gen.status_code == 200
    assert "session_id" in gen.json()

    # Mock interview
    mock = await client.post("/api/mock-interview", json={
        "target_role": "Full Stack Developer",
        "user_answer": "I would use React for the frontend and FastAPI for the backend.",
    }, headers=headers)
    assert mock.status_code == 200
    assert "session_id" in mock.json()

    # Check stats
    stats = await client.get("/api/stats", headers=headers)
    data = stats.json()
    assert data["total_sessions"] == 2
    assert data["questions_generated"] == 3
    assert data["mock_sessions"] == 1


@pytest.mark.asyncio
async def test_multiple_users_independent(client):
    """Two users can register and login independently."""
    await client.post("/api/register", json={"email": "a@test.com", "password": "pass1234"})
    await client.post("/api/register", json={"email": "b@test.com", "password": "pass5678"})

    resp_a = await client.post("/api/login", json={"email": "a@test.com", "password": "pass1234"})
    resp_b = await client.post("/api/login", json={"email": "b@test.com", "password": "pass5678"})

    assert resp_a.status_code == 200
    assert resp_b.status_code == 200
    assert resp_a.json()["access_token"] != resp_b.json()["access_token"]

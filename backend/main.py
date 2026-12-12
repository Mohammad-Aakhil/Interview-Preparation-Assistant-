from fastapi import FastAPI, HTTPException, Request, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from sqlalchemy.orm import Session
from dotenv import load_dotenv
import os

load_dotenv()

from ai import call_llm, parse_json_response
from prompts import GENERATE_QUESTIONS_PROMPT, MOCK_INTERVIEW_PROMPT, PREPARATION_TIPS_PROMPT
from database import (
    User, InterviewSession, GeneratedQuestion, MockMessage,
    create_tables, get_db,
)
from auth import (
    RegisterRequest, LoginRequest, TokenResponse, UserResponse,
    hash_password, verify_password, create_access_token, get_current_user,
)

app = FastAPI(title="InterviewPrep AI")

# Comma-separated list of allowed origins, e.g. "http://localhost:5173,https://example.com"
CORS_ORIGINS = [
    origin.strip()
    for origin in os.getenv("CORS_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173").split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup():
    create_tables()


# --- Pydantic Models ---

class GenerateRequest(BaseModel):
    resume_text: str = ""
    target_role: str = "Software Engineer"
    experience_level: str = "Fresher"
    skills: list[str] = []
    count: int = 9

class MockInterviewRequest(BaseModel):
    target_role: str = "Software Engineer"
    session_id: int | None = None  # link to existing mock session
    question: str = ""
    user_answer: str = ""
    context: str = ""

class TipsRequest(BaseModel):
    target_role: str = "Software Engineer"
    skills: list[str] = []
    experience_level: str = "Fresher"


# --- Auth Endpoints (public) ---

@app.post("/api/register", response_model=UserResponse)
def register(req: RegisterRequest, db: Session = Depends(get_db)):
    existing = db.query(User).filter(User.email == req.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    if len(req.password) < 6:
        raise HTTPException(status_code=400, detail="Password must be at least 6 characters")
    user = User(email=req.email, hashed_password=hash_password(req.password))
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@app.post("/api/login", response_model=TokenResponse)
def login(req: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == req.email).first()
    if not user or not verify_password(req.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    token = create_access_token(user.id, user.email)
    return {"access_token": token, "token_type": "bearer"}


# --- Protected API Endpoints ---

@app.post("/api/generate-questions")
async def generate_questions(
    req: GenerateRequest,
    request: Request,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    api_key = request.headers.get("X-API-Key", "")
    prompt = GENERATE_QUESTIONS_PROMPT.format(
        count=req.count,
        resume_text=req.resume_text or "Not provided",
        target_role=req.target_role,
        experience_level=req.experience_level,
        skills=", ".join(req.skills) if req.skills else "Not specified",
    )
    try:
        raw = await call_llm(prompt, api_key=api_key)
        questions = parse_json_response(raw)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI error: {str(e)}")

    # Persist session + questions
    session = InterviewSession(
        user_id=current_user.id,
        target_role=req.target_role,
        experience_level=req.experience_level,
        session_type="questions",
    )
    db.add(session)
    db.flush()  # get session.id

    for q in questions:
        db.add(GeneratedQuestion(
            session_id=session.id,
            question_type=q.get("type", "Technical"),
            question=q.get("question", ""),
            suggested_answer=q.get("suggested_answer", ""),
        ))
    db.commit()

    return {
        "session_id": session.id,
        "questions": questions,
    }


@app.post("/api/mock-interview")
async def mock_interview(
    req: MockInterviewRequest,
    request: Request,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    api_key = request.headers.get("X-API-Key", "")

    # Create or reuse mock session
    session = None
    if req.session_id:
        session = db.query(InterviewSession).filter(
            InterviewSession.id == req.session_id,
            InterviewSession.user_id == current_user.id,
        ).first()

    if not session:
        session = InterviewSession(
            user_id=current_user.id,
            target_role=req.target_role,
            session_type="mock",
        )
        db.add(session)
        db.flush()

    # Build context from DB messages if no context provided
    context = req.context
    if not context:
        db_messages = db.query(MockMessage).filter(
            MockMessage.session_id == session.id
        ).order_by(MockMessage.created_at.desc()).limit(6).all()
        db_messages.reverse()
        if db_messages:
            context = "\n".join(f"{m.role}: {m.content}" for m in db_messages)
        else:
            context = "This is the start of the interview."

    prompt = MOCK_INTERVIEW_PROMPT.format(
        target_role=req.target_role,
        context=context,
        user_answer=req.user_answer,
    )
    try:
        raw = await call_llm(prompt, api_key=api_key)
        result = parse_json_response(raw)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI error: {str(e)}")

    # Save candidate message
    db.add(MockMessage(
        session_id=session.id,
        role="candidate",
        content=req.user_answer,
    ))
    # Save interviewer response
    db.add(MockMessage(
        session_id=session.id,
        role="interviewer",
        content=result.get("next_question", ""),
        score=result.get("score", ""),
        feedback=result.get("feedback", ""),
    ))
    db.commit()

    return {
        "session_id": session.id,
        "feedback": result.get("feedback", ""),
        "score": result.get("score", ""),
        "next_question": result.get("next_question", ""),
    }


@app.post("/api/preparation-tips")
async def preparation_tips(
    req: TipsRequest,
    request: Request,
    current_user: User = Depends(get_current_user),
):
    api_key = request.headers.get("X-API-Key", "")
    prompt = PREPARATION_TIPS_PROMPT.format(
        target_role=req.target_role,
        skills=", ".join(req.skills) if req.skills else "Not specified",
        experience_level=req.experience_level,
    )
    try:
        raw = await call_llm(prompt, api_key=api_key)
        tips = parse_json_response(raw)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI error: {str(e)}")
    return {"tips": tips}


@app.get("/api/history")
async def get_history(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    sessions = db.query(InterviewSession).filter(
        InterviewSession.user_id == current_user.id,
    ).order_by(InterviewSession.created_at.desc()).limit(50).all()

    return {
        "sessions": [
            {
                "id": s.id,
                "target_role": s.target_role,
                "session_type": s.session_type,
                "question_count": len(s.questions),
                "message_count": len(s.messages),
                "created_at": s.created_at.isoformat() if s.created_at else None,
            }
            for s in sessions
        ],
    }


@app.get("/api/sessions/{session_id}")
async def get_session_detail(
    session_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    session = db.query(InterviewSession).filter(
        InterviewSession.id == session_id,
        InterviewSession.user_id == current_user.id,
    ).first()
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    return {
        "id": session.id,
        "target_role": session.target_role,
        "experience_level": session.experience_level,
        "session_type": session.session_type,
        "created_at": session.created_at.isoformat() if session.created_at else None,
        "questions": [
            {
                "id": q.id,
                "type": q.question_type,
                "question": q.question,
                "suggested_answer": q.suggested_answer,
            }
            for q in session.questions
        ],
        "messages": [
            {
                "id": m.id,
                "role": m.role,
                "content": m.content,
                "score": m.score,
                "feedback": m.feedback,
                "created_at": m.created_at.isoformat() if m.created_at else None,
            }
            for m in session.messages
        ],
    }


@app.get("/api/stats")
async def get_stats(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    sessions = db.query(InterviewSession).filter(
        InterviewSession.user_id == current_user.id,
    ).all()

    total_questions = sum(len(s.questions) for s in sessions)
    mock_sessions = sum(1 for s in sessions if s.session_type == "mock")

    return {
        "questions_generated": total_questions,
        "mock_sessions": mock_sessions,
        "total_sessions": len(sessions),
    }


# Serve frontend (Vite build output)
FRONTEND_DIST = os.path.join(os.path.dirname(__file__), "..", "frontend", "dist")

if os.path.isdir(FRONTEND_DIST):
    app.mount("/assets", StaticFiles(directory=os.path.join(FRONTEND_DIST, "assets")), name="assets")

    @app.get("/{full_path:path}")
    async def serve_spa(full_path: str):
        """Serve index.html for all non-API routes (SPA fallback)."""
        return FileResponse(os.path.join(FRONTEND_DIST, "index.html"))

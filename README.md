# Interview Preparation Assistant

[![CI](https://github.com/Mohammad-Aakhil/Interview-Preparation-Assistant-/actions/workflows/ci.yml/badge.svg)](https://github.com/Mohammad-Aakhil/Interview-Preparation-Assistant-/actions/workflows/ci.yml)

A web app that helps job seekers prepare for interviews. You describe your profile (resume text, target role, experience level and skills) and the app generates tailored interview questions with suggested answers, runs a mock interview with feedback on each answer, and gives preparation tips. Sessions are saved per user so you can review them later.

Built as an MCA final-year project.

![Dashboard](docs/screenshots/fig_8_3_dashboard.png)

## Features

- **Accounts**: register and log in with email and password (bcrypt hashing, JWT tokens).
- **Profile**: paste your resume text, choose a target role and experience level, and add skills.
- **Question generator**: technical, behavioural and situational questions based on your profile, each with a suggested answer.
- **Mock interview**: a chat-style interview where each answer gets feedback, a score and a follow-up question.
- **Preparation tips**: short, role-specific tips while you practise.
- **Dashboard and history**: stats and a list of past sessions, with each session's questions and messages.

| Generated questions | Mock interview |
| --- | --- |
| ![Generated questions](docs/screenshots/fig_8_5_generated_questions.png) | ![Mock interview](docs/screenshots/fig_8_6_mock_interview_chat.png) |

## Tech stack

- **Backend**: Python, FastAPI, SQLAlchemy, SQLite, python-jose (JWT), passlib (bcrypt)
- **AI**: OpenRouter chat completions API (default model `meta-llama/llama-3.3-70b-instruct:free`)
- **Frontend**: React 18, Vite, React Router, Tailwind CSS
- **Tests**: pytest, pytest-asyncio, httpx

## Project layout

```
backend/    FastAPI app (main.py, auth.py, ai.py, database.py, prompts.py)
frontend/   React + Vite app
tests/      Backend API tests
docs/       Project report and screenshots
design/     Early UI mockups
tools/      Helper scripts used to build the report and screenshots
```

## Setup

You need Python 3.10+ and Node.js 18+.

### Backend

```bash
# from the project root
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install -r backend/requirements.txt

cd backend
cp .env.example .env      # then edit .env and fill in real values
uvicorn main:app --reload
```

The API runs at http://localhost:8000. The SQLite database file is created on first start.

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173. Vite proxies `/api` requests to the backend on port 8000.

To serve the built frontend from the backend instead, run `npm run build`. FastAPI then serves `frontend/dist` at http://localhost:8000.

## Environment variables

Set these in `backend/.env` (see `backend/.env.example`).

| Variable | Required | Description |
| --- | --- | --- |
| `JWT_SECRET_KEY` | Yes | Secret for signing login tokens. The backend will not start without it. Generate one with `python -c "import secrets; print(secrets.token_urlsafe(48))"`. |
| `OPENROUTER_API_KEY` | No* | Server-side OpenRouter key, used when the browser does not send one. |
| `OPENROUTER_MODEL` | No | OpenRouter model id. Defaults to `meta-llama/llama-3.3-70b-instruct:free`. |
| `CORS_ORIGINS` | No | Comma-separated allowed origins. Defaults to `http://localhost:5173,http://127.0.0.1:5173`. |
| `DATABASE_URL` | No | SQLAlchemy URL. Defaults to `sqlite:///./interviewprep.db`. |

\* AI features need a key from somewhere: either this variable or a key entered in the app.

### About the OpenRouter key in the browser

Users can enter their own OpenRouter key in the sidebar. It is stored in the browser's `localStorage` and sent to the backend in an `X-API-Key` header on AI requests. If no key is sent, the backend falls back to `OPENROUTER_API_KEY`. Keys in `localStorage` can be read by any script running on the page, so only use this on a machine and deployment you trust.

## Running the tests

```bash
# from the project root, with the venv active
pytest tests
```

The tests use an in-memory SQLite database and mock the AI calls, so they need no API key or network access.

## Current limitations

- The resume is pasted as plain text. File upload (PDF/DOCX) is not supported.
- The profile (resume text, role, level, skills) is not saved to the database. It lives in the browser session and is lost on refresh.
- Login tokens expire after 60 minutes and there is no refresh token.
- SQLite only; there is no migration tool, so schema changes need a fresh database.
- AI output quality and speed depend on the chosen OpenRouter model and its free-tier limits.

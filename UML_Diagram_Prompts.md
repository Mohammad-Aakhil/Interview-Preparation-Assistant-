# UML Diagram Prompts for InterviewPrep AI

Use these prompts with any AI image generator (ChatGPT, Gemini, etc.) to generate UML diagrams for the project report.

---

## Fig 4.1: System Architecture Diagram

```
Generate a professional system architecture diagram for a web application called "InterviewPrep AI" with these components:

LEFT SIDE - Client Layer:
- "React 18 SPA" box containing: Login Page, Dashboard, Profile Page, Questions Page, Mock Interview Page
- Below it: "Vite Dev Server (port 5173)" with a proxy arrow labeled "/api/*" going right

CENTER - API Layer:
- "FastAPI Backend (port 8000)" box containing: Auth Endpoints (register, login), AI Endpoints (generate-questions, mock-interview, preparation-tips), Data Endpoints (history, stats, sessions)
- Below the FastAPI box: "JWT Auth Middleware" as a horizontal bar

RIGHT SIDE - Data & External:
- "SQLite Database" cylinder containing 4 tables: users, interview_sessions, generated_questions, mock_messages
- "OpenRouter API" cloud shape with arrow labeled "LLM Requests (stepfun/step-3.5-flash)"

ARROWS:
- React SPA → FastAPI: "REST API (JSON) + JWT Token"
- FastAPI → SQLite: "SQLAlchemy ORM"
- FastAPI → OpenRouter: "httpx async HTTP"
- Vite proxy → FastAPI: dashed arrow

Use a clean, professional style with blue/indigo color scheme. Label it "Fig 4.1: System Architecture Diagram".
```

---

## Fig 4.2: Entity-Relationship Diagram

```
Generate a professional Entity-Relationship (ER) diagram for a database with these 4 tables:

1. USERS table:
   - id (PK, Integer)
   - email (String, UNIQUE)
   - hashed_password (String)
   - created_at (DateTime)

2. INTERVIEW_SESSIONS table:
   - id (PK, Integer)
   - user_id (FK → users.id)
   - target_role (String)
   - experience_level (String)
   - session_type (String: "questions" or "mock")
   - created_at (DateTime)

3. GENERATED_QUESTIONS table:
   - id (PK, Integer)
   - session_id (FK → interview_sessions.id)
   - question_type (String: "Technical"/"Behavioral"/"Situational")
   - question (Text)
   - suggested_answer (Text)
   - created_at (DateTime)

4. MOCK_MESSAGES table:
   - id (PK, Integer)
   - session_id (FK → interview_sessions.id)
   - role (String: "interviewer"/"candidate")
   - content (Text)
   - score (String)
   - feedback (Text)
   - created_at (DateTime)

RELATIONSHIPS:
- users 1──────∞ interview_sessions
- interview_sessions 1──────∞ generated_questions
- interview_sessions 1──────∞ mock_messages

Use standard ER diagram notation with PK/FK labels, crow's foot notation for cardinality. Clean professional style. Label it "Fig 4.2: Entity-Relationship Diagram".
```

---

## Fig 4.3: Use Case Diagram — User Authentication

```
Generate a UML Use Case Diagram for the authentication module of "InterviewPrep AI":

ACTORS:
- "User" (stick figure, left side)
- "System" (stick figure, right side)

USE CASES (inside a system boundary rectangle labeled "InterviewPrep AI - Authentication"):
1. "Register" — connected to User
   - includes → "Validate Email Uniqueness" (connected to System)
   - includes → "Hash Password with Bcrypt" (connected to System)
2. "Login" — connected to User
   - includes → "Verify Credentials" (connected to System)
   - includes → "Generate JWT Token" (connected to System)
3. "Access Protected Resource" — connected to User
   - includes → "Validate JWT Token" (connected to System)
4. "Logout" — connected to User

Use standard UML use case notation with <<include>> stereotypes on dashed arrows. Clean professional style. Label it "Fig 4.3: Use Case Diagram — User Authentication".
```

---

## Fig 4.4: Use Case Diagram — Interview Preparation

```
Generate a UML Use Case Diagram for the core features of "InterviewPrep AI":

ACTORS:
- "Authenticated User" (stick figure, left side)
- "OpenRouter LLM" (stick figure, right side)

USE CASES (inside a system boundary rectangle labeled "InterviewPrep AI - Interview Preparation"):
1. "Set Up Profile" — connected to User (input resume, role, experience, skills)
2. "Generate Interview Questions" — connected to User and LLM
   - includes → "Persist Session & Questions to DB"
3. "Filter Questions by Category" — connected to User
4. "Start Mock Interview" — connected to User and LLM
   - includes → "Evaluate Response & Score"
   - includes → "Persist Messages to DB"
5. "View Preparation Tips" — connected to User and LLM
6. "View Dashboard Statistics" — connected to User
7. "View Session History" — connected to User
8. "View Session Detail" — connected to User
   - extends → "View Session History"

Use standard UML use case notation with <<include>> and <<extend>> stereotypes. Clean professional style. Label it "Fig 4.4: Use Case Diagram — Interview Preparation".
```

---

## Fig 4.5: Sequence Diagram — Question Generation Flow

```
Generate a UML Sequence Diagram showing the question generation flow in "InterviewPrep AI":

PARTICIPANTS (left to right):
1. :User
2. :React Frontend
3. :FastAPI Backend
4. :Auth Middleware
5. :OpenRouter API
6. :SQLite Database

MESSAGES (in order):
1. User → React: Fill profile (resume, role, skills) & click "Generate"
2. React → FastAPI: POST /api/generate-questions {resume_text, target_role, skills} + JWT header
3. FastAPI → Auth Middleware: Validate JWT token
4. Auth Middleware → SQLite: Query user by ID
5. SQLite → Auth Middleware: Return User object
6. Auth Middleware → FastAPI: User authenticated
7. FastAPI → FastAPI: Construct LLM prompt from profile data
8. FastAPI → OpenRouter: POST /chat/completions {model, prompt}
9. OpenRouter → FastAPI: JSON response with questions array
10. FastAPI → FastAPI: parse_json_response() — strip markdown fences
11. FastAPI → SQLite: INSERT InterviewSession (user_id, target_role, type="questions")
12. FastAPI → SQLite: INSERT GeneratedQuestion × N (session_id, type, question, answer)
13. SQLite → FastAPI: Commit OK
14. FastAPI → React: 200 {session_id, questions[]}
15. React → React: setQuestions(data.questions), navigate to /questions
16. React → User: Display question cards with category filters

Use standard UML sequence diagram notation with activation bars. Label it "Fig 4.5: Sequence Diagram — Question Generation Flow".
```

---

## Fig 4.6: Sequence Diagram — Mock Interview Flow

```
Generate a UML Sequence Diagram showing the mock interview conversation flow in "InterviewPrep AI":

PARTICIPANTS (left to right):
1. :User
2. :React Frontend
3. :FastAPI Backend
4. :OpenRouter API
5. :SQLite Database

MESSAGES (in order):
1. User → React: Type answer in chat input & press Send
2. React → React: Add user message bubble to chat, show loading spinner
3. React → FastAPI: POST /api/mock-interview {target_role, session_id, user_answer, context} + JWT
4. FastAPI → FastAPI: Validate JWT, get current_user
5. FastAPI → SQLite: Query InterviewSession by session_id + user_id
6. alt [session exists]: SQLite → FastAPI: Return existing session
7. alt [no session]: FastAPI → SQLite: INSERT new InterviewSession (type="mock")
8. FastAPI → SQLite: Load last 6 MockMessages for context
9. FastAPI → OpenRouter: POST /chat/completions {prompt with context + user_answer}
10. OpenRouter → FastAPI: JSON {feedback, score, next_question}
11. FastAPI → SQLite: INSERT MockMessage (role="candidate", content=user_answer)
12. FastAPI → SQLite: INSERT MockMessage (role="interviewer", content=next_question, score, feedback)
13. FastAPI → React: 200 {session_id, feedback, score, next_question}
14. React → React: Remove spinner, add AI message bubble
15. React → React: Update coaching sidebar (score + feedback)
16. React → User: Display feedback and next question

Show this as a LOOP fragment labeled "Repeat for each Q&A exchange". Label it "Fig 4.6: Sequence Diagram — Mock Interview Flow".
```

---

## Fig 4.7: Activity Diagram — User Registration and Login

```
Generate a UML Activity Diagram for the registration and login flow of "InterviewPrep AI":

START (filled circle)
↓
DECISION DIAMOND: "New User?"
├── [Yes] → "Enter Email & Password" → "Click Create Account"
│   → DECISION: "Email already exists?"
│   ├── [Yes] → "Display error: Email already registered" → back to "Enter Email & Password"
│   └── [No] → DECISION: "Password ≥ 6 chars?"
│       ├── [No] → "Display error: Password too short" → back to "Enter Email & Password"
│       └── [Yes] → "Hash password with bcrypt" → "Store user in DB"
│           → "Auto-login: call /api/login" → "Receive JWT token"
│           → "Store token in localStorage" → "Set isLoggedIn = true"
│           → "Navigate to Dashboard" → END
│
└── [No] → "Enter Email & Password" → "Click Sign In"
    → "Send POST /api/login"
    → DECISION: "Credentials valid?"
    ├── [No] → "Display error: Invalid email or password" → back to "Enter Email & Password"
    └── [Yes] → "Receive JWT token" → "Store token in localStorage"
        → "Set isLoggedIn = true" → "Navigate to Dashboard" → END

Use swimlanes for "Frontend" and "Backend". Standard UML activity diagram notation with rounded-rectangle actions, diamond decisions, filled circle start, bulls-eye end. Label it "Fig 4.7: Activity Diagram — User Registration and Login".
```

---

## Fig 4.8: Activity Diagram — Mock Interview Session

```
Generate a UML Activity Diagram for a mock interview session in "InterviewPrep AI":

START (filled circle)
↓
"User navigates to Mock Interview page"
↓
DECISION: "Questions generated?"
├── [Yes] → "Load first question from generated questions" → "Display question as AI message"
└── [No] → "Display default greeting message"
↓
"User types answer in chat input"
↓
"User clicks Send or presses Enter"
↓
FORK BAR (parallel):
├── "Add user message bubble to chat feed"
├── "Increment message count"
└── "Show loading spinner"
↓
"Send POST /api/mock-interview with answer + session_id"
↓
JOIN BAR — Backend Processing:
├── "Create/reuse mock session in DB"
├── "Build context from last 6 DB messages"
├── "Call OpenRouter LLM with prompt"
└── "Parse JSON response"
↓
FORK BAR (parallel persistence):
├── "Save candidate message to mock_messages"
└── "Save interviewer message with score + feedback to mock_messages"
↓
"Return response to frontend"
↓
FORK BAR (parallel UI updates):
├── "Remove loading spinner"
├── "Add AI message bubble with feedback + next question"
├── "Update coaching sidebar with score and feedback"
└── "Update mock history state"
↓
DECISION: "User wants to continue?"
├── [Yes] → loop back to "User types answer in chat input"
└── [No] → "User navigates away" → END

Use standard UML activity diagram notation. Label it "Fig 4.8: Activity Diagram — Mock Interview Session".
```

---

## Fig 4.9: Class Diagram

```
Generate a UML Class Diagram for the "InterviewPrep AI" backend models:

CLASS: User
- id: Integer <<PK>>
- email: String <<UNIQUE>>
- hashed_password: String
- created_at: DateTime
+ sessions: List<InterviewSession>

CLASS: InterviewSession
- id: Integer <<PK>>
- user_id: Integer <<FK>>
- target_role: String
- experience_level: String
- session_type: String {"questions", "mock"}
- created_at: DateTime
+ user: User
+ questions: List<GeneratedQuestion>
+ messages: List<MockMessage>

CLASS: GeneratedQuestion
- id: Integer <<PK>>
- session_id: Integer <<FK>>
- question_type: String {"Technical", "Behavioral", "Situational"}
- question: Text
- suggested_answer: Text
- created_at: DateTime
+ session: InterviewSession

CLASS: MockMessage
- id: Integer <<PK>>
- session_id: Integer <<FK>>
- role: String {"interviewer", "candidate"}
- content: Text
- score: String {"Excellent", "Good", "Needs Improvement", ""}
- feedback: Text
- created_at: DateTime
+ session: InterviewSession

RELATIONSHIPS:
- User "1" ────── "0..*" InterviewSession (composition, cascade delete)
- InterviewSession "1" ────── "0..*" GeneratedQuestion (composition, cascade delete)
- InterviewSession "1" ────── "0..*" MockMessage (composition, cascade delete, ordered by created_at)

Show attributes with - (private) and methods/relationships with + (public). Use standard UML class diagram notation with visibility markers. Label it "Fig 4.9: Class Diagram".
```

---

## Fig 4.10: State Machine Diagram — Interview Session Lifecycle

```
Generate a UML State Machine Diagram showing the lifecycle of an InterviewSession in "InterviewPrep AI":

INITIAL STATE (filled circle)
↓
STATE: "Created"
  - entry / Insert InterviewSession row in DB
  - session_type is set to "questions" or "mock"
↓
TRANSITION: [session_type == "questions"]
→ STATE: "Generating Questions"
    - do / Call OpenRouter LLM with profile prompt
    - do / Parse JSON response
  ↓
  TRANSITION: [LLM response received]
  → STATE: "Questions Stored"
      - entry / INSERT GeneratedQuestion rows (3-9 per session)
      - entry / Commit to database
    ↓
    → FINAL STATE (bulls-eye) ← session complete

TRANSITION from "Created": [session_type == "mock"]
→ STATE: "Mock Active" (composite state containing):
    ┌──────────────────────────────┐
    │  STATE: "Awaiting Answer"    │
    │    ↓ [user sends answer]     │
    │  STATE: "Processing"         │
    │    - do / Build context      │
    │    - do / Call LLM           │
    │    - do / Parse response     │
    │    ↓ [response received]     │
    │  STATE: "Persisting"         │
    │    - entry / Save candidate  │
    │      message to DB           │
    │    - entry / Save interviewer│
    │      message + score to DB   │
    │    ↓ [commit OK]             │
    │  STATE: "Feedback Displayed" │
    │    - entry / Show score      │
    │    - entry / Show next Q     │
    │    ↓ [user types next]       │
    │  → back to "Awaiting Answer" │
    └──────────────────────────────┘
  ↓
  TRANSITION: [user navigates away]
  → FINAL STATE (bulls-eye)

Use standard UML state machine notation with rounded rectangles, composite states, transitions with guards in [brackets]. Label it "Fig 4.10: State Machine Diagram — Interview Session Lifecycle".
```

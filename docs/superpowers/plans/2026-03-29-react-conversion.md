# React Conversion Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Convert the monolithic `frontend/index.html` into a Vite + React + React Router + Tailwind CSS application with separated pages and concerns.

**Architecture:** SPA with React Router for 4 routes (Dashboard, Profile, Questions, Mock Interview). Shared state via React Context (API key, skills, questions, mock history). All API calls centralized in `api.js`. Layout component wraps sidebar + topbar around page outlet.

**Tech Stack:** Vite, React 18, React Router 6, Tailwind CSS 3, PostCSS

---

## File Structure

```
frontend/
├── index.html                  # Vite HTML entry (minimal, just <div id="root">)
├── package.json                # Dependencies and scripts
├── vite.config.js              # Vite config with proxy to FastAPI
├── tailwind.config.js          # All custom colors from original
├── postcss.config.js           # Tailwind + autoprefixer
├── src/
│   ├── main.jsx                # ReactDOM.createRoot + BrowserRouter + AppProvider
│   ├── index.css               # @tailwind directives + custom styles (spinner, glass, etc.)
│   ├── api.js                  # All 5 API call functions
│   ├── context/
│   │   └── AppContext.jsx      # React Context: skills, questions, apiKey, mockHistory, stats
│   ├── components/
│   │   ├── Sidebar.jsx         # Nav links with active state via useLocation
│   │   ├── TopBar.jsx          # Header bar
│   │   ├── Layout.jsx          # Sidebar + TopBar + <Outlet />
│   │   ├── SkillTags.jsx       # Skill input + removable tag chips
│   │   └── QuestionCard.jsx    # Single question article with toggle answer
│   └── pages/
│       ├── Dashboard.jsx       # Stats cards + recent sessions list
│       ├── Profile.jsx         # Form + tips sidebar + generate button
│       ├── Questions.jsx       # Filter tabs + question list + action bar
│       └── MockInterview.jsx   # Chat feed + input + coaching sidebar
```

---

### Task 1: Scaffold Vite + React Project

**Files:**
- Create: `frontend/package.json`
- Create: `frontend/vite.config.js`
- Create: `frontend/tailwind.config.js`
- Create: `frontend/postcss.config.js`
- Create: `frontend/index.html` (overwrite existing)
- Create: `frontend/src/main.jsx`
- Create: `frontend/src/index.css`

- [ ] **Step 1: Create `package.json`**

```json
{
  "name": "interviewprep-ai",
  "private": true,
  "version": "1.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "vite build",
    "preview": "vite preview"
  },
  "dependencies": {
    "react": "^18.3.1",
    "react-dom": "^18.3.1",
    "react-router-dom": "^6.28.0"
  },
  "devDependencies": {
    "@vitejs/plugin-react": "^4.3.4",
    "autoprefixer": "^10.4.20",
    "postcss": "^8.4.49",
    "tailwindcss": "^3.4.16",
    "vite": "^6.0.3"
  }
}
```

- [ ] **Step 2: Create `vite.config.js`**

```js
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true,
      },
    },
  },
})
```

- [ ] **Step 3: Create `tailwind.config.js`**

```js
/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,jsx}'],
  theme: {
    extend: {
      colors: {
        'surface-container-lowest': '#ffffff',
        'on-secondary': '#ffffff',
        'primary-container': '#4f46e5',
        'inverse-on-surface': '#eff1f3',
        'background': '#f7f9fb',
        'primary': '#3525cd',
        'tertiary-fixed': '#ffdbcc',
        'secondary-fixed': '#e2dfff',
        'secondary': '#58579b',
        'primary-fixed': '#e2dfff',
        'on-surface': '#191c1e',
        'surface-variant': '#e0e3e5',
        'on-primary': '#ffffff',
        'primary-fixed-dim': '#c3c0ff',
        'surface-bright': '#f7f9fb',
        'surface-container-low': '#f2f4f6',
        'on-primary-fixed': '#0f0069',
        'outline': '#777587',
        'on-primary-container': '#dad7ff',
        'on-background': '#191c1e',
        'surface-dim': '#d8dadc',
        'outline-variant': '#c7c4d8',
        'surface-container-highest': '#e0e3e5',
        'error-container': '#ffdad6',
        'surface-container-high': '#e6e8ea',
        'surface-container': '#eceef0',
        'error': '#ba1a1a',
        'tertiary-fixed-dim': '#ffb695',
        'on-tertiary-fixed-variant': '#7b2f00',
        'on-primary-fixed-variant': '#3323cc',
        'on-secondary-container': '#454386',
        'inverse-surface': '#2d3133',
        'secondary-container': '#b6b4ff',
        'on-tertiary': '#ffffff',
        'surface': '#f7f9fb',
        'on-tertiary-container': '#ffd2be',
        'tertiary': '#7e3000',
        'on-error': '#ffffff',
        'on-error-container': '#93000a',
        'tertiary-container': '#a44100',
        'on-surface-variant': '#464555',
      },
      fontFamily: {
        headline: ['Inter'],
        body: ['Inter'],
        label: ['Inter'],
      },
    },
  },
  plugins: [require('@tailwindcss/forms')],
}
```

Note: Add `@tailwindcss/forms` to devDependencies in package.json:
```json
"@tailwindcss/forms": "^0.5.9"
```

- [ ] **Step 4: Create `postcss.config.js`**

```js
export default {
  plugins: {
    tailwindcss: {},
    autoprefixer: {},
  },
}
```

- [ ] **Step 5: Create `index.html`**

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>InterviewPrep AI</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap" rel="stylesheet" />
    <link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&display=swap" rel="stylesheet" />
  </head>
  <body class="bg-surface font-body">
    <div id="root"></div>
    <script type="module" src="/src/main.jsx"></script>
  </body>
</html>
```

- [ ] **Step 6: Create `src/index.css`**

```css
@tailwind base;
@tailwind components;
@tailwind utilities;

body {
  font-family: 'Inter', sans-serif;
  background-color: #f7f9fb;
  color: #191c1e;
}

.material-symbols-outlined {
  font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24;
}

.primary-gradient {
  background: linear-gradient(135deg, #3525cd 0%, #4f46e5 100%);
}

.glass-card {
  background: rgba(255, 255, 255, 0.8);
  backdrop-filter: blur(20px);
}

.glass-overlay {
  background: rgba(255, 255, 255, 0.8);
  backdrop-filter: blur(20px);
}

.no-scrollbar::-webkit-scrollbar {
  display: none;
}

.spinner {
  border: 3px solid #e2dfff;
  border-top: 3px solid #3525cd;
  border-radius: 50%;
  width: 24px;
  height: 24px;
  animation: spin 0.8s linear infinite;
  display: inline-block;
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}
```

- [ ] **Step 7: Create `src/main.jsx` (placeholder)**

```jsx
import React from 'react'
import ReactDOM from 'react-dom/client'
import './index.css'

function App() {
  return <div className="text-primary text-2xl p-8">InterviewPrep AI - React Setup Works!</div>
}

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
)
```

- [ ] **Step 8: Install dependencies and verify**

```bash
cd frontend && npm install
npm run dev
```

Expected: Vite dev server starts on http://localhost:5173, shows "InterviewPrep AI - React Setup Works!" with purple text.

- [ ] **Step 9: Commit**

```bash
git add frontend/
git commit -m "feat: scaffold Vite + React + Tailwind project"
```

---

### Task 2: API Layer

**Files:**
- Create: `frontend/src/api.js`

- [ ] **Step 1: Create `src/api.js`**

```jsx
const API_BASE = ''

function getApiKey() {
  return localStorage.getItem('openrouter_key') || ''
}

function setApiKey(key) {
  localStorage.setItem('openrouter_key', key)
}

async function generateQuestions({ resumeText, targetRole, experienceLevel, skills, count = 9 }) {
  const resp = await fetch(`${API_BASE}/api/generate-questions`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', 'X-API-Key': getApiKey() },
    body: JSON.stringify({
      resume_text: resumeText,
      target_role: targetRole,
      experience_level: experienceLevel,
      skills,
      count,
    }),
  })
  if (!resp.ok) throw new Error(await resp.text())
  return resp.json()
}

async function fetchMockResponse({ targetRole, question, userAnswer, context }) {
  const resp = await fetch(`${API_BASE}/api/mock-interview`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', 'X-API-Key': getApiKey() },
    body: JSON.stringify({
      target_role: targetRole,
      question,
      user_answer: userAnswer,
      context,
    }),
  })
  if (!resp.ok) throw new Error(await resp.text())
  return resp.json()
}

async function fetchPreparationTips({ targetRole, skills, experienceLevel }) {
  const resp = await fetch(`${API_BASE}/api/preparation-tips`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', 'X-API-Key': getApiKey() },
    body: JSON.stringify({
      target_role: targetRole,
      skills,
      experience_level: experienceLevel,
    }),
  })
  if (!resp.ok) return { tips: [] }
  return resp.json()
}

async function fetchStats() {
  const resp = await fetch(`${API_BASE}/api/stats`)
  if (!resp.ok) return { questions_generated: 0, mock_sessions: 0, total_sessions: 0 }
  return resp.json()
}

async function fetchHistory() {
  const resp = await fetch(`${API_BASE}/api/history`)
  if (!resp.ok) return { sessions: [], last_questions: [] }
  return resp.json()
}

export { getApiKey, setApiKey, generateQuestions, fetchMockResponse, fetchPreparationTips, fetchStats, fetchHistory }
```

- [ ] **Step 2: Commit**

```bash
git add frontend/src/api.js
git commit -m "feat: add centralized API layer"
```

---

### Task 3: App Context

**Files:**
- Create: `frontend/src/context/AppContext.jsx`

- [ ] **Step 1: Create `src/context/AppContext.jsx`**

```jsx
import { createContext, useContext, useState, useEffect } from 'react'
import { getApiKey, setApiKey as saveApiKey } from '../api'

const AppContext = createContext(null)

export function AppProvider({ children }) {
  const [apiKey, setApiKeyState] = useState(() => getApiKey())
  const [skills, setSkills] = useState([])
  const [questions, setQuestions] = useState([])
  const [resumeText, setResumeText] = useState('')
  const [targetRole, setTargetRole] = useState('')
  const [experienceLevel, setExperienceLevel] = useState('Fresher')
  const [tips, setTips] = useState([])
  const [mockHistory, setMockHistory] = useState([])
  const [mockMessageCount, setMockMessageCount] = useState(0)

  function updateApiKey(key) {
    saveApiKey(key)
    setApiKeyState(key)
  }

  function addSkill(skill) {
    if (skill && !skills.includes(skill)) {
      setSkills(prev => [...prev, skill])
    }
  }

  function removeSkill(index) {
    setSkills(prev => prev.filter((_, i) => i !== index))
  }

  function resetMock() {
    setMockHistory([])
    setMockMessageCount(0)
  }

  const value = {
    apiKey, updateApiKey,
    skills, addSkill, removeSkill, setSkills,
    questions, setQuestions,
    resumeText, setResumeText,
    targetRole, setTargetRole,
    experienceLevel, setExperienceLevel,
    tips, setTips,
    mockHistory, setMockHistory,
    mockMessageCount, setMockMessageCount,
    resetMock,
  }

  return <AppContext.Provider value={value}>{children}</AppContext.Provider>
}

export function useApp() {
  const ctx = useContext(AppContext)
  if (!ctx) throw new Error('useApp must be used within AppProvider')
  return ctx
}
```

- [ ] **Step 2: Commit**

```bash
git add frontend/src/context/
git commit -m "feat: add AppContext for shared state"
```

---

### Task 4: Layout Components (Sidebar, TopBar, Layout)

**Files:**
- Create: `frontend/src/components/Sidebar.jsx`
- Create: `frontend/src/components/TopBar.jsx`
- Create: `frontend/src/components/Layout.jsx`

- [ ] **Step 1: Create `src/components/Sidebar.jsx`**

```jsx
import { NavLink } from 'react-router-dom'
import { useApp } from '../context/AppContext'
import { useState } from 'react'

const navItems = [
  { to: '/', icon: 'dashboard', label: 'Dashboard' },
  { to: '/profile', icon: 'person', label: 'Profile' },
  { to: '/questions', icon: 'quiz', label: 'Questions' },
  { to: '/mock', icon: 'video_chat', label: 'Mock Interview' },
]

export default function Sidebar() {
  const { apiKey, updateApiKey } = useApp()
  const [keyInput, setKeyInput] = useState(apiKey)

  function handleSaveKey() {
    if (keyInput.trim()) {
      updateApiKey(keyInput.trim())
      alert('API key saved!')
    }
  }

  return (
    <aside className="h-screen w-64 fixed left-0 top-0 bg-slate-100 border-r border-slate-200/50 flex flex-col gap-2 p-4 z-40">
      <div className="mb-8 px-4 py-6">
        <h1 className="text-lg font-black text-indigo-700">InterviewPrep AI</h1>
        <p className="text-xs text-on-surface-variant tracking-wider font-medium opacity-70 uppercase">AI Interview Coach</p>
      </div>
      <nav className="flex-1 flex flex-col gap-2">
        {navItems.map(({ to, icon, label }) => (
          <NavLink
            key={to}
            to={to}
            end={to === '/'}
            className={({ isActive }) =>
              `flex items-center gap-3 px-4 py-3 rounded-lg cursor-pointer transition-all active:translate-x-1 duration-200 ${
                isActive
                  ? 'bg-white text-indigo-600 shadow-sm font-bold'
                  : 'text-slate-600 hover:text-indigo-500 hover:bg-slate-200/50'
              }`
            }
          >
            <span className="material-symbols-outlined">{icon}</span>
            <span className="text-sm font-sans tracking-wide">{label}</span>
          </NavLink>
        ))}
      </nav>
      <div className="mt-auto border-t border-outline-variant/10 pt-4">
        <div className="px-4 py-2 text-xs text-slate-400">
          <p>API Key:</p>
          <input
            type="password"
            placeholder="sk-or-..."
            value={keyInput}
            onChange={e => setKeyInput(e.target.value)}
            className="w-full mt-1 px-2 py-1.5 bg-white border border-slate-200 rounded text-xs text-slate-700 focus:outline-none focus:border-primary"
          />
          <button
            onClick={handleSaveKey}
            className="mt-2 w-full py-1.5 bg-primary text-on-primary rounded text-xs font-bold"
          >
            Save Key
          </button>
        </div>
      </div>
    </aside>
  )
}
```

- [ ] **Step 2: Create `src/components/TopBar.jsx`**

```jsx
export default function TopBar() {
  return (
    <header className="flex justify-between items-center px-6 w-full h-16 sticky top-0 z-50 bg-slate-50 border-b border-slate-200/50 shadow-sm font-sans antialiased text-sm">
      <span className="text-xl font-bold tracking-tight text-slate-900">InterviewPrep AI</span>
      <div className="flex items-center gap-4">
        <div className="w-8 h-8 rounded-full bg-primary-fixed flex items-center justify-center">
          <span className="material-symbols-outlined text-primary text-sm">person</span>
        </div>
      </div>
    </header>
  )
}
```

- [ ] **Step 3: Create `src/components/Layout.jsx`**

```jsx
import { Outlet } from 'react-router-dom'
import Sidebar from './Sidebar'
import TopBar from './TopBar'

export default function Layout() {
  return (
    <>
      <Sidebar />
      <main className="ml-64 min-h-screen">
        <TopBar />
        <Outlet />
      </main>
    </>
  )
}
```

- [ ] **Step 4: Commit**

```bash
git add frontend/src/components/
git commit -m "feat: add Sidebar, TopBar, Layout components"
```

---

### Task 5: Reusable Components (SkillTags, QuestionCard)

**Files:**
- Create: `frontend/src/components/SkillTags.jsx`
- Create: `frontend/src/components/QuestionCard.jsx`

- [ ] **Step 1: Create `src/components/SkillTags.jsx`**

```jsx
import { useState } from 'react'
import { useApp } from '../context/AppContext'

export default function SkillTags() {
  const { skills, addSkill, removeSkill } = useApp()
  const [input, setInput] = useState('')

  function handleAdd() {
    addSkill(input.trim())
    setInput('')
  }

  function handleKeyDown(e) {
    if (e.key === 'Enter') {
      e.preventDefault()
      handleAdd()
    }
  }

  return (
    <div className="space-y-4">
      <div className="space-y-2">
        <label className="block text-xs font-bold tracking-widest text-on-surface-variant uppercase">Key Skills</label>
        <div className="relative">
          <input
            value={input}
            onChange={e => setInput(e.target.value)}
            onKeyDown={handleKeyDown}
            className="w-full p-4 bg-surface-container-highest border-none rounded-sm focus:bg-surface-container-lowest focus:ring-0 focus:border-b-2 focus:border-primary transition-all text-on-surface placeholder:text-outline pr-12"
            placeholder="Add a skill and press Enter"
            type="text"
          />
          <button onClick={handleAdd} className="absolute right-4 top-1/2 -translate-y-1/2 text-primary">
            <span className="material-symbols-outlined">add</span>
          </button>
        </div>
      </div>
      <div className="flex flex-wrap gap-2">
        {skills.map((skill, i) => (
          <span key={i} className="px-4 py-1.5 bg-primary text-on-primary text-xs font-medium rounded-full flex items-center gap-2">
            {skill}
            <span className="material-symbols-outlined text-sm cursor-pointer" onClick={() => removeSkill(i)}>close</span>
          </span>
        ))}
      </div>
    </div>
  )
}
```

- [ ] **Step 2: Create `src/components/QuestionCard.jsx`**

```jsx
import { useState } from 'react'

export default function QuestionCard({ index, question }) {
  const [showAnswer, setShowAnswer] = useState(false)

  const typeBadgeClass =
    question.type === 'Technical' ? 'bg-primary-fixed text-primary' :
    question.type === 'Behavioral' ? 'bg-secondary-fixed text-secondary' :
    'bg-tertiary-fixed text-tertiary'

  return (
    <article className="bg-surface-container-lowest rounded-lg p-6 hover:shadow-xl transition-all duration-300 group">
      <div className="flex items-start gap-4 mb-4">
        <span className="text-primary-container font-black text-2xl opacity-40">
          {String(index + 1).padStart(2, '0')}
        </span>
        <div>
          <span className={`text-[10px] font-bold uppercase tracking-widest px-2 py-0.5 rounded-full ${typeBadgeClass}`}>
            {question.type}
          </span>
          <h3 className="text-lg font-bold text-on-surface leading-tight mt-2">{question.question}</h3>
        </div>
      </div>
      <div className="flex justify-end">
        <button
          onClick={() => setShowAnswer(!showAnswer)}
          className="flex items-center gap-2 text-primary text-xs font-bold uppercase tracking-wider py-2 px-4 rounded hover:bg-primary-fixed transition-colors"
        >
          <span>{showAnswer ? 'Hide Answer' : 'Show Answer'}</span>
          <span className="material-symbols-outlined text-sm">{showAnswer ? 'expand_less' : 'expand_more'}</span>
        </button>
      </div>
      {showAnswer && (
        <div className="mt-4 p-5 bg-surface-container-low rounded border-l-4 border-primary/20">
          <h4 className="text-[10px] font-black text-on-surface-variant uppercase tracking-widest mb-3">Suggested Answer</h4>
          <p className="text-on-surface text-sm leading-relaxed">{question.suggested_answer || 'No answer provided.'}</p>
        </div>
      )}
    </article>
  )
}
```

- [ ] **Step 3: Commit**

```bash
git add frontend/src/components/SkillTags.jsx frontend/src/components/QuestionCard.jsx
git commit -m "feat: add SkillTags and QuestionCard components"
```

---

### Task 6: Dashboard Page

**Files:**
- Create: `frontend/src/pages/Dashboard.jsx`

- [ ] **Step 1: Create `src/pages/Dashboard.jsx`**

```jsx
import { useEffect, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { fetchStats, fetchHistory } from '../api'

export default function Dashboard() {
  const navigate = useNavigate()
  const [stats, setStats] = useState({ questions_generated: 0, mock_sessions: 0, total_sessions: 0 })
  const [sessions, setSessions] = useState([])

  useEffect(() => {
    fetchStats().then(setStats)
    fetchHistory().then(data => {
      if (data.sessions) setSessions(data.sessions)
    })
  }, [])

  return (
    <section className="p-12 max-w-7xl mx-auto">
      <div className="flex justify-between items-end mb-12">
        <div>
          <h2 className="text-4xl font-extrabold tracking-tight text-on-surface mb-2">Welcome back!</h2>
          <p className="text-on-surface-variant font-medium opacity-80">Ready for your next breakthrough? Let's prepare.</p>
        </div>
        <button
          onClick={() => navigate('/profile')}
          className="primary-gradient text-on-primary px-8 py-3 rounded-lg font-bold shadow-lg hover:shadow-indigo-500/20 active:scale-95 transition-all duration-200 flex items-center gap-2"
        >
          <span className="material-symbols-outlined text-sm">add_circle</span>
          Start New Session
        </button>
      </div>

      {/* Stats */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-8 mb-12">
        <StatCard icon="psychology" label="Questions Generated" value={stats.questions_generated} />
        <StatCard icon="model_training" label="Mock Sessions" value={stats.mock_sessions} />
        <StatCard icon="bolt" label="Total Sessions" value={stats.total_sessions} />
      </div>

      {/* Recent Sessions */}
      <div className="bg-surface-container-lowest rounded-xl p-8 shadow-[0_8px_40px_-12px_rgba(25,28,30,0.06)]">
        <h3 className="text-xl font-bold text-on-surface mb-6">Recent Sessions</h3>
        <div className="space-y-2">
          {sessions.length === 0 ? (
            <p className="text-on-surface-variant text-sm">No sessions yet. Start by setting up your profile!</p>
          ) : (
            sessions.map((s, i) => (
              <div key={i} className="flex items-center justify-between p-4 rounded-lg hover:bg-surface-container-low transition-colors cursor-pointer">
                <div className="flex items-center gap-4">
                  <div className="w-12 h-12 rounded-lg bg-surface-container-high flex items-center justify-center">
                    <span className="material-symbols-outlined text-on-surface-variant">work</span>
                  </div>
                  <div>
                    <h4 className="font-bold text-on-surface">{s.role}</h4>
                    <p className="text-sm text-on-surface-variant">Session {i + 1}</p>
                  </div>
                </div>
                <span className="text-xs font-bold text-indigo-600 px-3 py-1 bg-primary-fixed rounded-full">
                  {s.question_count} Questions
                </span>
              </div>
            ))
          )}
        </div>
      </div>
    </section>
  )
}

function StatCard({ icon, label, value }) {
  return (
    <div className="bg-surface-container-lowest p-8 rounded-xl shadow-[0_8px_40px_-12px_rgba(25,28,30,0.06)] hover:translate-y-[-4px] transition-all duration-300">
      <div className="flex items-center justify-between mb-4">
        <span className="material-symbols-outlined text-primary p-2 bg-primary-fixed rounded-lg">{icon}</span>
      </div>
      <p className="text-on-surface-variant text-sm font-semibold tracking-wider uppercase mb-1">{label}</p>
      <h3 className="text-3xl font-black text-on-surface tracking-tighter">{value}</h3>
    </div>
  )
}
```

- [ ] **Step 2: Commit**

```bash
git add frontend/src/pages/Dashboard.jsx
git commit -m "feat: add Dashboard page"
```

---

### Task 7: Profile Page

**Files:**
- Create: `frontend/src/pages/Profile.jsx`

- [ ] **Step 1: Create `src/pages/Profile.jsx`**

```jsx
import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { useApp } from '../context/AppContext'
import { generateQuestions as apiGenerateQuestions, fetchPreparationTips } from '../api'
import SkillTags from '../components/SkillTags'

export default function Profile() {
  const navigate = useNavigate()
  const {
    resumeText, setResumeText,
    targetRole, setTargetRole,
    experienceLevel, setExperienceLevel,
    skills,
    setQuestions,
    tips, setTips,
  } = useApp()
  const [loading, setLoading] = useState(false)

  async function handleGenerate() {
    setLoading(true)
    try {
      const data = await apiGenerateQuestions({
        resumeText,
        targetRole: targetRole || 'Software Engineer',
        experienceLevel,
        skills,
      })
      setQuestions(data.questions)
      navigate('/questions')

      // Load tips in background
      fetchPreparationTips({
        targetRole: targetRole || 'Software Engineer',
        skills,
        experienceLevel,
      }).then(data => setTips(data.tips || []))
    } catch (e) {
      alert('Error: ' + e.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <section className="p-8 max-w-7xl mx-auto">
      <div className="flex flex-col md:flex-row gap-8">
        {/* Left: Form */}
        <div className="w-full md:w-3/5 space-y-8">
          <div>
            <h2 className="text-3xl font-extrabold tracking-tight text-on-surface">Your Profile</h2>
            <p className="text-on-surface-variant text-base mt-1">Enter your details to get tailored interview questions.</p>
          </div>
          <div className="bg-surface-container-lowest p-8 rounded-xl shadow-[0_8px_40px_rgba(25,28,30,0.04)] space-y-8">
            <div className="space-y-2">
              <label className="block text-xs font-bold tracking-widest text-on-surface-variant uppercase">Background & Experience</label>
              <textarea
                value={resumeText}
                onChange={e => setResumeText(e.target.value)}
                className="w-full p-4 bg-surface-container-highest border-none rounded-sm focus:bg-surface-container-lowest focus:ring-0 focus:border-b-2 focus:border-primary transition-all text-on-surface placeholder:text-outline resize-none"
                placeholder="Paste your resume or describe your professional background..."
                rows={8}
              />
            </div>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div className="space-y-2">
                <label className="block text-xs font-bold tracking-widest text-on-surface-variant uppercase">Target Job Role</label>
                <input
                  value={targetRole}
                  onChange={e => setTargetRole(e.target.value)}
                  className="w-full p-4 bg-surface-container-highest border-none rounded-sm focus:bg-surface-container-lowest focus:ring-0 focus:border-b-2 focus:border-primary transition-all text-on-surface placeholder:text-outline"
                  placeholder="e.g. Software Engineer"
                  type="text"
                />
              </div>
              <div className="space-y-2">
                <label className="block text-xs font-bold tracking-widest text-on-surface-variant uppercase">Experience Level</label>
                <select
                  value={experienceLevel}
                  onChange={e => setExperienceLevel(e.target.value)}
                  className="w-full p-4 bg-surface-container-highest border-none rounded-sm focus:bg-surface-container-lowest focus:ring-0 focus:border-b-2 focus:border-primary transition-all text-on-surface appearance-none cursor-pointer"
                >
                  <option>Fresher</option>
                  <option>1-3 years</option>
                  <option>3-5 years</option>
                  <option>5+ years</option>
                </select>
              </div>
            </div>
            <SkillTags />
            <div className="pt-4">
              <button
                onClick={handleGenerate}
                disabled={loading}
                className="w-full py-4 bg-gradient-to-br from-primary to-primary-container text-on-primary font-bold rounded-lg shadow-lg hover:opacity-90 transition-all active:scale-[0.98] duration-150 disabled:opacity-50"
              >
                {loading ? <><span className="spinner" /> Generating...</> : 'Generate Questions'}
              </button>
            </div>
          </div>
        </div>

        {/* Right: Tips */}
        <aside className="w-full md:w-2/5 space-y-6">
          <div className="bg-surface-container-low p-8 rounded-xl space-y-6">
            <div className="flex items-center gap-3 text-primary">
              <span className="material-symbols-outlined">lightbulb</span>
              <h3 className="font-bold text-lg">AI Preparation Tips</h3>
            </div>
            <div className="space-y-3">
              {tips.length === 0 ? (
                <div className="p-4 bg-surface-container-lowest rounded-lg border-l-4 border-primary">
                  <p className="text-sm leading-relaxed italic text-on-surface-variant">
                    "Fill in your profile and click Generate to get personalized preparation tips!"
                  </p>
                </div>
              ) : (
                tips.map((tip, i) => (
                  <div key={i} className="p-4 bg-surface-container-lowest rounded-lg border-l-4 border-primary">
                    <p className="text-sm leading-relaxed text-on-surface-variant">{tip}</p>
                  </div>
                ))
              )}
            </div>
          </div>
          <div className="grid grid-cols-2 gap-4">
            <div className="bg-primary-fixed p-4 rounded-xl flex flex-col justify-between aspect-square">
              <span className="material-symbols-outlined text-on-primary-fixed-variant">psychology</span>
              <p className="text-xs font-bold text-on-primary-fixed-variant">AI-Driven Insights</p>
            </div>
            <div className="bg-surface-container-low p-4 rounded-xl flex flex-col justify-between aspect-square">
              <span className="material-symbols-outlined text-secondary">shield</span>
              <p className="text-xs font-bold text-on-secondary-container">Private & Secure</p>
            </div>
          </div>
        </aside>
      </div>
    </section>
  )
}
```

- [ ] **Step 2: Commit**

```bash
git add frontend/src/pages/Profile.jsx
git commit -m "feat: add Profile page with form and tips"
```

---

### Task 8: Questions Page

**Files:**
- Create: `frontend/src/pages/Questions.jsx`

- [ ] **Step 1: Create `src/pages/Questions.jsx`**

```jsx
import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { useApp } from '../context/AppContext'
import QuestionCard from '../components/QuestionCard'

const TABS = ['all', 'Technical', 'Behavioral', 'Situational']

export default function Questions() {
  const navigate = useNavigate()
  const { questions, targetRole, mockHistory, setMockHistory } = useApp()
  const [filter, setFilter] = useState('all')

  const filtered = filter === 'all' ? questions : questions.filter(q => q.type === filter)

  function handleStartMock() {
    if (questions.length) {
      const q = questions[0]
      setMockHistory([{ role: 'interviewer', content: q.question }])
    }
    navigate('/mock')
  }

  return (
    <section className="px-8 py-12 max-w-5xl mx-auto">
      <div className="mb-12">
        <span className="text-primary font-bold tracking-[0.2em] text-[10px] uppercase mb-2 block">Question Generator</span>
        <h1 className="text-4xl font-extrabold text-on-surface tracking-tight mb-8">Interview Questions</h1>
        <div className="flex gap-3 overflow-x-auto pb-2">
          {TABS.map(tab => (
            <button
              key={tab}
              onClick={() => setFilter(tab)}
              className={`px-6 py-2.5 rounded-full text-sm font-semibold transition-all ${
                filter === tab
                  ? 'bg-primary text-on-primary shadow-md'
                  : 'bg-surface-container-high text-on-surface-variant hover:bg-surface-container-highest'
              }`}
            >
              {tab === 'all' ? 'All' : tab}
            </button>
          ))}
        </div>
      </div>

      <div className="space-y-6 mb-20">
        {filtered.length === 0 ? (
          <p className="text-on-surface-variant text-sm">
            {questions.length === 0 ? 'No questions yet. Go to Profile and generate some!' : 'No questions in this category.'}
          </p>
        ) : (
          filtered.map((q, i) => <QuestionCard key={i} index={i} question={q} />)
        )}
      </div>

      {/* Bottom Action Bar */}
      <div className="sticky bottom-8 left-0 right-0 flex justify-center pointer-events-none">
        <div className="flex items-center gap-4 p-4 glass-overlay rounded-xl shadow-2xl border border-white/50 pointer-events-auto">
          <button
            onClick={() => navigate('/profile')}
            className="flex items-center gap-2 px-6 py-3 bg-primary-fixed text-on-primary-fixed-variant rounded-lg font-bold text-sm transition-all hover:bg-secondary-container active:scale-95"
          >
            <span className="material-symbols-outlined text-lg">refresh</span>
            Regenerate
          </button>
          <button
            onClick={handleStartMock}
            className="flex items-center gap-2 px-8 py-3 bg-gradient-to-br from-primary to-primary-container text-on-primary rounded-lg font-bold text-sm shadow-lg shadow-primary/30 transition-all hover:shadow-xl hover:-translate-y-0.5 active:scale-95"
          >
            <span className="material-symbols-outlined text-lg" style={{ fontVariationSettings: "'FILL' 1" }}>play_arrow</span>
            Start Mock Interview
          </button>
        </div>
      </div>
    </section>
  )
}
```

- [ ] **Step 2: Commit**

```bash
git add frontend/src/pages/Questions.jsx
git commit -m "feat: add Questions page with filter tabs"
```

---

### Task 9: Mock Interview Page

**Files:**
- Create: `frontend/src/pages/MockInterview.jsx`

- [ ] **Step 1: Create `src/pages/MockInterview.jsx`**

```jsx
import { useState, useRef, useEffect } from 'react'
import { useApp } from '../context/AppContext'
import { fetchMockResponse } from '../api'

function formatText(text) {
  return text
    .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
    .replace(/\n/g, '<br>')
}

function ChatBubble({ sender, text, time }) {
  if (sender === 'ai') {
    return (
      <div className="flex gap-4 max-w-2xl">
        <div className="w-10 h-10 rounded-full bg-surface-container-high flex-shrink-0 flex items-center justify-center">
          <span className="material-symbols-outlined text-indigo-600">smart_toy</span>
        </div>
        <div className="flex flex-col gap-2">
          <div
            className="bg-surface-container-low p-5 rounded-tr-xl rounded-bl-xl rounded-br-xl text-on-surface leading-relaxed"
            dangerouslySetInnerHTML={{ __html: formatText(text) }}
          />
          <span className="text-[10px] text-slate-400 font-bold uppercase tracking-widest px-1">Interviewer {time && `\u2022 ${time}`}</span>
        </div>
      </div>
    )
  }

  return (
    <div className="flex flex-row-reverse gap-4 max-w-2xl ml-auto">
      <div className="w-10 h-10 rounded-full bg-primary-fixed flex-shrink-0 flex items-center justify-center">
        <span className="material-symbols-outlined text-primary">person</span>
      </div>
      <div className="flex flex-col items-end gap-2">
        <div
          className="bg-primary text-on-primary p-5 rounded-tl-xl rounded-bl-xl rounded-br-xl leading-relaxed shadow-lg shadow-indigo-100"
          dangerouslySetInnerHTML={{ __html: formatText(text) }}
        />
        <span className="text-[10px] text-slate-400 font-bold uppercase tracking-widest px-1">You {time && `\u2022 ${time}`}</span>
      </div>
    </div>
  )
}

export default function MockInterview() {
  const {
    targetRole, questions,
    mockHistory, setMockHistory,
    mockMessageCount, setMockMessageCount,
  } = useApp()

  const [messages, setMessages] = useState([])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)
  const [score, setScore] = useState('—')
  const [coaching, setCoaching] = useState({ title: 'Tips will appear here', body: 'As you answer questions, the AI will provide real-time coaching feedback.' })
  const feedRef = useRef(null)

  const role = targetRole || 'Software Engineer'

  // Initialize with first question from mockHistory (set by Questions page)
  useEffect(() => {
    const initial = [{ sender: 'ai', text: "Hello! I'll be your interviewer today. Set up your profile first, then come back here to start a mock interview. Or just type a message to begin!" }]
    if (mockHistory.length > 0 && messages.length === 0) {
      const q = mockHistory[0]
      initial.push({
        sender: 'ai',
        text: `Great, let's begin your mock interview for the "${role}" role.\n\n**${q.content}**`,
        time: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
      })
    }
    setMessages(initial)
  }, []) // eslint-disable-line react-hooks/exhaustive-deps

  useEffect(() => {
    if (feedRef.current) feedRef.current.scrollTop = feedRef.current.scrollHeight
  }, [messages, loading])

  async function handleSend() {
    const text = input.trim()
    if (!text || loading) return
    setInput('')

    const time = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
    setMessages(prev => [...prev, { sender: 'user', text, time }])
    setMockMessageCount(prev => prev + 1)
    setLoading(true)

    const contextSummary = mockHistory.slice(-6).map(m => `${m.role}: ${m.content}`).join('\n')

    try {
      const data = await fetchMockResponse({
        targetRole: role,
        question: mockHistory.length ? mockHistory[mockHistory.length - 1].content : '',
        userAnswer: text,
        context: contextSummary,
      })

      setScore(data.score || '—')
      setCoaching({ title: data.score || '—', body: data.feedback })

      const replyTime = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
      const reply = `${data.feedback}\n\n**${data.next_question}**`
      setMessages(prev => [...prev, { sender: 'ai', text: reply, time: replyTime }])

      setMockHistory(prev => [
        ...prev,
        { role: 'candidate', content: text },
        { role: 'interviewer', content: data.next_question },
      ])
    } catch (e) {
      const errTime = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
      setMessages(prev => [...prev, { sender: 'ai', text: 'Sorry, there was an error: ' + e.message, time: errTime }])
    } finally {
      setLoading(false)
    }
  }

  function handleKeyDown(e) {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      handleSend()
    }
  }

  return (
    <section className="flex flex-col lg:flex-row" style={{ height: 'calc(100vh - 4rem)' }}>
      {/* Left: Chat */}
      <div className="flex-1 bg-surface-container-lowest flex flex-col relative">
        <div ref={feedRef} className="flex-1 overflow-y-auto p-6 md:p-12 space-y-8 no-scrollbar">
          {messages.map((msg, i) => (
            <ChatBubble key={i} sender={msg.sender} text={msg.text} time={msg.time} />
          ))}
          {loading && (
            <div className="flex gap-4 max-w-2xl">
              <div className="w-10 h-10 rounded-full bg-surface-container-high flex-shrink-0 flex items-center justify-center">
                <span className="material-symbols-outlined text-indigo-600">smart_toy</span>
              </div>
              <div className="bg-surface-container-low p-5 rounded-tr-xl rounded-bl-xl rounded-br-xl">
                <span className="spinner" />
              </div>
            </div>
          )}
        </div>
        {/* Input */}
        <div className="p-6 bg-surface-container-lowest border-t border-slate-100">
          <div className="max-w-3xl mx-auto flex items-end gap-4 bg-surface-container-highest p-2 rounded-xl focus-within:bg-white focus-within:shadow-xl transition-all duration-300">
            <textarea
              value={input}
              onChange={e => setInput(e.target.value)}
              onKeyDown={handleKeyDown}
              className="flex-1 bg-transparent border-none focus:ring-0 text-on-surface min-h-[60px] max-h-40 py-3 px-4 resize-none placeholder-slate-400"
              placeholder="Type your response here..."
              rows={1}
            />
            <div className="flex items-center gap-2 p-2">
              <button
                onClick={handleSend}
                className="bg-primary text-on-primary p-3 rounded-lg flex items-center justify-center transition-transform active:scale-90 shadow-md"
              >
                <span className="material-symbols-outlined">send</span>
              </button>
            </div>
          </div>
        </div>
      </div>

      {/* Right: Live Coaching */}
      <aside className="w-full lg:w-[400px] bg-surface-container-low p-6 flex flex-col gap-8 overflow-y-auto no-scrollbar border-l border-slate-200/30">
        <div className="space-y-4">
          <h3 className="text-[10px] font-bold uppercase tracking-[0.2em] text-on-surface-variant">Live Coaching</h3>
          <div className="bg-surface-container-lowest p-6 rounded-xl shadow-sm space-y-4 relative overflow-hidden">
            <div className="absolute top-0 right-0 w-1 h-full bg-primary" />
            <div className="flex items-start gap-3">
              <span className="material-symbols-outlined text-primary">lightbulb</span>
              <div className="space-y-1">
                <p className="text-sm font-bold text-on-surface">{coaching.title}</p>
                <p className="text-xs text-on-surface-variant leading-relaxed">{coaching.body}</p>
              </div>
            </div>
          </div>
        </div>
        <div className="space-y-4">
          <h3 className="text-[10px] font-bold uppercase tracking-[0.2em] text-on-surface-variant">Last Score</h3>
          <div className="grid grid-cols-2 gap-4">
            <div className="bg-surface-container-lowest p-4 rounded-xl shadow-sm flex flex-col gap-2">
              <span className="text-[10px] font-bold text-on-surface-variant">RATING</span>
              <div className="text-xl font-black text-indigo-600 tracking-tighter">{score}</div>
            </div>
            <div className="bg-surface-container-lowest p-4 rounded-xl shadow-sm flex flex-col gap-2">
              <span className="text-[10px] font-bold text-on-surface-variant">MESSAGES</span>
              <div className="text-xl font-black text-indigo-600 tracking-tighter">{mockMessageCount}</div>
            </div>
          </div>
        </div>
        <div className="mt-auto p-4 bg-primary-fixed rounded-xl border border-primary/10">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 rounded bg-white flex items-center justify-center shadow-sm">
              <span className="material-symbols-outlined text-primary">business_center</span>
            </div>
            <div>
              <p className="text-[10px] font-bold text-on-primary-fixed-variant uppercase tracking-tighter">Targeting</p>
              <p className="text-sm font-bold text-on-primary-fixed">{role}</p>
            </div>
          </div>
        </div>
      </aside>
    </section>
  )
}
```

- [ ] **Step 2: Commit**

```bash
git add frontend/src/pages/MockInterview.jsx
git commit -m "feat: add MockInterview page with chat and coaching"
```

---

### Task 10: Wire Up Router and main.jsx

**Files:**
- Modify: `frontend/src/main.jsx`

- [ ] **Step 1: Update `src/main.jsx` with router and context**

```jsx
import React from 'react'
import ReactDOM from 'react-dom/client'
import { BrowserRouter, Routes, Route } from 'react-router-dom'
import { AppProvider } from './context/AppContext'
import Layout from './components/Layout'
import Dashboard from './pages/Dashboard'
import Profile from './pages/Profile'
import Questions from './pages/Questions'
import MockInterview from './pages/MockInterview'
import './index.css'

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <BrowserRouter>
      <AppProvider>
        <Routes>
          <Route element={<Layout />}>
            <Route path="/" element={<Dashboard />} />
            <Route path="/profile" element={<Profile />} />
            <Route path="/questions" element={<Questions />} />
            <Route path="/mock" element={<MockInterview />} />
          </Route>
        </Routes>
      </AppProvider>
    </BrowserRouter>
  </React.StrictMode>
)
```

- [ ] **Step 2: Commit**

```bash
git add frontend/src/main.jsx
git commit -m "feat: wire up React Router with all pages"
```

---

### Task 11: Update Backend to Serve React Build

**Files:**
- Modify: `backend/main.py`

- [ ] **Step 1: Update `backend/main.py` to serve Vite build output**

Replace the existing frontend serving code at the bottom of `main.py`:

```python
# Serve frontend (Vite build output)
FRONTEND_DIST = os.path.join(os.path.dirname(__file__), "..", "frontend", "dist")

if os.path.isdir(FRONTEND_DIST):
    app.mount("/assets", StaticFiles(directory=os.path.join(FRONTEND_DIST, "assets")), name="assets")

    @app.get("/{full_path:path}")
    async def serve_spa(full_path: str):
        """Serve index.html for all non-API routes (SPA fallback)."""
        return FileResponse(os.path.join(FRONTEND_DIST, "index.html"))
```

This replaces the old `serve_index` route and the old `FRONTEND_DIR` variable.

- [ ] **Step 2: Commit**

```bash
git add backend/main.py
git commit -m "feat: update backend to serve Vite build output with SPA fallback"
```

---

### Task 12: Final Verification

- [ ] **Step 1: Install dependencies and build**

```bash
cd frontend && npm install && npm run build
```

Expected: `frontend/dist/` directory created with `index.html` and `assets/` folder.

- [ ] **Step 2: Test dev mode**

Start backend: `cd backend && python -m uvicorn main:app --reload --port 8000`
Start frontend: `cd frontend && npm run dev`

Verify all 4 pages work:
1. Dashboard loads stats
2. Profile form accepts input, skills add/remove work
3. Generate Questions calls API and navigates to Questions page
4. Questions page shows filter tabs, toggle answers work
5. Start Mock Interview navigates to chat, send message gets AI response

- [ ] **Step 3: Final commit**

```bash
git add -A
git commit -m "feat: complete React conversion of InterviewPrep AI frontend"
```

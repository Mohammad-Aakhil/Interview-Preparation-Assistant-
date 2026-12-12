const API_BASE = ''

// --- Auth token ---
function getToken() {
  return localStorage.getItem('auth_token') || ''
}

function setToken(token) {
  localStorage.setItem('auth_token', token)
}

function clearToken() {
  localStorage.removeItem('auth_token')
}

// --- OpenRouter API key ---
function getApiKey() {
  return localStorage.getItem('openrouter_key') || ''
}

function setApiKey(key) {
  localStorage.setItem('openrouter_key', key)
}

// --- Auth headers helper ---
function authHeaders() {
  const headers = { 'Content-Type': 'application/json' }
  const token = getToken()
  if (token) headers['Authorization'] = `Bearer ${token}`
  const apiKey = getApiKey()
  if (apiKey) headers['X-API-Key'] = apiKey
  return headers
}

// --- Auth endpoints ---
async function registerUser({ email, password }) {
  const resp = await fetch(`${API_BASE}/api/register`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ email, password }),
  })
  if (!resp.ok) {
    const err = await resp.json().catch(() => ({ detail: 'Registration failed' }))
    throw new Error(err.detail || 'Registration failed')
  }
  return resp.json()
}

async function loginUser({ email, password }) {
  const resp = await fetch(`${API_BASE}/api/login`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ email, password }),
  })
  if (!resp.ok) {
    const err = await resp.json().catch(() => ({ detail: 'Login failed' }))
    throw new Error(err.detail || 'Login failed')
  }
  const data = await resp.json()
  setToken(data.access_token)
  return data
}

function logout() {
  clearToken()
}

// --- Protected endpoints ---
async function generateQuestions({ resumeText, targetRole, experienceLevel, skills, count = 9 }) {
  const resp = await fetch(`${API_BASE}/api/generate-questions`, {
    method: 'POST',
    headers: authHeaders(),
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

async function fetchMockResponse({ targetRole, sessionId, question, userAnswer, context }) {
  const resp = await fetch(`${API_BASE}/api/mock-interview`, {
    method: 'POST',
    headers: authHeaders(),
    body: JSON.stringify({
      target_role: targetRole,
      session_id: sessionId || null,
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
    headers: authHeaders(),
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
  const resp = await fetch(`${API_BASE}/api/stats`, { headers: authHeaders() })
  if (!resp.ok) return { questions_generated: 0, mock_sessions: 0, total_sessions: 0 }
  return resp.json()
}

async function fetchHistory() {
  const resp = await fetch(`${API_BASE}/api/history`, { headers: authHeaders() })
  if (!resp.ok) return { sessions: [] }
  return resp.json()
}

async function fetchSessionDetail(sessionId) {
  const resp = await fetch(`${API_BASE}/api/sessions/${sessionId}`, { headers: authHeaders() })
  if (!resp.ok) throw new Error('Session not found')
  return resp.json()
}

export {
  getToken, setToken, clearToken,
  getApiKey, setApiKey,
  registerUser, loginUser, logout,
  generateQuestions, fetchMockResponse, fetchPreparationTips,
  fetchStats, fetchHistory, fetchSessionDetail,
}

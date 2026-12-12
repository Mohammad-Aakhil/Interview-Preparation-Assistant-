import { createContext, useContext, useState } from 'react'
import { getApiKey, setApiKey as saveApiKey, getToken, logout as apiLogout } from '../api'

const AppContext = createContext(null)

export function AppProvider({ children }) {
  const [apiKey, setApiKeyState] = useState(() => getApiKey())
  const [isLoggedIn, setIsLoggedIn] = useState(() => !!getToken())
  const [skills, setSkills] = useState([])
  const [questions, setQuestions] = useState([])
  const [currentSessionId, setCurrentSessionId] = useState(null)
  const [resumeText, setResumeText] = useState('')
  const [targetRole, setTargetRole] = useState('')
  const [experienceLevel, setExperienceLevel] = useState('Fresher')
  const [tips, setTips] = useState([])
  const [mockHistory, setMockHistory] = useState([])
  const [mockSessionId, setMockSessionId] = useState(null)
  const [mockMessageCount, setMockMessageCount] = useState(0)

  function updateApiKey(key) {
    saveApiKey(key)
    setApiKeyState(key)
  }

  function onLogin() {
    setIsLoggedIn(true)
  }

  function onLogout() {
    apiLogout()
    setIsLoggedIn(false)
    setQuestions([])
    setTips([])
    setMockHistory([])
    setMockSessionId(null)
    setCurrentSessionId(null)
    setMockMessageCount(0)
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
    setMockSessionId(null)
    setMockMessageCount(0)
  }

  const value = {
    apiKey, updateApiKey,
    isLoggedIn, onLogin, onLogout,
    skills, addSkill, removeSkill, setSkills,
    questions, setQuestions,
    currentSessionId, setCurrentSessionId,
    resumeText, setResumeText,
    targetRole, setTargetRole,
    experienceLevel, setExperienceLevel,
    tips, setTips,
    mockHistory, setMockHistory,
    mockSessionId, setMockSessionId,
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

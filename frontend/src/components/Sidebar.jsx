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
  const { apiKey, updateApiKey, onLogout } = useApp()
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
          <button
            onClick={onLogout}
            className="mt-2 w-full py-1.5 bg-error text-on-error rounded text-xs font-bold"
          >
            Sign Out
          </button>
        </div>
      </div>
    </aside>
  )
}

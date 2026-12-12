import { useState } from 'react'
import { useApp } from '../context/AppContext'
import { registerUser, loginUser } from '../api'

export default function Login() {
  const { onLogin } = useApp()
  const [isRegister, setIsRegister] = useState(false)
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)

  async function handleSubmit(e) {
    e.preventDefault()
    setError('')
    setLoading(true)
    try {
      if (isRegister) {
        await registerUser({ email, password })
        await loginUser({ email, password })
      } else {
        await loginUser({ email, password })
      }
      onLogin()
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-surface flex items-center justify-center p-4">
      <div className="w-full max-w-md">
        <div className="text-center mb-8">
          <h1 className="text-2xl font-black text-indigo-700">InterviewPrep AI</h1>
          <p className="text-sm text-on-surface-variant mt-1">AI Interview Coach</p>
        </div>
        <div className="bg-surface-container-lowest p-8 rounded-xl shadow-[0_8px_40px_rgba(25,28,30,0.06)]">
          <h2 className="text-xl font-bold text-on-surface mb-6">
            {isRegister ? 'Create Account' : 'Sign In'}
          </h2>
          {error && (
            <div className="mb-4 p-3 bg-error-container text-on-error-container rounded-lg text-sm">
              {error}
            </div>
          )}
          <form onSubmit={handleSubmit} className="space-y-4">
            <div className="space-y-2">
              <label className="block text-xs font-bold tracking-widest text-on-surface-variant uppercase">Email</label>
              <input
                type="email"
                value={email}
                onChange={e => setEmail(e.target.value)}
                required
                className="w-full p-4 bg-surface-container-highest border-none rounded-sm focus:bg-surface-container-lowest focus:ring-0 focus:border-b-2 focus:border-primary transition-all text-on-surface placeholder:text-outline"
                placeholder="you@example.com"
              />
            </div>
            <div className="space-y-2">
              <label className="block text-xs font-bold tracking-widest text-on-surface-variant uppercase">Password</label>
              <input
                type="password"
                value={password}
                onChange={e => setPassword(e.target.value)}
                required
                minLength={6}
                className="w-full p-4 bg-surface-container-highest border-none rounded-sm focus:bg-surface-container-lowest focus:ring-0 focus:border-b-2 focus:border-primary transition-all text-on-surface placeholder:text-outline"
                placeholder="Min 6 characters"
              />
            </div>
            <button
              type="submit"
              disabled={loading}
              className="w-full py-4 bg-gradient-to-br from-primary to-primary-container text-on-primary font-bold rounded-lg shadow-lg hover:opacity-90 transition-all active:scale-[0.98] duration-150 disabled:opacity-50"
            >
              {loading ? <><span className="spinner" /> Please wait...</> : isRegister ? 'Create Account' : 'Sign In'}
            </button>
          </form>
          <p className="mt-6 text-center text-sm text-on-surface-variant">
            {isRegister ? 'Already have an account?' : "Don't have an account?"}{' '}
            <button
              onClick={() => { setIsRegister(!isRegister); setError('') }}
              className="text-primary font-bold hover:underline"
            >
              {isRegister ? 'Sign In' : 'Create Account'}
            </button>
          </p>
        </div>
      </div>
    </div>
  )
}

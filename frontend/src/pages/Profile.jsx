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
    setCurrentSessionId,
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
      setCurrentSessionId(data.session_id)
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

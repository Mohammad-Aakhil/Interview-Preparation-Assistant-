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

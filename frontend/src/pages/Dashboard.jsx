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
            sessions.map((s) => (
              <div key={s.id} className="flex items-center justify-between p-4 rounded-lg hover:bg-surface-container-low transition-colors cursor-pointer">
                <div className="flex items-center gap-4">
                  <div className="w-12 h-12 rounded-lg bg-surface-container-high flex items-center justify-center">
                    <span className="material-symbols-outlined text-on-surface-variant">
                      {s.session_type === 'mock' ? 'video_chat' : 'quiz'}
                    </span>
                  </div>
                  <div>
                    <h4 className="font-bold text-on-surface">{s.target_role}</h4>
                    <p className="text-sm text-on-surface-variant capitalize">{s.session_type} session</p>
                  </div>
                </div>
                <span className="text-xs font-bold text-indigo-600 px-3 py-1 bg-primary-fixed rounded-full">
                  {s.session_type === 'mock' ? `${s.message_count} Messages` : `${s.question_count} Questions`}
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

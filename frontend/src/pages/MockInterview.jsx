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
    mockSessionId, setMockSessionId,
    mockMessageCount, setMockMessageCount,
  } = useApp()

  const [messages, setMessages] = useState([])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)
  const [score, setScore] = useState('\u2014')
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
        sessionId: mockSessionId,
        question: mockHistory.length ? mockHistory[mockHistory.length - 1].content : '',
        userAnswer: text,
        context: contextSummary,
      })

      // Track session_id from backend
      if (data.session_id && !mockSessionId) {
        setMockSessionId(data.session_id)
      }

      setScore(data.score || '\u2014')
      setCoaching({ title: data.score || '\u2014', body: data.feedback })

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

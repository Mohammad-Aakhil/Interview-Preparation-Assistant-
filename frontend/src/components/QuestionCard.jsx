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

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

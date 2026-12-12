export default function TopBar() {
  return (
    <header className="flex justify-between items-center px-6 w-full h-16 sticky top-0 z-50 bg-slate-50 border-b border-slate-200/50 shadow-sm font-sans antialiased text-sm">
      <span className="text-xl font-bold tracking-tight text-slate-900">InterviewPrep AI</span>
      <div className="flex items-center gap-4">
        <div className="w-8 h-8 rounded-full bg-primary-fixed flex items-center justify-center">
          <span className="material-symbols-outlined text-primary text-sm">person</span>
        </div>
      </div>
    </header>
  )
}

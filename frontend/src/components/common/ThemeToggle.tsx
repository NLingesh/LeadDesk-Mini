import { Moon, Sun } from 'lucide-react'
import { useEffect, useState } from 'react'
export function ThemeToggle() { const [dark, setDark] = useState(() => localStorage.getItem('theme') === 'dark'); useEffect(() => { document.documentElement.classList.toggle('dark', dark); localStorage.setItem('theme', dark ? 'dark' : 'light') }, [dark]); return <button onClick={() => setDark(!dark)} className="rounded-xl p-2 text-slate-600 hover:bg-slate-100 dark:text-slate-300 dark:hover:bg-white/10" aria-label="Toggle theme">{dark ? <Sun size={18}/> : <Moon size={18}/>}</button> }

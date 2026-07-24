import { createContext, useContext, useMemo, useState, type ReactNode } from 'react'
import { login as signIn } from '../services/authService'

type AuthContextValue = { isAuthenticated: boolean; login: (email: string, password: string) => Promise<void>; logout: () => void }
const AuthContext = createContext<AuthContextValue | null>(null)
export function AuthProvider({ children }: { children: ReactNode }) {
  const [isAuthenticated, setAuthenticated] = useState(() => Boolean(localStorage.getItem('leaddesk_token')))
  const value = useMemo(() => ({ isAuthenticated, login: async (email: string, password: string) => { const { access_token } = await signIn(email, password); localStorage.setItem('leaddesk_token', access_token); setAuthenticated(true) }, logout: () => { localStorage.removeItem('leaddesk_token'); setAuthenticated(false) } }), [isAuthenticated])
  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>
}
export const useAuth = () => { const context = useContext(AuthContext); if (!context) throw new Error('useAuth must be used within AuthProvider'); return context }

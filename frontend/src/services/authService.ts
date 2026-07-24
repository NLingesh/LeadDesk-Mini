import api from './api'
export const login = (email: string, password: string) => api.post<{ access_token: string }>('/api/login', { email, password }).then(r => r.data)

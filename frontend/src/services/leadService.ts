import api from './api'
import type { Lead, LeadInput, LeadList, LeadStatus } from '../types'

export const createLead = (data: LeadInput) => api.post<Lead>('/api/leads', data).then(r => r.data)
export const getLeads = (params: { search?: string; status?: LeadStatus | '' }) => api.get<LeadList>('/api/leads', { params }).then(r => r.data)
export const updateLeadStatus = (id: number, status: LeadStatus) => api.patch<Lead>(`/api/leads/${id}`, { status }).then(r => r.data)

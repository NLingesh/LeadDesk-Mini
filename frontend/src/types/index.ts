export type LeadStatus = 'new' | 'contacted' | 'qualified' | 'won' | 'lost'
export interface Lead { id: number; name: string; email: string; budget: string; message: string; status: LeadStatus; created_at: string }
export interface LeadInput { name: string; email: string; budget: string; message: string }
export interface LeadList { items: Lead[]; total: number }

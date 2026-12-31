import type {
  Analytics,
  BackupInfo,
  Health,
  Mistake,
  Progress,
  SessionCreate,
  SessionSummary,
  LessonHit,
  LessonView,
  SessionView,
  Subject,
} from '../types/api';

export class ApiError extends Error {
  constructor(
    message: string,
    public status: number,
  ) {
    super(message);
    this.name = 'ApiError';
  }
}

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  let res: Response;
  try {
    res = await fetch(path, { headers: { 'Content-Type': 'application/json' }, ...init });
  } catch {
    throw new ApiError('Cannot reach the app on this computer. Start CSC Training Lab again, then press Try again.', 0);
  }
  if (!res.ok) {
    let msg = `Request failed (${res.status})`;
    try {
      const body = await res.json();
      if (typeof body.detail === 'string') msg = body.detail;
      else if (Array.isArray(body.detail)) msg = body.detail.map((d: { msg: string }) => d.msg).join('; ');
    } catch {
      /* keep the generic message */
    }
    throw new ApiError(msg, res.status);
  }
  return (await res.json()) as T;
}
const send = (method: string, body?: unknown): RequestInit => ({
  method,
  body: body === undefined ? undefined : JSON.stringify(body),
});

export const api = {
  subjects: () => request<Subject[]>('/api/subjects'),
  lesson: (key: string) => request<LessonView>(`/api/lesson?key=${encodeURIComponent(key)}`),
  lessonSearch: (q: string) => request<LessonHit[]>(`/api/lessons/search?q=${encodeURIComponent(q)}`),
  progress: () => request<Progress>('/api/progress'),
  analytics: () => request<Analytics>('/api/analytics'),
  mistakes: () => request<Mistake[]>('/api/mistakes'),
  errorCategories: () => request<string[]>('/api/error-categories'),
  health: () => request<Health>('/api/health'),
  history: () => request<SessionSummary[]>('/api/sessions'),
  createSession: (body: SessionCreate) => request<SessionView>('/api/sessions', send('POST', body)),
  session: (id: number) => request<SessionView>(`/api/sessions/${id}`),
  answer: (id: number, pos: number, chosen: number, time_spent_s?: number) =>
    request<SessionView>(`/api/sessions/${id}/answers/${pos}`, send('PUT', { chosen, time_spent_s })),
  mark: (id: number, pos: number, marked: boolean) =>
    request<SessionView>(`/api/sessions/${id}/questions/${pos}/mark`, send('PUT', { marked })),
  reflect: (id: number, pos: number, error_category: string | null, reflection: string | null) =>
    request<SessionView>(`/api/sessions/${id}/answers/${pos}/reflection`, send('PUT', { error_category, reflection })),
  submit: (id: number) => request<SessionView>(`/api/sessions/${id}/submit`, send('POST')),
  exportData: () => request<unknown>('/api/export'),
  resetProgress: (confirm: string) =>
    request<{ sessions: number; answers: number; backup: string }>('/api/progress/reset', send('POST', { confirm })),
  backups: () => request<BackupInfo[]>('/api/backups'),
  createBackup: () => request<{ name: string }>('/api/backups', send('POST')),
  restoreBackup: (name: string) =>
    request<{ restored: string; safety_copy: string }>('/api/backups/restore', send('POST', { name })),
};

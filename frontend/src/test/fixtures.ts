import type { QuestionView, SessionView } from '../types/api';

export const question = (pos: number, over: Partial<QuestionView> = {}): QuestionView => ({
  position: pos, leaf: 'A1/Synonyms', stem: `Question ${pos + 1}?`, passage: null, extra: {}, options: ['alpha', 'beta', 'gamma', 'delta'], difficulty: 1,
  marked: false, chosen: null, locked: false, revealed: false, answer: null, is_correct: null, explanations: null, concept: null, tip: null,
  error_category: null, reflection: null, ...over,
});
export const session = (over: Partial<SessionView> = {}, qs: QuestionView[] = [question(0), question(1), question(2)]): SessionView => ({
  id: 7, mode: 'topic', label: 'Practice', started_at: '2026-12-23T09:00:00', deadline_at: null, remaining_s: null, submitted_at: null, score: null,
  total: qs.length, answered: qs.filter(q => q.chosen !== null).length, questions: qs, ...over,
});
export const answered = (pos: number, chosen: number, answer: number): QuestionView => question(pos, {
  chosen, locked: true, revealed: true, answer, is_correct: chosen === answer, explanations: ['why a', 'why b', 'why c', 'why d'], concept: 'Synonyms',
});

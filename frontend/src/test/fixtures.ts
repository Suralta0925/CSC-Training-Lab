import type { QuestionView, SessionView } from '../types/api';

export const question = (pos: number, over: Partial<QuestionView> = {}): QuestionView => ({
  position: pos,
  leaf: 'A1/Synonyms',
  stem: `Question ${pos + 1}?`,
  passage: null,
  extra: {},
  options: ['alpha', 'beta', 'gamma', 'delta'],
  difficulty: 1,
  marked: false,
  chosen: null,
  locked: false,
  revealed: false,
  answer: null,
  is_correct: null,
  explanations: null,
  concept: null,
  tip: null,
  error_category: null,
  reflection: null,
  ...over,
});
export const session = (
  over: Partial<SessionView> = {},
  qs: QuestionView[] = [question(0), question(1), question(2)],
): SessionView => ({
  id: 7,
  mode: 'topic',
  label: 'Practice',
  started_at: '2026-12-23T09:00:00',
  deadline_at: null,
  remaining_s: null,
  submitted_at: null,
  score: null,
  total: qs.length,
  answered: qs.filter((q) => q.chosen !== null).length,
  questions: qs,
  ...over,
});
export const answered = (pos: number, chosen: number, answer: number): QuestionView =>
  question(pos, {
    chosen,
    locked: true,
    revealed: true,
    answer,
    is_correct: chosen === answer,
    explanations: ['why a', 'why b', 'why c', 'why d'],
    concept: 'Synonyms',
  });

import type { Analytics, LeafStat } from '../types/api';
export const leafStat = (over: Partial<LeafStat> = {}): LeafStat => ({
  key: 'A1/Synonyms',
  name: 'Synonyms',
  topic: 'Vocabulary',
  attempts: 10,
  correct: 6,
  wrong: 4,
  accuracy: 0.6,
  first_attempt_accuracy: 0.5,
  recent: 0.6,
  status: { code: 'weak', label: 'Needs attention' },
  last_at: '2026-12-23T10:00:00',
  ...over,
});
export const analytics = (over: Partial<Analytics> = {}): Analytics => ({
  attempts: 10,
  correct: 6,
  accuracy: 0.6,
  first_attempt_accuracy: 0.5,
  streak: 3,
  due_for_review: 2,
  by_day: [
    { date: '2026-12-22', correct: 2, total: 4 },
    { date: '2026-12-23', correct: 4, total: 6 },
  ],
  by_subject: [
    {
      code: 'A',
      name: 'Verbal Ability',
      attempts: 10,
      correct: 6,
      accuracy: 0.6,
      categories_tried: 1,
      categories_total: 81,
    },
  ],
  error_causes: [
    { category: 'Careless mistake', count: 3 },
    { category: 'Misread the question', count: 1 },
  ],
  leaves: [leafStat()],
  recent_leaves: [leafStat()],
  unfinished: null,
  bank: { questions: 3420, categories: 473 },
  ...over,
});

export const mistake = (over: Partial<import('../types/api').Mistake> = {}): import('../types/api').Mistake => ({
  hash: 'h1',
  leaf: 'A1/Synonyms',
  stem: 'Which word means happy?',
  status: 'wrong',
  attempts: 3,
  correct: 1,
  streak: 0,
  due_at: null,
  ...over,
});
export const summary = (
  over: Partial<import('../types/api').SessionSummary> = {},
): import('../types/api').SessionSummary => ({
  id: 1,
  mode: 'mixed',
  label: 'Mixed practice',
  started_at: '2026-12-23T09:00:00',
  submitted_at: '2026-12-23T09:20:00',
  score: 7,
  total: 10,
  ...over,
});
export const subjectsFixture = (): import('../types/api').Subject[] => [
  {
    code: 'A',
    name: 'Verbal Ability',
    description: 'Words and sentences',
    topics: [
      {
        code: 'A1',
        name: 'Vocabulary',
        leaves: [{ key: 'A1/Synonyms', name: 'Synonyms', group: null, curated: 12, generated: true, lesson: false }],
      },
    ],
  },
  {
    code: 'B',
    name: 'Numerical Ability',
    description: 'Numbers',
    topics: [
      {
        code: 'B1',
        name: 'Arithmetic',
        leaves: [
          {
            key: 'B1/Percentages/Rate',
            name: 'Rate',
            group: 'Percentages',
            curated: 5,
            generated: false,
            lesson: true,
          },
        ],
      },
    ],
  },
];

export interface Leaf {
  key: string;
  name: string;
  group: string | null;
  curated: number;
  generated: boolean;
  lesson: boolean;
}
export interface Topic {
  code: string;
  name: string;
  leaves: Leaf[];
}
export interface Subject {
  code: string;
  name: string;
  description: string;
  topics: Topic[];
}

export interface QuestionExtra {
  figs?: string[];
  cols?: number;
  table?: { head: string[]; rows: string[][] };
  chart?: { type: string; labels: string[]; values: number[] };
  steps?: string[];
  corrected?: string;
}
export interface QuestionView {
  position: number;
  leaf: string;
  stem: string;
  passage: string | null;
  extra: QuestionExtra;
  options: string[];
  difficulty: number;
  marked: boolean;
  chosen: number | null;
  locked: boolean;
  revealed: boolean;
  answer: number | null;
  is_correct: boolean | null;
  explanations: string[] | null;
  concept: string | null;
  tip: string | null;
  error_category: string | null;
  reflection: string | null;
}
export interface SessionView {
  id: number;
  mode: string;
  label: string;
  started_at: string;
  deadline_at: string | null;
  remaining_s: number | null;
  submitted_at: string | null;
  score: number | null;
  total: number;
  answered: number;
  questions: QuestionView[];
}
export interface SessionSummary {
  id: number;
  mode: string;
  label: string;
  started_at: string;
  submitted_at: string | null;
  score: number | null;
  total: number;
}
export interface SessionCreate {
  mode: 'topic' | 'subject' | 'mixed' | 'mistakes' | 'mock';
  leaf_keys?: string[];
  topic_code?: string;
  subject_code?: string;
  count?: number;
  difficulty?: number | null;
  minutes?: number | null;
  label?: string;
}
export interface LeafStatus {
  code: string;
  label: string;
  attempts: number;
  recent: number | null;
}
export interface Progress {
  days_left: number;
  exam_date: string;
  attempts: number;
  correct: number;
  accuracy: number | null;
  leaves: Record<string, LeafStatus>;
}
export interface Mistake {
  hash: string;
  leaf: string;
  stem: string;
  status: 'wrong' | 'recovering' | 'consistent';
  attempts: number;
  correct: number;
  streak: number;
  due_at: string | null;
}
export interface Health {
  status: string;
  database: string;
  wordnet: { available: boolean; message: string };
}
export interface BackupInfo {
  name: string;
  bytes: number;
  modified: string;
}
export interface LeafStat {
  key: string;
  name: string;
  topic: string;
  attempts: number;
  correct: number;
  wrong: number;
  accuracy: number;
  first_attempt_accuracy: number | null;
  recent: number | null;
  status: { code: string; label: string };
  last_at: string;
}
export interface Analytics {
  attempts: number;
  correct: number;
  accuracy: number | null;
  first_attempt_accuracy: number | null;
  streak: number;
  due_for_review: number;
  by_day: { date: string; correct: number; total: number }[];
  by_subject: {
    code: string;
    name: string;
    attempts: number;
    correct: number;
    accuracy: number | null;
    categories_tried: number;
    categories_total: number;
  }[];
  error_causes: { category: string; count: number }[];
  leaves: LeafStat[];
  recent_leaves: LeafStat[];
  unfinished: { id: number; label: string } | null;
  bank: { questions: number; categories: number };
}

export interface ConceptRef {
  leaf_key: string;
  name: string;
  group: string | null;
  topic: string;
  has_lesson: boolean;
}
export interface LessonFormula {
  name: string;
  expr: string;
  note: string;
}
export interface LessonExample {
  problem: string;
  steps: string[];
  answer: string;
}
export interface LessonExercise {
  problem: string;
  answer: string;
  hint: string;
}
export interface Lesson {
  id: string;
  title: string;
  status: 'authored' | 'reviewed';
  overview: string;
  definition: string;
  when?: string;
  principles: string[];
  formulas?: LessonFormula[];
  steps: string[];
  examples: LessonExample[];
  alternatives?: string[];
  mistakes: string[];
  exercises: LessonExercise[];
  covers: ConceptRef[];
  prerequisites: ConceptRef[];
  related: ConceptRef[];
}
export interface LessonView {
  leaf: ConceptRef;
  lesson: Lesson | null;
}
export interface LessonHit {
  leaf_key: string;
  title: string;
  topic: string;
  has_lesson: boolean;
  score: number;
}

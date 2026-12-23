export interface Leaf { key: string; name: string; group: string | null; curated: number; generated: boolean }
export interface Topic { code: string; name: string; leaves: Leaf[] }
export interface Subject { code: string; name: string; description: string; topics: Topic[] }

export interface QuestionExtra { figs?: string[]; table?: { head: string[]; rows: string[][] }; chart?: { type: string; labels: string[]; values: number[] }; steps?: string[] }
export interface QuestionView {
  position: number; leaf: string; stem: string; passage: string | null; extra: QuestionExtra; options: string[]; difficulty: number;
  marked: boolean; chosen: number | null; locked: boolean; revealed: boolean; answer: number | null; is_correct: boolean | null;
  explanations: string[] | null; concept: string | null; tip: string | null; error_category: string | null; reflection: string | null;
}
export interface SessionView {
  id: number; mode: string; label: string; started_at: string; deadline_at: string | null; remaining_s: number | null;
  submitted_at: string | null; score: number | null; total: number; answered: number; questions: QuestionView[];
}
export interface SessionSummary { id: number; mode: string; label: string; started_at: string; submitted_at: string | null; score: number | null; total: number }
export interface SessionCreate { mode: 'topic' | 'subject' | 'mixed' | 'mistakes' | 'mock'; leaf_keys?: string[]; topic_code?: string; subject_code?: string; count?: number; difficulty?: number | null; minutes?: number | null; label?: string }
export interface LeafStatus { code: string; label: string; attempts: number; recent: number | null }
export interface Progress { days_left: number; exam_date: string; attempts: number; correct: number; accuracy: number | null; leaves: Record<string, LeafStatus> }
export interface Mistake { hash: string; leaf: string; stem: string; status: 'wrong' | 'recovering' | 'consistent'; attempts: number; correct: number; streak: number; due_at: string | null }
export interface Health { status: string; database: string; wordnet: { available: boolean; message: string } }
export interface BackupInfo { name: string; bytes: number; modified: string }

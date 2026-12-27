import type { QuestionView } from '../types/api';

export function QuestionNav({
  qs,
  cur,
  go,
  exam,
}: {
  qs: QuestionView[];
  cur: number;
  go: (i: number) => void;
  exam: boolean;
}) {
  return (
    <div className="grid-nav" role="navigation" aria-label="Question navigator">
      {qs.map((q, i) => {
        const cls = [
          i === cur ? 'cur' : '',
          q.marked ? 'm' : '',
          q.chosen !== null ? (q.revealed ? (q.is_correct ? 'g' : 'r') : 'a') : '',
        ]
          .filter(Boolean)
          .join(' ');
        return (
          <button
            key={i}
            className={cls}
            onClick={() => go(i)}
            aria-label={`Question ${i + 1}${q.marked ? ', marked' : ''}${q.chosen !== null ? (exam && !q.revealed ? ', answered' : q.revealed ? (q.is_correct ? ', correct' : ', incorrect') : ', answered') : ''}`}
            aria-current={i === cur}
          >
            {i + 1}
          </button>
        );
      })}
    </div>
  );
}

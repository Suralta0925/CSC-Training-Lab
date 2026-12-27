import type { QuestionView } from '../types/api';
import { Content } from './Stimulus';

const L = 'ABCDEFGHIJ';

export function Options({ q, onPick, disabled }: { q: QuestionView; onPick: (i: number) => void; disabled?: boolean }) {
  return (
    <div className="options" role="group" aria-label="Answer options">
      {q.options.map((o, i) => {
        const cls = ['opt'];
        if (q.revealed && i === q.answer) cls.push('right');
        else if (q.revealed && i === q.chosen) cls.push('wrong');
        else if (!q.revealed && i === q.chosen) cls.push('sel');
        return (
          <button
            key={i}
            className={cls.join(' ')}
            aria-pressed={q.chosen === i}
            disabled={disabled || q.locked}
            onClick={() => onPick(i)}
          >
            <b>{L[i]}</b>
            <Content v={o} />
            {q.revealed && i === q.answer && <em className="ok-text">Correct</em>}
            {q.revealed && i === q.chosen && i !== q.answer && <em className="bad-text">Your answer</em>}
          </button>
        );
      })}
    </div>
  );
}

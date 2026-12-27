import { useState } from 'react';
import type { QuestionView } from '../types/api';
import { Content } from './Stimulus';

const L = 'ABCDEFGHIJ';

export function Feedback({
  q,
  categories,
  onReflect,
}: {
  q: QuestionView;
  categories: string[];
  onReflect: (cat: string | null, text: string | null) => void;
}) {
  const [cat, setCat] = useState(q.error_category ?? '');
  const [text, setText] = useState(q.reflection ?? '');
  if (!q.revealed || q.answer === null || !q.explanations) return null;
  const good = q.is_correct === true;
  return (
    <section className={'feedback ' + (good ? 'good' : 'bad')} aria-live="polite">
      <h3>{q.chosen === null ? 'Not answered' : good ? 'Correct' : 'Incorrect'}</h3>
      <ul className="whys">
        {q.options.map((o, i) => (
          <li key={i} className={i === q.chosen && !good ? 'mine' : ''}>
            <b>{L[i]}. </b>
            <Content v={o} />
            {i === q.answer ? ' ✓' : ''}
            <div>{q.explanations![i]}</div>
          </li>
        ))}
      </ul>
      {q.concept && (
        <dl>
          <dt>Concept</dt>
          <dd>{q.concept}</dd>
          {q.tip && (
            <>
              <dt>Tip</dt>
              <dd>{q.tip}</dd>
            </>
          )}
        </dl>
      )}
      {q.extra.steps && (
        <details>
          <summary>Worked steps</summary>
          <ol>
            {q.extra.steps.map((s, i) => (
              <li key={i}>{s}</li>
            ))}
          </ol>
        </details>
      )}
      {q.chosen !== null && !good && (
        <div className="reflect">
          <label>
            What kind of mistake was it?
            <select value={cat} onChange={(e) => setCat(e.target.value)}>
              <option value="">Choose…</option>
              {categories.map((c) => (
                <option key={c}>{c}</option>
              ))}
            </select>
          </label>
          <label>
            What will you do differently next time?
            <textarea rows={2} value={text} maxLength={2000} onChange={(e) => setText(e.target.value)} />
          </label>
          <button className="btn ghost small-btn" onClick={() => onReflect(cat || null, text || null)}>
            Save reflection
          </button>
        </div>
      )}
    </section>
  );
}

import { useEffect, useRef, useState } from 'react';
import type { QuestionView } from '../types/api';
import { useLesson } from './Lesson';
import { Content } from './Stimulus';

const L = 'ABCDEFGHIJ';

export function Feedback({
  q,
  categories,
  onReflect,
  autoScroll = false,
}: {
  q: QuestionView;
  categories: string[];
  onReflect: (cat: string | null, text: string | null) => void;
  autoScroll?: boolean;
}) {
  const { open } = useLesson();
  const box = useRef<HTMLElement>(null);
  const [cat, setCat] = useState(q.error_category ?? '');
  const [text, setText] = useState(q.reflection ?? '');
  const shown = q.revealed && q.answer !== null && !!q.explanations;
  useEffect(() => {
    if (!shown || !autoScroll) return;
    const still = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches;
    box.current?.scrollIntoView?.({ block: 'nearest', behavior: still ? 'auto' : 'smooth' });
  }, [shown, autoScroll]);
  if (!shown || q.answer === null || !q.explanations) return null;
  const good = q.is_correct === true;
  const main = q.options.map((_, i) => i).filter((i) => i === q.answer || i === q.chosen);
  const rest = q.options.map((_, i) => i).filter((i) => !main.includes(i));
  return (
    <section ref={box} className={'feedback ' + (good ? 'good' : 'bad')} aria-live="polite">
      <h3>{q.chosen === null ? 'Not answered' : good ? 'Correct. Well done.' : 'Not quite. That is how we learn.'}</h3>
      {!good && (
        <p className="answerline">
          The answer is <b>{L[q.answer]}</b>: <Content v={q.options[q.answer]} />
        </p>
      )}
      <ul className="whys">
        {main.map((i) => (
          <li key={i} className={i === q.chosen && !good ? 'mine' : ''}>
            <b>{L[i]}. </b>
            <Content v={q.options[i]} />
            {i === q.answer ? ' ✓' : ''}
            <div>{q.explanations![i]}</div>
          </li>
        ))}
      </ul>
      {rest.length > 0 && (
        <details>
          <summary>Why the other options do not fit</summary>
          <ul className="whys">
            {rest.map((i) => (
              <li key={i}>
                <b>{L[i]}. </b>
                <Content v={q.options[i]} />
                <div>{q.explanations![i]}</div>
              </li>
            ))}
          </ul>
        </details>
      )}
      <button type="button" className="btn ghost" onClick={() => open(q.leaf)}>
        Open the lesson for this skill
      </button>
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
      {q.extra.corrected && (
        <p className="corrected">
          Corrected sentence: <b>{q.extra.corrected}</b>
        </p>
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
        <details className="reflect">
          <summary>Add a note about this mistake (optional)</summary>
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
        </details>
      )}
    </section>
  );
}

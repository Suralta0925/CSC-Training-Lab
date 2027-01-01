import { useState } from 'react';
import { Link } from 'react-router-dom';
import { Feedback } from '../../components/Feedback';
import { Stimulus } from '../../components/Stimulus';
import { fmtDate, pct } from '../../components/ui';
import type { SessionView } from '../../types/api';

interface Props {
  session: SessionView;
  categories: string[];
  onReflect: (pos: number, cat: string | null, text: string | null) => void;
}

function summarise(score: number, total: number, skipped: number) {
  if (total > 0 && score === total) {
    return { title: 'Perfect round', why: `All ${total} answers were right. Keep the streak going with another set.` };
  }
  const title = `You got ${score} of ${total}`;
  if (total > 0 && score / total >= 0.7) {
    return { title, why: 'Good work. Read the explanations for the ones you missed and they will stick.' };
  }
  const tail = skipped > 0 ? ` ${skipped} ${skipped === 1 ? 'question was' : 'questions were'} left unanswered.` : '';
  return {
    title,
    why: `Every miss shows what to learn next. Go through them in the notebook, then try again.${tail}`,
  };
}

export function Results({ session, categories, onReflect }: Props) {
  const [open, setOpen] = useState<number | null>(null);
  const score = session.score ?? 0;
  const wrong = session.questions.filter((q) => q.is_correct !== true).length;
  const verdict = summarise(score, session.total, session.total - session.answered);
  return (
    <div>
      <h1>{session.label}: results</h1>
      <section className="next" aria-labelledby="result-h">
        <h2 id="result-h">{verdict.title}</h2>
        <p>{verdict.why}</p>
        <div className="row">
          {wrong > 0 ? (
            <Link className="btn" to="/notebook">
              Mistake notebook
            </Link>
          ) : (
            <Link className="btn" to="/practice">
              Practice again
            </Link>
          )}
          {wrong > 0 && (
            <Link className="btn ghost" to="/practice">
              Practice again
            </Link>
          )}
          <Link className="btn ghost" to="/history">
            Past sessions
          </Link>
        </div>
      </section>
      <div className="stats">
        <div>
          <b>
            {score} / {session.total}
          </b>
          <span>Score</span>
        </div>
        <div>
          <b>{pct(session.total ? score / session.total : null)}</b>
          <span>Accuracy</span>
        </div>
        <div>
          <b>{session.total - session.answered}</b>
          <span>Unanswered</span>
        </div>
        <div>
          <b>{session.submitted_at ? fmtDate(session.submitted_at) : ''}</b>
          <span>Submitted</span>
        </div>
      </div>
      <div className="card">
        <h2>Review</h2>
        {session.questions.map((q, i) => (
          <div key={i}>
            <button className="item" aria-expanded={open === i} onClick={() => setOpen(open === i ? null : i)}>
              <span>
                <b>{i + 1}.</b> {q.stem.slice(0, 90)}
                {q.stem.length > 90 ? '…' : ''}
              </span>
              <span className={q.is_correct ? 'ok-text' : 'bad-text'}>
                {q.chosen === null ? 'Skipped' : q.is_correct ? 'Correct' : 'Incorrect'}
              </span>
            </button>
            {open === i && (
              <div>
                <Stimulus passage={q.passage} extra={q.extra} stem={q.stem} />
                <p className="stem">{q.stem}</p>
                <Feedback key={i} q={q} categories={categories} onReflect={(c, t) => onReflect(q.position, c, t)} />
              </div>
            )}
          </div>
        ))}
      </div>
    </div>
  );
}

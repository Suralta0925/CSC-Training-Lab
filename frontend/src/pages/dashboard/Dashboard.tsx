import { Link, useNavigate } from 'react-router-dom';
import { ErrorBox, fmtDate, Loading, pct } from '../../components/ui';
import { useAsync } from '../../hooks/useAsync';
import { api, ApiError } from '../../services/api';
import type { SessionCreate } from '../../types/api';
import { useState, type ReactNode } from 'react';

export function Dashboard() {
  const progress = useAsync(() => api.progress(), []);
  const history = useAsync(() => api.history(), []);
  const an = useAsync(() => api.analytics(), []);
  const subjects = useAsync(() => api.subjects(), []);
  const nav = useNavigate();
  const [err, setErr] = useState<string | null>(null);
  const start = async (body: SessionCreate) => {
    setErr(null);
    try {
      nav(`/session/${(await api.createSession(body)).id}`);
    } catch (e) {
      setErr(e instanceof ApiError ? e.message : 'Could not start the session.');
    }
  };
  if (progress.loading) return <Loading />;
  if (progress.error || !progress.data) return <ErrorBox msg={progress.error ?? 'No data'} retry={progress.reload} />;
  const p = progress.data,
    recent = (history.data ?? []).slice(0, 5);
  const mastered = Object.values(p.leaves).filter((l) => l.code === 'master').length;
  const a = an.data,
    weakest = (a?.leaves ?? []).filter((l) => l.attempts >= 3 && l.status.code !== 'master').slice(0, 5);
  const due = a?.due_for_review ?? 0;
  const topicsOf = new Map(
    (subjects.data ?? []).map((s) => [
      s.code,
      s.topics.map((t) => ({
        name: t.name,
        total: t.leaves.length,
        tried: t.leaves.filter((l) => p.leaves[l.key]).length,
      })),
    ]),
  );
  const weakFirst = weakest[0];
  const lastStudied = recent[0] ? new Date(recent[0].started_at).getTime() : null;
  const awayDays = lastStudied === null ? 0 : Math.floor((Date.now() - lastStudied) / 86_400_000);
  const newcomer = p.attempts === 0;
  const mixed = () => void start({ mode: 'mixed', count: 10, label: 'Mixed practice' });

  // One next step, chosen in this order: unfinished work, mistakes waiting, first practice, weakest skill, plain practice.
  let next: { title: string; why: string; action: ReactNode };
  if (a?.unfinished) {
    next = {
      title: `Continue: ${a.unfinished.label}`,
      why: 'Pick up where you stopped. Your answers so far are saved.',
      action: (
        <Link className="btn big" to={`/session/${a.unfinished.id}`}>
          Continue
        </Link>
      ),
    };
  } else if (due > 0) {
    next = {
      title: `Revisit ${due} mistake${due > 1 ? 's' : ''}`,
      why: 'Questions you missed before come back here. Getting them right is the fastest way to improve.',
      action: (
        <button
          className="btn big"
          onClick={() => void start({ mode: 'mistakes', count: Math.min(due, 10), label: 'Mistake review' })}
        >
          Revisit mistakes
        </button>
      ),
    };
  } else if (newcomer) {
    next = {
      title: 'Start with 10 mixed questions',
      why: 'No need to choose anything. Every question explains the answer, and you can open a short lesson any time.',
      action: (
        <button className="btn big" onClick={mixed}>
          Start practice
        </button>
      ),
    };
  } else if (weakFirst) {
    next = {
      title: `Strengthen: ${weakFirst.name}`,
      why: `${weakFirst.topic}. This is where a little practice helps most right now.`,
      action: (
        <Link className="btn big" to={`/category?key=${encodeURIComponent(weakFirst.key)}`}>
          Open this skill
        </Link>
      ),
    };
  } else {
    next = {
      title: 'Keep going with mixed practice',
      why: 'Ten questions across all subjects.',
      action: (
        <button className="btn big" onClick={mixed}>
          Start practice
        </button>
      ),
    };
  }

  return (
    <div>
      <header className="hero">
        <div>
          <h1>{newcomer ? 'Welcome to CSC Training Lab' : awayDays >= 3 ? 'Welcome back' : 'Today'}</h1>
          <p className="muted">
            {newcomer
              ? 'A free, offline reviewer for the Career Service Examination, Professional Level.'
              : awayDays >= 3
                ? 'No need to catch up. Do one short session and you are back on track.'
                : 'Career Service Examination, Professional Level'}
          </p>
        </div>
        <div className="count">
          <b>{Math.max(p.days_left, 0)}</b>
          <span>days to {new Date(p.exam_date).toLocaleDateString([], { dateStyle: 'long' })}</span>
        </div>
      </header>
      {err && <ErrorBox msg={err} />}
      <section className="next" aria-labelledby="next-h">
        <p className="sr-only">Your next step</p>
        <h2 id="next-h">{next.title}</h2>
        <p>{next.why}</p>
        <div className="row">
          {next.action}
          {newcomer && (
            <Link className="btn ghost" to="/subjects">
              Browse lessons first
            </Link>
          )}
        </div>
      </section>
      {newcomer ? (
        <ol className="howto">
          <li>
            <b>Practice</b> a few questions. Wrong answers are normal; each one is explained.
          </li>
          <li>
            <b>Learn</b> the idea behind a mistake with a short lesson (the ? buttons and Search lessons).
          </li>
          <li>
            <b>Revisit</b> your mistakes later. They are saved for you.
          </li>
        </ol>
      ) : (
        <dl className="stats">
          <div>
            <dt>Questions answered</dt>
            <dd>{p.attempts}</dd>
          </div>
          <div>
            <dt>Correct so far</dt>
            <dd>{pct(p.accuracy)}</dd>
          </div>
          <div>
            <dt>Mistakes to revisit</dt>
            <dd>{due}</dd>
          </div>
          <div>
            <dt>Skills tried</dt>
            <dd>{Object.keys(p.leaves).length}</dd>
          </div>
          <div>
            <dt>Skills mastered</dt>
            <dd>{mastered}</dd>
          </div>
          {(a?.streak ?? 0) >= 2 && (
            <div>
              <dt>Days in a row</dt>
              <dd>{a?.streak}</dd>
            </div>
          )}
        </dl>
      )}
      <section aria-labelledby="subj-h">
        <h2 id="subj-h">Subjects</h2>
        <ul className="subjlist">
          {(a?.by_subject ?? []).map((x) => (
            <li key={x.code}>
              <Link to={`/subjects/${x.code}`}>
                <span className="name">{x.name}</span>
                <span className="small muted">
                  {x.categories_tried} of {x.categories_total} skills tried
                  {x.attempts > 0 ? ` · ${pct(x.accuracy)} correct` : ''}
                </span>
                <span className="trail" aria-hidden="true">
                  {(topicsOf.get(x.code) ?? []).map((t) => (
                    <span key={t.name} className="seg" title={`${t.name}: ${t.tried} of ${t.total} skills tried`}>
                      <span style={{ width: `${(t.tried / Math.max(1, t.total)) * 100}%` }} />
                    </span>
                  ))}
                </span>
              </Link>
            </li>
          ))}
        </ul>
      </section>
      <section aria-labelledby="more-h">
        <h2 id="more-h">Other ways to practice</h2>
        <div className="row">
          <button className="btn ghost" onClick={mixed}>
            Mixed practice (10)
          </button>
          <button
            className="btn ghost"
            onClick={() => void start({ mode: 'mistakes', count: 10, label: 'Mistake review' })}
          >
            Review mistakes
          </button>
          <Link className="btn ghost" to="/subjects">
            Choose a topic
          </Link>
          <button className="btn ghost" onClick={() => void start({ mode: 'mock', label: 'Mock examination' })}>
            Mock exam (150 items, 3h 10m)
          </button>
        </div>
      </section>
      <div className="two">
        <div className="card">
          <h2>Weakest categories</h2>
          {weakest.length === 0 ? (
            <p className="muted">Answer a few questions in a category and the ones that need work show up here.</p>
          ) : (
            weakest.map((l) => (
              <Link key={l.key} className="item" to={`/category?key=${encodeURIComponent(l.key)}`}>
                <span>
                  {l.name}
                  <small>{l.topic}</small>
                </span>
                <b>{pct(l.recent)}</b>
              </Link>
            ))
          )}
        </div>
        <div className="card">
          <h2>Recently practiced</h2>
          {(a?.recent_leaves ?? []).length === 0 ? (
            <p className="muted">Nothing yet.</p>
          ) : (
            a!.recent_leaves.map((l) => (
              <Link key={l.key} className="item" to={`/category?key=${encodeURIComponent(l.key)}`}>
                <span>
                  {l.name}
                  <small>{l.topic}</small>
                </span>
                <b>{pct(l.accuracy)}</b>
              </Link>
            ))
          )}
        </div>
      </div>
      <div className="card">
        <h2>Recent sessions</h2>
        {recent.length === 0 ? (
          <p className="muted">Nothing yet. Start with a short mixed practice.</p>
        ) : (
          recent.map((s) => (
            <Link key={s.id} className="item" to={`/session/${s.id}`}>
              <span>
                {s.label}
                <small>{fmtDate(s.started_at)}</small>
              </span>
              <span>{s.submitted_at ? `${s.score}/${s.total}` : 'In progress'}</span>
            </Link>
          ))
        )}
        {recent.length > 0 && (
          <p className="small">
            <Link to="/history">All past sessions</Link>
          </p>
        )}
      </div>
    </div>
  );
}

import { Link, useNavigate } from 'react-router-dom';
import { ErrorBox, fmtDate, Loading, pct } from '../../components/ui';
import { useAsync } from '../../hooks/useAsync';
import { api, ApiError } from '../../services/api';
import type { SessionCreate } from '../../types/api';
import { useState } from 'react';

export function Dashboard() {
  const progress = useAsync(() => api.progress(), []);
  const history = useAsync(() => api.history(), []);
  const an = useAsync(() => api.analytics(), []);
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
  return (
    <div>
      <div className="hero">
        <div>
          <h1>CSC Training Lab</h1>
          <p className="muted">Career Service Examination, Professional Level</p>
          <p className="small muted">
            Repeated practice, learning from mistakes, and deliberate reflection lead to improvement.
          </p>
        </div>
        <div className="count">
          <b>{Math.max(p.days_left, 0)}</b>
          <span>days to {new Date(p.exam_date).toLocaleDateString([], { dateStyle: 'long' })}</span>
        </div>
      </div>
      {err && <ErrorBox msg={err} />}
      <div className="stats">
        <div>
          <b>{p.attempts}</b>
          <span>Questions answered</span>
        </div>
        <div>
          <b>{pct(p.accuracy)}</b>
          <span>Overall accuracy</span>
        </div>
        <div>
          <b>{a?.streak ?? 0}</b>
          <span>Day study streak</span>
        </div>
        <div>
          <b>{due}</b>
          <span>Mistakes due for review</span>
        </div>
        <div>
          <b>{Object.keys(p.leaves).length}</b>
          <span>Topics started</span>
        </div>
        <div>
          <b>{mastered}</b>
          <span>Topics mastered</span>
        </div>
      </div>
      {a?.unfinished && (
        <div className="card row between">
          <div>
            <h2>Continue learning</h2>
            <p className="muted">Unfinished: {a.unfinished.label}</p>
          </div>
          <Link className="btn" to={`/session/${a.unfinished.id}`}>
            Resume
          </Link>
        </div>
      )}
      <div className="card">
        <h2>Start studying</h2>
        <div className="row">
          <button className="btn" onClick={() => void start({ mode: 'mixed', count: 10, label: 'Mixed practice' })}>
            Mixed practice (10)
          </button>
          <button
            className="btn ghost"
            onClick={() => void start({ mode: 'mistakes', count: 10, label: 'Mistake review' })}
          >
            Review mistakes
          </button>
          <button className="btn ghost" onClick={() => void start({ mode: 'mock', label: 'Mock examination' })}>
            Mock exam (150 items, 3h 10m)
          </button>
          <Link className="btn ghost" to="/subjects">
            Choose a topic
          </Link>
        </div>
      </div>
      <div className="cards">
        {(a?.by_subject ?? []).map((x) => (
          <Link key={x.code} to={`/subjects/${x.code}`} className="card subject">
            <h3>{x.name}</h3>
            <div className="row between small">
              <span>{x.attempts} answered</span>
              <b>{pct(x.accuracy)}</b>
            </div>
            <div
              className="bar"
              role="progressbar"
              aria-label={`${x.name} categories tried`}
              aria-valuenow={x.categories_tried}
              aria-valuemin={0}
              aria-valuemax={x.categories_total}
            >
              <span style={{ width: `${(x.categories_tried / Math.max(1, x.categories_total)) * 100}%` }} />
            </div>
            <span className="muted small">
              {x.categories_tried} of {x.categories_total} categories tried
            </span>
          </Link>
        ))}
      </div>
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
        <h2>Recent attempts</h2>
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
      </div>
    </div>
  );
}

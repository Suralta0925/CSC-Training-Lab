import { Link, useNavigate } from 'react-router-dom';
import { ErrorBox, fmtDate, Loading, pct } from '../../components/ui';
import { useAsync } from '../../hooks/useAsync';
import { api, ApiError } from '../../services/api';
import type { SessionCreate } from '../../types/api';
import { useState } from 'react';

export function Dashboard() {
  const progress = useAsync(() => api.progress(), []);
  const history = useAsync(() => api.history(), []);
  const nav = useNavigate();
  const [err, setErr] = useState<string | null>(null);
  const start = async (body: SessionCreate) => {
    setErr(null);
    try { nav(`/session/${(await api.createSession(body)).id}`); } catch (e) { setErr(e instanceof ApiError ? e.message : 'Could not start the session.'); }
  };
  if (progress.loading) return <Loading />;
  if (progress.error || !progress.data) return <ErrorBox msg={progress.error ?? 'No data'} retry={progress.reload} />;
  const p = progress.data, recent = (history.data ?? []).slice(0, 5);
  const mastered = Object.values(p.leaves).filter(l => l.code === 'master').length;
  return <div>
    <div className="hero"><div><h1>CSC Training Lab</h1><p className="muted">Career Service Examination, Professional Level</p>
      <p className="small muted">Repeated practice, learning from mistakes, and deliberate reflection lead to improvement.</p></div>
      <div className="count"><b>{Math.max(p.days_left, 0)}</b><span>days to {new Date(p.exam_date).toLocaleDateString([], { dateStyle: 'long' })}</span></div></div>
    {err && <ErrorBox msg={err} />}
    <div className="stats"><div><b>{p.attempts}</b><span>Questions answered</span></div><div><b>{pct(p.accuracy)}</b><span>Overall accuracy</span></div>
      <div><b>{Object.keys(p.leaves).length}</b><span>Topics started</span></div><div><b>{mastered}</b><span>Topics mastered</span></div></div>
    <div className="card"><h2>Start studying</h2><div className="row">
      <button className="btn" onClick={() => void start({ mode: 'mixed', count: 10, label: 'Mixed practice' })}>Mixed practice (10)</button>
      <button className="btn ghost" onClick={() => void start({ mode: 'mistakes', count: 10, label: 'Mistake review' })}>Review mistakes</button>
      <button className="btn ghost" onClick={() => void start({ mode: 'mock', label: 'Mock examination' })}>Mock exam (150 items, 3h 10m)</button>
      <Link className="btn ghost" to="/subjects">Choose a topic</Link></div></div>
    <div className="card"><h2>Recent attempts</h2>{recent.length === 0 ? <p className="muted">Nothing yet. Start with a short mixed practice.</p> :
      recent.map(s => <Link key={s.id} className="item" to={`/session/${s.id}`}><span>{s.label}<small>{fmtDate(s.started_at)}</small></span>
        <span>{s.submitted_at ? `${s.score}/${s.total}` : 'In progress'}</span></Link>)}</div>
  </div>;
}

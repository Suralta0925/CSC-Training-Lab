import { useState } from 'react';
import { Link, useNavigate, useSearchParams } from 'react-router-dom';
import { HelpButton } from '../../components/Lesson';
import { Badge, ErrorBox, Loading, pct } from '../../components/ui';
import { useAsync } from '../../hooks/useAsync';
import { api, ApiError } from '../../services/api';

const DIFFS: [number | null, string][] = [
  [null, 'Mixed'],
  [1, 'Easy'],
  [2, 'Intermediate'],
  [3, 'Difficult'],
];
const COUNTS = [5, 10, 15, 20];

/** Practice setup for one category: shows how you are doing there and lets you choose difficulty and length. */
export function CategoryPage() {
  const key = useSearchParams()[0].get('key') ?? '';
  const subs = useAsync(() => api.subjects(), []);
  const stats = useAsync(() => api.analytics(), []);
  const nav = useNavigate();
  const [diff, setDiff] = useState<number | null>(null);
  const [count, setCount] = useState(10);
  const [err, setErr] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  if (subs.loading || stats.loading) return <Loading />;
  const found = subs.data
    ?.flatMap((s) => s.topics.map((t) => ({ s, t, l: t.leaves.find((l) => l.key === key) })))
    .find((x) => x.l);
  if (!found || !found.l) return <ErrorBox msg={subs.error ?? 'Category not found.'} retry={subs.reload} />;
  const { s, t, l } = found,
    st = stats.data?.leaves.find((x) => x.key === key);
  const go = async () => {
    setBusy(true);
    setErr(null);
    try {
      nav(
        `/session/${(await api.createSession({ mode: 'topic', leaf_keys: [key], count, difficulty: diff, label: l.name })).id}`,
      );
    } catch (e) {
      setErr(e instanceof ApiError ? e.message : 'Could not start.');
      setBusy(false);
    }
  };
  return (
    <div>
      <p className="crumbs">
        <Link to="/subjects">Subjects</Link> › <Link to={`/subjects/${s.code}`}>{s.name}</Link> › {t.name}
      </p>
      <div className="row">
        <h1>{l.name}</h1>
        <HelpButton leafKey={l.key} name={l.name} />
      </div>
      {l.group && <p className="muted">{l.group}</p>}
      <div className="stats">
        <div>
          <b>{st?.attempts ?? 0}</b>
          <span>Attempts</span>
        </div>
        <div>
          <b>{st?.correct ?? 0}</b>
          <span>Correct</span>
        </div>
        <div>
          <b>{st?.wrong ?? 0}</b>
          <span>Incorrect</span>
        </div>
        <div>
          <b>{pct(st?.accuracy)}</b>
          <span>Accuracy</span>
        </div>
        <div>
          <b>{pct(st?.first_attempt_accuracy)}</b>
          <span>First attempt</span>
        </div>
        <div>
          <b>{pct(st?.recent)}</b>
          <span>Last 10</span>
        </div>
      </div>
      <p>{st ? <Badge code={st.status.code} label={st.status.label} /> : <Badge code="none" label="Not started" />}</p>
      <div className="card">
        <h2>Set up this practice</h2>
        <h4>Difficulty</h4>
        <div className="chips" role="group" aria-label="Difficulty">
          {DIFFS.map(([v, n]) => (
            <button
              key={n}
              className={'chip' + (diff === v ? ' on' : '')}
              aria-pressed={diff === v}
              onClick={() => setDiff(v)}
            >
              {n}
            </button>
          ))}
        </div>
        <h4>Number of questions</h4>
        <div className="chips" role="group" aria-label="Number of questions">
          {COUNTS.map((c) => (
            <button
              key={c}
              className={'chip' + (count === c ? ' on' : '')}
              aria-pressed={count === c}
              onClick={() => setCount(c)}
            >
              {c}
            </button>
          ))}
        </div>
        <p className="muted small">
          {l.generated
            ? 'Fresh questions are generated each time, mixed with stored ones.'
            : `${l.curated} stored questions in this category.`}{' '}
          Mixed difficulty runs easy to hard.
        </p>
        {err && <ErrorBox msg={err} />}
        <button className="btn" disabled={busy} onClick={() => void go()}>
          {busy ? 'Preparing…' : 'Start practice'}
        </button>
      </div>
    </div>
  );
}

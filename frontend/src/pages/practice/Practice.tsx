import { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { ErrorBox, Loading } from '../../components/ui';
import { useAsync } from '../../hooks/useAsync';
import { api, ApiError } from '../../services/api';
import type { SessionCreate } from '../../types/api';

type Mode = SessionCreate['mode'];
const MODES: [Mode, string, string][] = [
  ['mixed', 'Mixed practice', 'Questions from every subject'],
  ['subject', 'One subject', 'Spread evenly across its topics'],
  ['topic', 'One topic', 'Focus on a single topic'],
  ['mistakes', 'Mistake review', 'Questions you missed before'],
  ['mock', 'Mock examination', '150 items in 3 hours 10 minutes'],
];

export function Practice() {
  const subs = useAsync(() => api.subjects(), []);
  const nav = useNavigate();
  const [mode, setMode] = useState<Mode>('mixed');
  const [chosenSubject, setSubject] = useState('');
  const [topic, setTopic] = useState('');
  const [countText, setCountText] = useState('10');
  const count = Math.min(200, Math.max(1, Math.trunc(Number(countText)) || 1)); // what is sent, whatever is half-typed
  const [difficulty, setDifficulty] = useState('');
  const [minutes, setMinutes] = useState('');
  const [err, setErr] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  if (subs.loading) return <Loading />;
  if (!subs.data) return <ErrorBox msg={subs.error ?? 'No data'} retry={subs.reload} />;
  const subject = subs.data.some((s) => s.code === chosenSubject) ? chosenSubject : (subs.data[0]?.code ?? ''); // first subject of the current examination
  const topics = subs.data.find((s) => s.code === subject)?.topics ?? [];
  const go = async () => {
    setBusy(true);
    setErr(null);
    const body: SessionCreate = {
      mode,
      count: mode === 'mock' ? undefined : count,
      label: MODES.find((m) => m[0] === mode)![1],
    };
    if (mode === 'subject') body.subject_code = subject;
    if (mode === 'topic') body.topic_code = topic || topics[0]?.code;
    if (difficulty) body.difficulty = Number(difficulty);
    if (minutes && mode !== 'mock') body.minutes = Number(minutes);
    try {
      nav(`/session/${(await api.createSession(body)).id}`);
    } catch (e) {
      setErr(e instanceof ApiError ? e.message : 'Could not start.');
      setBusy(false);
    }
  };
  return (
    <div>
      <h1>Practice</h1>
      <p className="small">
        <Link to="/notebook">Your mistake notebook</Link> · <Link to="/history">Past sessions</Link>
      </p>
      <div className="chips" role="group" aria-label="Practice mode">
        {MODES.map(([m, label]) => (
          <button
            key={m}
            className={'chip' + (mode === m ? ' on' : '')}
            aria-pressed={mode === m}
            onClick={() => setMode(m)}
          >
            {label}
          </button>
        ))}
      </div>
      <p className="muted">{MODES.find((m) => m[0] === mode)![2]}</p>
      <div className="card picker">
        {(mode === 'subject' || mode === 'topic') && (
          <label>
            Subject
            <select
              value={subject}
              onChange={(e) => {
                setSubject(e.target.value);
                setTopic('');
              }}
            >
              {subs.data.map((s) => (
                <option key={s.code} value={s.code}>
                  {s.name}
                </option>
              ))}
            </select>
          </label>
        )}
        {mode === 'topic' && (
          <label>
            Topic
            <select value={topic || topics[0]?.code} onChange={(e) => setTopic(e.target.value)}>
              {topics.map((t) => (
                <option key={t.code} value={t.code}>
                  {t.code} {t.name}
                </option>
              ))}
            </select>
          </label>
        )}
        {mode !== 'mock' && (
          <label>
            Number of questions
            <input
              type="number"
              min={1}
              max={200}
              value={countText}
              onChange={(e) => setCountText(e.target.value)}
              onBlur={() => setCountText(String(count))}
            />
          </label>
        )}
        {mode !== 'mock' && mode !== 'mistakes' && (
          <label>
            Difficulty
            <select value={difficulty} onChange={(e) => setDifficulty(e.target.value)}>
              <option value="">Any</option>
              <option value="1">Easy</option>
              <option value="2">Medium</option>
              <option value="3">Hard</option>
            </select>
          </label>
        )}
        {mode !== 'mock' && (
          <label>
            Timer in minutes (optional; answers are then shown after you submit)
            <input
              type="number"
              min={1}
              max={600}
              value={minutes}
              placeholder="No timer"
              onChange={(e) => setMinutes(e.target.value)}
            />
          </label>
        )}
        {err && <ErrorBox msg={err} />}
        <button className="btn" disabled={busy} onClick={() => void go()}>
          {busy ? 'Preparing…' : 'Start'}
        </button>
      </div>
    </div>
  );
}

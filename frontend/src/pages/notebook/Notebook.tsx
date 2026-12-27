import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { ErrorBox, Loading } from '../../components/ui';
import { useAsync } from '../../hooks/useAsync';
import { api, ApiError } from '../../services/api';

const LABEL = {
  wrong: 'Still incorrect',
  recovering: 'Correct after a mistake',
  consistent: 'Consistently correct',
} as const;

export function Notebook() {
  const m = useAsync(() => api.mistakes(), []);
  const nav = useNavigate();
  const [err, setErr] = useState<string | null>(null);
  if (m.loading) return <Loading />;
  if (!m.data) return <ErrorBox msg={m.error ?? 'No data'} retry={m.reload} />;
  const review = async () => {
    try {
      nav(`/session/${(await api.createSession({ mode: 'mistakes', count: 20, label: 'Mistake review' })).id}`);
    } catch (e) {
      setErr(e instanceof ApiError ? e.message : 'Could not start.');
    }
  };
  return (
    <div>
      <h1>Mistake notebook</h1>
      <p className="muted">Questions you missed, with how you are doing on them now.</p>
      {err && <ErrorBox msg={err} />}
      {m.data.length === 0 ? (
        <p className="muted">No mistakes recorded yet.</p>
      ) : (
        <>
          <button className="btn" onClick={() => void review()}>
            Review these questions
          </button>
          <div className="card">
            {m.data.map((x) => (
              <div className="item" key={`${x.hash}-${x.leaf}`}>
                <span>
                  {x.stem.slice(0, 110)}
                  <small>
                    {x.leaf.replaceAll('/', ' › ')} · {x.correct}/{x.attempts} correct
                  </small>
                </span>
                <span
                  className={'badge ' + (x.status === 'wrong' ? 'weak' : x.status === 'consistent' ? 'master' : 'dev')}
                >
                  {LABEL[x.status]}
                </span>
              </div>
            ))}
          </div>
        </>
      )}
    </div>
  );
}

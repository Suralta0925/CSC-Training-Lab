import { Link } from 'react-router-dom';
import { ErrorBox, fmtDate, Loading, pct } from '../../components/ui';
import { useAsync } from '../../hooks/useAsync';
import { api } from '../../services/api';

export function History() {
  const h = useAsync(() => api.history(), []);
  if (h.loading) return <Loading />;
  if (!h.data) return <ErrorBox msg={h.error ?? 'No data'} retry={h.reload} />;
  return (
    <div>
      <h1>Past sessions</h1>
      {h.data.length === 0 ? (
        <p className="muted">No sessions yet. Your practice sessions will be listed here.</p>
      ) : (
        <div className="card scroll">
          <table>
            <thead>
              <tr>
                <th>Date</th>
                <th>Session</th>
                <th className="num">Score</th>
                <th className="num">Accuracy</th>
                <th />
              </tr>
            </thead>
            <tbody>
              {h.data.map((s) => (
                <tr key={s.id}>
                  <td>{fmtDate(s.started_at)}</td>
                  <td>{s.label}</td>
                  <td className="num">{s.submitted_at ? `${s.score}/${s.total}` : '—'}</td>
                  <td className="num">{s.submitted_at && s.total ? pct((s.score ?? 0) / s.total) : 'In progress'}</td>
                  <td>
                    <Link to={`/session/${s.id}`}>{s.submitted_at ? 'Review' : 'Resume'}</Link>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}

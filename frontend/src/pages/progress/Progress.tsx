import { useState } from 'react';
import { Link } from 'react-router-dom';
import { Badge, ErrorBox, Loading, pct } from '../../components/ui';
import { useAsync } from '../../hooks/useAsync';
import { api } from '../../services/api';

export function Progress() {
  const a = useAsync(() => api.analytics(), []);
  const [all, setAll] = useState(false);
  if (a.loading) return <Loading />;
  if (!a.data) return <ErrorBox msg={a.error ?? 'No data'} retry={a.reload} />;
  const d = a.data;
  const rows = all ? d.leaves : d.leaves.slice(0, 15);
  const maxCause = Math.max(1, ...d.error_causes.map((c) => c.count));
  return (
    <div>
      <h1>Progress</h1>
      <p className="small">
        <Link to="/history">Past sessions</Link> · <Link to="/notebook">Mistake notebook</Link>
      </p>
      <div className="stats">
        <div>
          <b>{d.attempts}</b>
          <span>Answered</span>
        </div>
        <div>
          <b>{d.correct}</b>
          <span>Correct</span>
        </div>
        <div>
          <b>{d.attempts - d.correct}</b>
          <span>Incorrect</span>
        </div>
        <div>
          <b>{pct(d.accuracy)}</b>
          <span>Accuracy</span>
        </div>
        <div>
          <b>{pct(d.first_attempt_accuracy)}</b>
          <span>First-attempt accuracy</span>
        </div>
        <div>
          <b>{d.streak}</b>
          <span>Day study streak</span>
        </div>
      </div>
      <div className="card">
        <h2>Accuracy by study day</h2>
        {d.by_day.length === 0 ? (
          <p className="muted">Answer some questions to see your daily accuracy.</p>
        ) : (
          <div className="days" role="list">
            {d.by_day.map((x) => (
              <div key={x.date} role="listitem" title={`${x.date}: ${x.correct} of ${x.total} correct`}>
                <b>{Math.round((x.correct / x.total) * 100)}</b>
                <span style={{ height: Math.max(3, (x.correct / x.total) * 90) }} />
                <small>{x.date.slice(5)}</small>
              </div>
            ))}
          </div>
        )}
      </div>
      <div className="card">
        <h2>By subject</h2>
        {d.by_subject.map((s) => (
          <Link key={s.code} className="item" to={`/subjects/${s.code}`}>
            <span>
              {s.name}
              <small>
                {s.categories_tried} of {s.categories_total} categories tried · {s.attempts} answered
              </small>
            </span>
            <b>{pct(s.accuracy)}</b>
          </Link>
        ))}
      </div>
      {d.error_causes.length > 0 && (
        <div className="card">
          <h2>Why mistakes happen</h2>
          <p className="muted small">From the reflections you saved after wrong answers.</p>
          {d.error_causes.map((c) => (
            <div key={c.category} className="causebar">
              <span>{c.category}</span>
              <div className="bar" role="presentation">
                <span style={{ width: `${(c.count / maxCause) * 100}%` }} />
              </div>
              <b>{c.count}</b>
            </div>
          ))}
        </div>
      )}
      <div className="card">
        <h2>Categories, weakest first</h2>
        <p className="muted small">
          “Not enough practice” means too few answers to judge. Mastered needs at least 6 answers over 2 or more days,
          85% or better on the last 10, and a correct answer on a harder question.
        </p>
        {d.leaves.length === 0 ? (
          <p className="muted">Nothing practiced yet.</p>
        ) : (
          <div className="scroll">
            <table>
              <thead>
                <tr>
                  <th>Category</th>
                  <th>Status</th>
                  <th className="num">Tries</th>
                  <th className="num">Right</th>
                  <th className="num">Wrong</th>
                  <th className="num">Accuracy</th>
                  <th className="num">First try</th>
                  <th className="num">Last 10</th>
                </tr>
              </thead>
              <tbody>
                {rows.map((l) => (
                  <tr key={l.key}>
                    <td>
                      <Link to={`/category?key=${encodeURIComponent(l.key)}`}>{l.name}</Link>
                      <small className="block muted">{l.topic}</small>
                    </td>
                    <td>
                      <Badge code={l.status.code} label={l.status.label} />
                    </td>
                    <td className="num">{l.attempts}</td>
                    <td className="num">{l.correct}</td>
                    <td className="num">{l.wrong}</td>
                    <td className="num">{pct(l.accuracy)}</td>
                    <td className="num">{pct(l.first_attempt_accuracy)}</td>
                    <td className="num">{pct(l.recent)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
        {d.leaves.length > 15 && (
          <button className="btn ghost small-btn" onClick={() => setAll(!all)}>
            {all ? 'Show fewer' : `Show all ${d.leaves.length}`}
          </button>
        )}
      </div>
      <div className="card">
        <h2>About the question bank</h2>
        <p className="small">
          {d.bank.questions.toLocaleString()} stored practice questions across {d.bank.categories} categories, plus
          questions generated fresh on this computer. All are original practice items, not actual CSC questions. Use the
          exam format as published by the Civil Service Commission.
        </p>
      </div>
    </div>
  );
}

import { useState } from 'react';
import { Link } from 'react-router-dom';
import { Badge, ErrorBox, Loading, pct } from '../../components/ui';
import { useAsync } from '../../hooks/useAsync';
import { api } from '../../services/api';
import type { LeafStat } from '../../types/api';

function SkillLink({ l }: { l: LeafStat }) {
  return (
    <Link className="item" to={`/category?key=${encodeURIComponent(l.key)}`}>
      <span>
        {l.name}
        <small>{l.topic}</small>
      </span>
      <Badge code={l.status.code} label={l.status.label} />
    </Link>
  );
}

export function Progress() {
  const a = useAsync(() => api.analytics(), []);
  const [all, setAll] = useState(false);
  if (a.loading) return <Loading />;
  if (!a.data) return <ErrorBox msg={a.error ?? 'No data'} retry={a.reload} />;
  const d = a.data;
  const rows = all ? d.leaves : d.leaves.slice(0, 15);
  const judged = d.leaves.filter((l) => l.attempts >= 3);
  const strong = judged
    .filter((l) => l.status.code === 'master' || (l.recent ?? 0) >= 0.8)
    .slice(-3)
    .reverse();
  const weak = judged.filter((l) => l.status.code !== 'master').slice(0, 3);
  const mastered = d.leaves.filter((l) => l.status.code === 'master').length;
  const milestones = [
    { label: 'Answer your first question', done: d.attempts >= 1 },
    { label: 'Answer 10 questions', done: d.attempts >= 10 },
    { label: 'Answer 50 questions', done: d.attempts >= 50 },
    { label: 'Try 5 different skills', done: d.leaves.length >= 5 },
    { label: 'Study on 3 different days', done: d.by_day.length >= 3 },
    { label: 'Master your first skill', done: mastered >= 1 },
  ];
  const maxCause = Math.max(1, ...d.error_causes.map((c) => c.count));
  return (
    <div>
      <h1>Progress</h1>
      <p className="small">
        <Link to="/history">Past sessions</Link> · <Link to="/notebook">Mistake notebook</Link>
      </p>
      {d.attempts === 0 ? (
        <section className="next">
          <h2>Nothing to show yet</h2>
          <p>Answer a few questions and this page will tell you what you are good at and what to work on next.</p>
          <Link className="btn big" to="/practice">
            Start practice
          </Link>
        </section>
      ) : (
        <p className="summary">
          You have answered <b>{d.attempts}</b> question{d.attempts === 1 ? '' : 's'} and got <b>{pct(d.accuracy)}</b>{' '}
          right so far.
          {strong[0] && (
            <>
              {' '}
              You are doing best in <b>{strong[0].name}</b>.
            </>
          )}
          {weak[0] && (
            <>
              {' '}
              <b>{weak[0].name}</b> would help most to practice next.
            </>
          )}
        </p>
      )}
      <div className="stats">
        <div>
          <b>{d.attempts}</b>
          <span>Questions answered</span>
        </div>
        <div>
          <b>{pct(d.accuracy)}</b>
          <span>Correct so far</span>
        </div>
        <div>
          <b>{pct(d.first_attempt_accuracy)}</b>
          <span>Right on the first try</span>
        </div>
        <div>
          <b>{d.due_for_review}</b>
          <span>Mistakes to revisit</span>
        </div>
        {d.streak >= 2 && (
          <div>
            <b>{d.streak}</b>
            <span>Days in a row</span>
          </div>
        )}
      </div>
      {(strong.length > 0 || weak.length > 0) && (
        <div className="two">
          <div className="card">
            <h2>Strengths</h2>
            {strong.length === 0 ? (
              <p className="muted">Strong skills show up after a few more answers.</p>
            ) : (
              strong.map((l) => <SkillLink key={l.key} l={l} />)
            )}
          </div>
          <div className="card">
            <h2>Worth practicing next</h2>
            {weak.length === 0 ? (
              <p className="muted">Nothing stands out. Keep practicing across topics.</p>
            ) : (
              weak.map((l) => <SkillLink key={l.key} l={l} />)
            )}
          </div>
        </div>
      )}
      <section className="card" aria-labelledby="ms-h">
        <h2 id="ms-h">Milestones</h2>
        <ul className="milestones">
          {milestones.map((m) => (
            <li key={m.label} className={m.done ? 'done' : ''}>
              <span aria-hidden="true">{m.done ? '✓' : '○'}</span>
              {m.label}
              <span className="sr-only">{m.done ? ' (reached)' : ' (not yet)'}</span>
            </li>
          ))}
        </ul>
      </section>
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
                {s.categories_tried} of {s.categories_total} skills tried · {s.attempts} answered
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
        <h2>All skills, weakest first</h2>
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
                  <th>Skill</th>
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
          {d.bank.questions.toLocaleString()} stored practice questions across {d.bank.categories} skills, plus
          questions generated fresh on this computer. All are original practice items, not actual CSC questions. Use the
          exam format as published by the Civil Service Commission.
        </p>
      </div>
    </div>
  );
}

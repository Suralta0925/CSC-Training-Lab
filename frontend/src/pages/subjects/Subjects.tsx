import { useState } from 'react';
import { Link, useNavigate, useParams } from 'react-router-dom';
import { useLesson } from '../../components/Lesson';
import { Badge, ErrorBox, Loading } from '../../components/ui';
import { useAsync } from '../../hooks/useAsync';
import { api, ApiError } from '../../services/api';

export function Subjects() {
  const subs = useAsync(() => api.subjects(), []);
  const progress = useAsync(() => api.progress(), []);
  if (subs.loading) return <Loading />;
  if (!subs.data) return <ErrorBox msg={subs.error ?? 'No data'} retry={subs.reload} />;
  const tried = progress.data?.leaves ?? {};
  return (
    <div>
      <h1>Learn</h1>
      <p className="muted">
        Pick any subject, in any order. Each skill has a short lesson and practice questions that explain every answer.
      </p>
      <ul className="subjlist">
        {subs.data.map((s) => {
          const keys = s.topics.flatMap((t) => t.leaves.map((l) => l.key));
          const done = keys.filter((k) => tried[k]).length;
          const lessons = s.topics.reduce((n, t) => n + t.leaves.filter((l) => l.lesson).length, 0);
          return (
            <li key={s.code}>
              <Link to={`/subjects/${s.code}`}>
                <span className="name">{s.name}</span>
                <span className="small muted">
                  {s.topics.length} topics · {keys.length} skills · {lessons} with a lesson
                  {done > 0 ? ` · ${done} tried` : ''}
                </span>
                <span className="small muted wide">{s.description}</span>
              </Link>
            </li>
          );
        })}
      </ul>
    </div>
  );
}

/** One component serves all four subjects; their structure is identical and driven by the API. */
export function SubjectPage() {
  const code = useParams().code;
  const subs = useAsync(() => api.subjects(), []);
  const progress = useAsync(() => api.progress(), []);
  const nav = useNavigate();
  const lesson = useLesson();
  const [open, setOpen] = useState<string | null>(null);
  const [q, setQ] = useState('');
  const [err, setErr] = useState<string | null>(null);
  if (subs.loading) return <Loading />;
  const subject = subs.data?.find((s) => s.code === code);
  if (!subject) return <ErrorBox msg={subs.error ?? 'Subject not found.'} retry={subs.reload} />;
  const start = async (body: Parameters<typeof api.createSession>[0]) => {
    setErr(null);
    try {
      nav(`/session/${(await api.createSession(body)).id}`);
    } catch (e) {
      setErr(e instanceof ApiError ? e.message : 'Could not start.');
    }
  };
  const status = progress.data?.leaves ?? {};
  return (
    <div>
      <p className="crumbs">
        <Link to="/subjects">Learn</Link> › {subject.name}
      </p>
      <h1>{subject.name}</h1>
      <p className="muted">{subject.description}</p>
      {err && <ErrorBox msg={err} />}
      <div className="row">
        <button
          className="btn"
          onClick={() =>
            void start({ mode: 'subject', subject_code: subject.code, count: 20, label: `${subject.name} quiz` })
          }
        >
          Whole-subject quiz (20)
        </button>
        <input
          type="search"
          aria-label="Find a skill"
          placeholder="Find a skill…"
          autoComplete="off"
          spellCheck={false}
          name="skill-filter"
          value={q}
          onChange={(e) => setQ(e.target.value)}
        />
      </div>
      {q &&
        !subject.topics.some((t) =>
          t.leaves.some((l) => (l.name + ' ' + (l.group ?? '')).toLowerCase().includes(q.toLowerCase())),
        ) && (
          <p role="status" className="muted">
            No skill matches “{q}”. Try a shorter word, or use Search lessons for formulas and keywords.
          </p>
        )}
      {subject.topics.map((t) => {
        const leaves = t.leaves.filter(
          (l) => !q || (l.name + ' ' + (l.group ?? '')).toLowerCase().includes(q.toLowerCase()),
        );
        if (!leaves.length) return null;
        const isOpen = (open ?? subject.topics[0]?.code) === t.code || !!q;
        return (
          <div className="card" key={t.code}>
            <button className="expand" aria-expanded={isOpen} onClick={() => setOpen(isOpen ? '' : t.code)}>
              <h2>
                {t.code} {t.name}
              </h2>
              <i>{isOpen ? '−' : '+'}</i>
            </button>
            {isOpen && (
              <>
                <button
                  className="btn ghost small-btn"
                  onClick={() => void start({ mode: 'topic', topic_code: t.code, count: 10, label: t.name })}
                >
                  Practice this whole topic (10 questions)
                </button>
                {leaves.map((l) => {
                  const st = status[l.key];
                  return (
                    <div className="leafrow" key={l.key}>
                      <span>
                        {l.group ? l.group + ' › ' : ''}
                        {l.name}
                      </span>
                      <span className="row">
                        {st ? <Badge code={st.code} label={st.label} /> : <span className="small muted">New</span>}
                        {l.lesson ? (
                          <button
                            type="button"
                            className="btn ghost small-btn"
                            aria-label={`Learn about ${l.name}`}
                            onClick={() => lesson.open(l.key)}
                          >
                            Lesson
                          </button>
                        ) : (
                          <span className="small muted">Lesson soon</span>
                        )}
                        <Link className="btn ghost small-btn" to={`/category?key=${encodeURIComponent(l.key)}`}>
                          Practice
                        </Link>
                      </span>
                    </div>
                  );
                })}
              </>
            )}
          </div>
        );
      })}
    </div>
  );
}

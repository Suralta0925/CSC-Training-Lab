import { useState } from 'react';
import { Link, useNavigate, useParams } from 'react-router-dom';
import { HelpButton } from '../../components/Lesson';
import { Badge, ErrorBox, Loading } from '../../components/ui';
import { useAsync } from '../../hooks/useAsync';
import { api, ApiError } from '../../services/api';

export function Subjects() {
  const subs = useAsync(() => api.subjects(), []);
  if (subs.loading) return <Loading />;
  if (!subs.data) return <ErrorBox msg={subs.error ?? 'No data'} retry={subs.reload} />;
  return (
    <div>
      <h1>Subjects</h1>
      <p className="muted">Every topic is open. Pick any one, in any order.</p>
      <div className="cards">
        {subs.data.map((s) => (
          <Link key={s.code} to={`/subjects/${s.code}`} className="card subject">
            <h3>{s.name}</h3>
            <p className="small muted">{s.description}</p>
            <p className="small">
              {s.topics.length} topics · {s.topics.reduce((n, t) => n + t.leaves.length, 0)} categories
            </p>
          </Link>
        ))}
      </div>
    </div>
  );
}

/** One component serves all four subjects; their structure is identical and driven by the API. */
export function SubjectPage() {
  const code = useParams().code;
  const subs = useAsync(() => api.subjects(), []);
  const progress = useAsync(() => api.progress(), []);
  const nav = useNavigate();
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
        <Link to="/subjects">Subjects</Link> › {subject.name}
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
          aria-label="Filter categories"
          placeholder="Filter categories"
          value={q}
          onChange={(e) => setQ(e.target.value)}
        />
      </div>
      {subject.topics.map((t) => {
        const leaves = t.leaves.filter(
          (l) => !q || (l.name + ' ' + (l.group ?? '')).toLowerCase().includes(q.toLowerCase()),
        );
        if (!leaves.length) return null;
        const isOpen = open === t.code || !!q;
        return (
          <div className="card" key={t.code}>
            <button className="expand" aria-expanded={isOpen} onClick={() => setOpen(isOpen ? null : t.code)}>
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
                  Practice this whole topic (10)
                </button>
                {leaves.map((l) => {
                  const st = status[l.key];
                  return (
                    <div className="leafrow" key={l.key}>
                      <span>
                        {l.group ? l.group + ' › ' : ''}
                        {l.name}
                        {l.generated && <span className="tag-ml">generated</span>}
                        <small>{l.curated} stored questions</small>
                      </span>
                      <span className="row">
                        <HelpButton leafKey={l.key} name={l.name} />
                        {st && <Badge code={st.code} label={st.label} />}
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

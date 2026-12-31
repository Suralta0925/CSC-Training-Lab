import { createContext, useCallback, useContext, useEffect, useRef, useState, type ReactNode } from 'react';
import { useAsync } from '../hooks/useAsync';
import { api } from '../services/api';
import type { ConceptRef, Lesson, LessonHit } from '../types/api';
import { ErrorBox, Loading } from './ui';

const Ctx = createContext<{ open: (leafKey?: string) => void }>({ open: () => undefined });
export const useLesson = () => useContext(Ctx);

/** Holds the open/closed state of the learning panel so any page can open it for a concept. */
export function LessonProvider({ children }: { children: ReactNode }) {
  const [state, setState] = useState<{ key: string | null } | null>(null);
  const open = useCallback((leafKey?: string) => setState({ key: leafKey ?? null }), []);
  return (
    <Ctx.Provider value={{ open }}>
      {children}
      {state && <LessonPanel initialKey={state.key} onClose={() => setState(null)} />}
    </Ctx.Provider>
  );
}

/** The "?" button beside a concept. */
export function HelpButton({ leafKey, name }: { leafKey: string; name: string }) {
  const { open } = useLesson();
  return (
    <button
      type="button"
      className="helpbtn"
      aria-label={`Learn about ${name}`}
      title={`Learn about ${name}`}
      onClick={() => open(leafKey)}
    >
      ?
    </button>
  );
}

function Refs({ title, items, go }: { title: string; items: ConceptRef[]; go: (k: string) => void }) {
  if (!items.length) return null;
  return (
    <section>
      <h3>{title}</h3>
      <ul className="reflist">
        {items.map((r) => (
          <li key={r.leaf_key}>
            <button type="button" className="link" onClick={() => go(r.leaf_key)}>
              {r.group ? `${r.group} › ` : ''}
              {r.name}
            </button>
            {!r.has_lesson && <small>No lesson yet</small>}
          </li>
        ))}
      </ul>
    </section>
  );
}

function Exercise({ problem, hint, answer }: { problem: string; hint: string; answer: string }) {
  const [shown, setShown] = useState(false);
  return (
    <li>
      <p>{problem}</p>
      <p className="muted small">Hint: {hint}</p>
      <button type="button" className="btn ghost small-btn" aria-expanded={shown} onClick={() => setShown((s) => !s)}>
        {shown ? 'Hide answer' : 'Show answer'}
      </button>
      {shown && (
        <p className="exans">
          Answer: <b>{answer}</b>
        </p>
      )}
    </li>
  );
}

function LessonBody({ lesson, go }: { lesson: Lesson; go: (k: string) => void }) {
  return (
    <div className="lesson">
      <p className="lead">{lesson.overview}</p>
      <section>
        <h3>What it means</h3>
        <p>{lesson.definition}</p>
        {lesson.when && (
          <p>
            <b>When to use it:</b> {lesson.when}
          </p>
        )}
      </section>
      <Refs title="Know this first" items={lesson.prerequisites} go={go} />
      <section>
        <h3>Underlying principles</h3>
        <ul>
          {lesson.principles.map((p, i) => (
            <li key={i}>{p}</li>
          ))}
        </ul>
      </section>
      {!!lesson.formulas?.length && (
        <section>
          <h3>Formulas</h3>
          <dl className="formulas">
            {lesson.formulas.map((f) => (
              <div key={f.name}>
                <dt>{f.name}</dt>
                <dd>
                  <code>{f.expr}</code>
                  {f.note && <small>{f.note}</small>}
                </dd>
              </div>
            ))}
          </dl>
        </section>
      )}
      <section>
        <h3>How to solve it</h3>
        <ol>
          {lesson.steps.map((p, i) => (
            <li key={i}>{p}</li>
          ))}
        </ol>
      </section>
      <section>
        <h3>Worked examples</h3>
        {lesson.examples.map((e, i) => (
          <div className="example" key={i}>
            <p>
              <b>{e.problem}</b>
            </p>
            <ol>
              {e.steps.map((s, j) => (
                <li key={j}>{s}</li>
              ))}
            </ol>
            <p className="exans">
              Answer: <b>{e.answer}</b>
            </p>
          </div>
        ))}
      </section>
      {!!lesson.alternatives?.length && (
        <section>
          <h3>Another way</h3>
          <ul>
            {lesson.alternatives.map((p, i) => (
              <li key={i}>{p}</li>
            ))}
          </ul>
        </section>
      )}
      <section>
        <h3>Common mistakes</h3>
        <ul>
          {lesson.mistakes.map((p, i) => (
            <li key={i}>{p}</li>
          ))}
        </ul>
      </section>
      <section>
        <h3>Try it yourself</h3>
        <ol>
          {lesson.exercises.map((x, i) => (
            <Exercise key={i} {...x} />
          ))}
        </ol>
      </section>
      <Refs title="Related concepts" items={lesson.related} go={go} />
      <p className="muted small">
        {lesson.status === 'reviewed'
          ? 'Reviewed lesson.'
          : 'Written for this app and checked by calculation. Not yet reviewed by a teacher.'}
      </p>
    </div>
  );
}

function Search({ go }: { go: (k: string) => void }) {
  const [q, setQ] = useState('');
  const [hits, setHits] = useState<LessonHit[] | null>(null);
  const [err, setErr] = useState<string | null>(null);
  useEffect(() => {
    if (!q.trim()) {
      setHits(null);
      setErr(null);
      return;
    }
    let live = true;
    const t = setTimeout(() => {
      api
        .lessonSearch(q.trim())
        .then((h) => {
          if (live) {
            setHits(h);
            setErr(null);
          }
        })
        .catch(() => {
          if (live)
            setErr('Search is not working right now. Check that CSC Training Lab is still running, then try again.');
        });
    }, 200);
    return () => {
      live = false;
      clearTimeout(t);
    };
  }, [q]);
  return (
    <div className="lsearch">
      <label className="sr" htmlFor="lesson-search">
        Search concepts, formulas and keywords
      </label>
      <input
        id="lesson-search"
        type="search"
        placeholder="Search concepts, formulas, keywords…"
        autoComplete="off"
        spellCheck={false}
        name="lesson-search"
        value={q}
        onChange={(e) => setQ(e.target.value)}
      />
      {err && (
        <p className="bad-text small" role="alert">
          {err}
        </p>
      )}
      {hits &&
        (hits.length === 0 ? (
          <p className="muted small" role="status">
            Nothing found for “{q}”.
          </p>
        ) : (
          <ul className="hits" aria-label="Search results">
            {hits.map((h) => (
              <li key={h.leaf_key}>
                <button type="button" className="link" onClick={() => go(h.leaf_key)}>
                  {h.title}
                </button>
                <small>
                  {h.topic}
                  {h.has_lesson ? '' : ' · no lesson yet'}
                </small>
              </li>
            ))}
          </ul>
        ))}
    </div>
  );
}

/** What to open when nothing is typed: skills the student is working on, then a few ways in. */
function Suggestions({ go }: { go: (k: string) => void }) {
  const a = useAsync(() => api.analytics(), []);
  const weak = (a.data?.leaves ?? []).filter((l) => l.attempts >= 3 && l.status.code !== 'master').slice(0, 4);
  const recent = (a.data?.recent_leaves ?? []).slice(0, 4);
  const list = (title: string, items: { key: string; name: string; topic: string }[]) =>
    items.length > 0 && (
      <section>
        <h3 className="eyebrow">{title}</h3>
        <ul className="suggest">
          {items.map((l) => (
            <li key={l.key}>
              <button type="button" onClick={() => go(l.key)}>
                {l.name}
                <small>{l.topic}</small>
              </button>
            </li>
          ))}
        </ul>
      </section>
    );
  return (
    <div>
      <p className="muted">
        Type a word such as “percent”, “synonym” or “syllogism”, or open the ? beside any skill. Start with these:
      </p>
      {list('Skills that need work', weak)}
      {list('Recently practiced', recent)}
    </div>
  );
}

function LessonPanel({ initialKey, onClose }: { initialKey: string | null; onClose: () => void }) {
  const [key, setKey] = useState<string | null>(initialKey);
  const data = useAsync(() => (key ? api.lesson(key) : Promise.resolve(null)), [key]);
  const closeRef = useRef<HTMLButtonElement>(null);
  const scroller = useRef<HTMLDivElement>(null);
  useEffect(() => {
    const before = document.activeElement as HTMLElement | null;
    closeRef.current?.focus();
    const esc = (e: KeyboardEvent) => {
      if (e.key === 'Escape') onClose();
    };
    document.addEventListener('keydown', esc);
    return () => {
      document.removeEventListener('keydown', esc);
      before?.focus?.();
    };
  }, [onClose]);
  useEffect(() => {
    scroller.current?.scrollTo?.({ top: 0 });
  }, [key]);
  const d = data.data;
  return (
    <div className="panel-wrap">
      <div className="panel-back" onClick={onClose} aria-hidden="true" />
      <aside className="panel" role="dialog" aria-modal="true" aria-labelledby="panel-title">
        <header>
          <h2 id="panel-title">{d?.leaf ? d.leaf.name : 'Learn'}</h2>
          <button ref={closeRef} type="button" className="btn ghost small-btn" onClick={onClose}>
            Close
          </button>
        </header>
        <div className="panel-body" ref={scroller}>
          <Search go={setKey} />
          {key && data.loading && <Loading />}
          {key && data.error && <ErrorBox msg={data.error} retry={data.reload} />}
          {!key && <Suggestions go={setKey} />}
          {d && !d.lesson && (
            <div className="notice" role="status">
              <p>
                <b>No lesson has been written for “{d.leaf.name}” yet.</b>
              </p>
              <p className="small">You can still practice it. Lessons are being added one topic at a time.</p>
            </div>
          )}
          {d?.lesson && (
            <>
              {d.lesson.covers.length > 1 && (
                <p className="muted small">
                  This lesson also covers:{' '}
                  {d.lesson.covers
                    .filter((c) => c.leaf_key !== d.leaf.leaf_key)
                    .map((c) => (c.group ? `${c.group} › ` : '') + c.name)
                    .join(', ')}
                  .
                </p>
              )}
              <LessonBody lesson={d.lesson} go={setKey} />
            </>
          )}
        </div>
      </aside>
    </div>
  );
}

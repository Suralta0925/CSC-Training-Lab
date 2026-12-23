import { SUBJECTS, LEAF } from './bank.js';
import { computeStats, applyAttempt, makeQuiz, questionOf, snapshot, shuffle } from './engine.js';
import { loadLocal, connect, save, merge, empty, validate } from './store.js';
import { Runner } from './quiz.jsx';
import { Dashboard, Subjects, Subject, Leaf, Practice, Notebook, Progress } from './pages.jsx';

const NAV = [['dashboard', 'Dashboard'], ['subjects', 'Subjects'], ['practice', 'Practice'], ['notebook', 'Mistake Notebook'], ['progress', 'Progress']];
const SAVE = { loading: ['Connecting to saved progress…', ''], cloud: ['Saved to your Claude account', 'ok-text'], local: ['Saved in this browser only. Export a backup.', 'warn-text'], none: ['Not being saved. Export before closing.', 'bad-text'], error: ['Account save failed. Export a backup.', 'bad-text'], full: ['Account storage is full. Export a backup.', 'bad-text'] };

function DataTools({ state, replace, status }) {
  const [dl, setDl] = React.useState(null), [text, setText] = React.useState(''), [msg, setMsg] = React.useState(''), [pending, setPending] = React.useState(null), [reset, setReset] = React.useState(false), [paste, setPaste] = React.useState('');
  React.useEffect(() => { window.claude?.use?.('downloads').then(d => setDl(() => d), () => {}); }, []);
  const payload = () => JSON.stringify({ app: 'csc-training-lab', v: 1, exportedAt: new Date().toISOString(), recs: state.recs, sessions: state.sessions, prefs: state.prefs });
  const exportIt = async () => {
    const data = payload();
    if (dl) { try { await dl.save({ filename: `csc-progress-${new Date().toISOString().slice(0, 10)}.json`, data }); setMsg('Backup file saved.'); return; } catch (e) { if (e?.code === 'declined') { setMsg('Export cancelled.'); return; } } }
    setText(data);
    try { await navigator.clipboard.writeText(data); setMsg('Backup copied to the clipboard. Paste it into a file ending in .json.'); } catch { setMsg('Select all the text below and copy it into a file ending in .json.'); }
  };
  const load = raw => { try { const d = validate(raw); setPending(d); setMsg(''); } catch (e) { setPending(null); setMsg(e.message); } };
  return <div className="card"><h2>Your data</h2><p className={'small ' + SAVE[status][1]}>{SAVE[status][0]}</p>
    <div className="row"><button className="btn" onClick={exportIt}>Export progress (JSON)</button>
      <label className="btn ghost">Import a file<input id="import-file" type="file" accept=".json,application/json" hidden onChange={e => { const f = e.target.files[0]; if (f) f.text().then(load); e.target.value = ''; }} /></label></div>
    <details><summary>Or paste exported text</summary><textarea id="import-paste" rows="3" value={paste} onChange={e => setPaste(e.target.value)} /><button className="btn ghost" disabled={!paste.trim()} onClick={() => load(paste)}>Check pasted data</button></details>
    {msg && <p role="status">{msg}</p>}
    {text && <textarea id="export-text" readOnly rows="4" value={text} onFocus={e => e.target.select()} />}
    {pending && <div className="confirm"><p>This file has {Object.keys(pending.recs).length} question records and {pending.sessions.length} quizzes. You currently have {Object.keys(state.recs).length} records.</p><div className="row">
      <button className="btn" onClick={() => { replace(merge(state, { ...pending, resetAt: 0 })); setPending(null); setMsg('Imported and merged.'); }}>Merge (keep the newer of each)</button>
      <button className="btn danger" onClick={() => { const now = Date.now(); const recs = Object.fromEntries(Object.entries(pending.recs).map(([k, r]) => [k, { ...r, m: now + 1 }])); replace({ ...empty(), recs, sessions: pending.sessions.map((s, i) => ({ ...s, ts: s.ts })), prefs: pending.prefs, resetAt: now }); setPending(null); setMsg('Current progress replaced.'); }}>Replace my current progress</button>
      <button className="btn ghost" onClick={() => setPending(null)}>Cancel</button></div></div>}
    <hr />
    {reset ? <div className="confirm"><p>This permanently deletes all answers, mistakes, reflections and bookmarks.</p><div className="row"><button className="btn danger" onClick={() => { replace({ ...empty(), resetAt: Date.now() }); setReset(false); setMsg('Progress reset.'); }}>Delete everything</button><button className="btn ghost" onClick={() => setReset(false)}>Cancel</button></div></div>
      : <button className="btn ghost" onClick={() => setReset(true)}>Reset progress…</button>}
  </div>;
}

function App() {
  const [state, setState] = React.useState(loadLocal);
  const [status, setStatus] = React.useState('loading');
  const [stack, setStack] = React.useState([{ name: 'dashboard' }]);
  const [blocked, setBlocked] = React.useState(null);
  const ref = React.useRef(state);
  const update = fn => { const next = fn(ref.current); ref.current = next; setState(next); save(next, setStatus); };
  React.useEffect(() => { connect(ref.current, setStatus).then(m => { if (m) { update(cur => merge(cur, m)); setStatus('cloud'); } else { setStatus('local'); save(ref.current, setStatus); } }); }, []);
  const view = stack[stack.length - 1];
  const go = v => { setStack(s => (NAV.some(n => n[0] === v.name) ? [v] : [...s, v])); window.scrollTo(0, 0); };
  const st = React.useMemo(() => computeStats(state.recs), [state.recs]);
  const quiz = state.active;
  const setQuiz = (q, s = ref.current) => ({ ...s, active: q, activeAt: Date.now() });
  const answer = (s, q, chosen) => ({ ...s, recs: { ...s.recs, [q.id]: applyAttempt(s.recs[q.id], q, chosen) } });
  const launch = o => { const q = makeQuiz(o); update(s => setQuiz(q, s)); setBlocked(null); go({ name: 'quiz' }); };
  const api = {
    rec: id => ref.current.recs[id],
    start: o => { if (!o.questions.length) return; const a = ref.current.active; if (a && !a.done && a.ans.some(x => x != null)) { setBlocked(o); window.scrollTo(0, 0); } else launch(o); },
    review: (test, label) => api.start({ mode: 'mistakes', label, questions: shuffle(Object.entries(ref.current.recs).filter(([, r]) => test(r))).slice(0, 30).map(([id, r]) => questionOf(id, r)).filter(Boolean) }),
    patch: p => update(s => setQuiz({ ...s.active, ...p }, s)),
    check: () => update(s => { const a = s.active, i = a.i; if (a.checked[i] || a.ans[i] == null) return s; const c = a.checked.slice(); c[i] = true; return setQuiz({ ...a, checked: c }, answer(s, a.items[i], a.ans[i])); }),
    finish: () => update(s => {
      const a = s.active; if (!a || a.done) return s; let n = s;
      a.items.forEach((q, i) => { if (a.ans[i] != null && !a.checked[i]) n = answer(n, q, a.ans[i]); });
      const correct = a.items.filter((q, i) => a.ans[i] === q.ans).length, at = Date.now();
      n = { ...n, sessions: [...n.sessions, { ts: at, label: a.label, mode: a.mode, n: a.items.length, correct }].slice(-200) };
      return setQuiz({ ...a, done: { correct, unanswered: a.ans.filter(x => x == null).length, at }, checked: a.ans.map(x => x != null) }, n);
    }),
    discard: () => { update(s => setQuiz(null, s)); go({ name: 'dashboard' }); },
    reflect: (id, refl) => update(s => ({ ...s, recs: { ...s.recs, [id]: { ...s.recs[id], refl, m: Date.now() } } })),
    bookmark: q => update(s => { const r = s.recs[q.id] || { leaf: q.leaf, d: q.d, n: 0, c: 0, w: 0, first: 0, streak: 0, days: [], hist: [], due: null }; return { ...s, recs: { ...s.recs, [q.id]: { ...r, bm: !r.bm, snap: r.snap || snapshot(q), m: Date.now() } } }; }),
    prefs: p => update(s => ({ ...s, prefs: { ...s.prefs, ...p } })),
  };
  const crumbs = [];
  if (view.name === 'subject') crumbs.push(['Subjects', { name: 'subjects' }], [SUBJECTS.find(s => s.id === view.id).name]);
  if (view.name === 'leaf') { const l = LEAF[view.key], s = SUBJECTS.find(x => x.id === l.subject); crumbs.push(['Subjects', { name: 'subjects' }], [s.name, { name: 'subject', id: s.id }], [l.topicName], [l.name]); }
  if (view.name === 'quiz') crumbs.push(['Practice', { name: 'practice' }], [quiz?.label || 'Quiz']);
  const section = view.name === 'subject' || view.name === 'leaf' ? 'subjects' : view.name === 'quiz' ? 'practice' : view.name;
  const common = { st, state, go, api };
  let page;
  if (view.name === 'quiz') page = quiz ? <Runner key={quiz.started} quiz={quiz} api={api} go={go} /> : <div><p>No quiz is in progress.</p><button className="btn" onClick={() => go({ name: 'practice' })}>Choose a practice</button></div>;
  else if (view.name === 'subjects') page = <Subjects {...common} />;
  else if (view.name === 'subject') page = <Subject key={view.id} id={view.id} {...common} />;
  else if (view.name === 'leaf') page = <Leaf key={view.key} k={view.key} {...common} />;
  else if (view.name === 'practice') page = <Practice {...common} />;
  else if (view.name === 'notebook') page = <Notebook {...common} />;
  else if (view.name === 'progress') page = <Progress {...common} tools={<DataTools state={state} status={status} replace={n => update(() => ({ ...n, activeAt: Date.now() }))} />} />;
  else page = <Dashboard {...common} />;
  return <div className="shell">
    <nav><div className="brand">CSC Training Lab</div><div className="links">{NAV.map(([k, t]) => <button key={k} className={section === k ? 'on' : ''} aria-current={section === k ? 'page' : undefined} onClick={() => go({ name: k })}>{t}</button>)}</div>
      <button className={'savestate ' + SAVE[status][1]} onClick={() => go({ name: 'progress' })}>{SAVE[status][0]}</button></nav>
    <main>
      {stack.length > 1 && <button className="link" onClick={() => setStack(s => s.slice(0, -1))}>← Back</button>}
      {crumbs.length > 0 && <div className="crumbs">{crumbs.map(([t, v], i) => <span key={i}>{i > 0 && ' › '}{v ? <button className="link" onClick={() => go(v)}>{t}</button> : t}</span>)}</div>}
      {blocked && <div className="confirm" role="alertdialog"><p>You have an unfinished quiz: <b>{quiz?.label}</b>. Starting a new one discards it. Answers you already checked stay recorded.</p><div className="row"><button className="btn" onClick={() => { setBlocked(null); go({ name: 'quiz' }); }}>Resume it</button><button className="btn danger" onClick={() => launch(blocked)}>Discard and start new</button><button className="btn ghost" onClick={() => setBlocked(null)}>Cancel</button></div></div>}
      {quiz && !quiz.done && view.name !== 'quiz' && !blocked && <div className="resume"><span>Quiz in progress: {quiz.label}{quiz.endsAt ? ' (timer running)' : ''}</span><button className="btn small-btn" onClick={() => go({ name: 'quiz' })}>Resume</button></div>}
      {page}
    </main>
  </div>;
}
ReactDOM.createRoot(document.getElementById('root')).render(<App />);

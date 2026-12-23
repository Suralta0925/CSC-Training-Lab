import { Content, Stimulus } from './visuals.jsx';
import { LEAF, similar, isGenerated } from './bank.js';
import { CATS, present } from './engine.js';
const L = 'ABCD', DIFF = ['', 'Easy', 'Intermediate', 'Difficult'];
export const path = key => { const l = LEAF[key]; return l ? [l.topicName, l.group, l.name].filter(Boolean).join(' › ') : key; };

export function Reflection({ id, rec, onSave }) {
  const f = rec?.refl || {};
  const [cats, setCats] = React.useState(f.cats || []);
  const [t, setT] = React.useState({ why: f.why || '', concept: f.concept || '', remember: f.remember || '' });
  const [saved, setSaved] = React.useState(false);
  const toggle = c => { setSaved(false); setCats(cats.includes(c) ? cats.filter(x => x !== c) : [...cats, c]); };
  const field = (k, label) => <label key={k}>{label}<textarea id={`${k}-${id}`} rows="2" value={t[k]} onChange={e => { setSaved(false); setT({ ...t, [k]: e.target.value }); }} /></label>;
  return <div className="reflect">
    <h4>What kind of mistake was this?</h4>
    <div className="chips">{CATS.map(c => <button key={c} className={'chip' + (cats.includes(c) ? ' on' : '')} aria-pressed={cats.includes(c)} onClick={() => toggle(c)}>{c}</button>)}</div>
    {field('why', 'Why did I get this wrong? (optional)')}
    {field('concept', 'What concept did I misunderstand?')}
    {field('remember', 'What should I remember next time?')}
    <div className="row"><button className="btn" onClick={() => { onSave(id, { cats, ...t, ts: Date.now() }); setSaved(true); }}>Save reflection</button>{saved && <span className="ok-text">Reflection saved</span>}</div>
  </div>;
}

export function Feedback({ q, chosen, go }) {
  const ok = chosen === q.ans;
  return <div className={'feedback ' + (ok ? 'good' : 'bad')}>
    <h3>{ok ? 'Correct' : chosen == null ? 'Not answered' : 'Not yet. This one is worth learning.'}</h3>
    <p><b>Correct answer: {L[q.ans]}.</b> <Content v={q.options[q.ans]} /></p>
    <p>{q.why[q.ans]}</p>
    {q.steps && <><h4>Solution</h4><ol>{q.steps.map((s, i) => <li key={i}>{s}</li>)}</ol></>}
    <h4>Why the other options are wrong</h4>
    <ul className="whys">{q.options.map((o, i) => i === q.ans ? null : <li key={i} className={i === chosen ? 'mine' : ''}><b>{L[i]}.</b> <Content v={o} />{i === chosen && <em> (your answer)</em>}<div>{q.why[i]}</div></li>)}</ul>
    <dl><dt>Concept tested</dt><dd>{q.concept}</dd><dt>Remember</dt><dd>{q.tip}</dd><dt>Review</dt><dd><button className="link" onClick={() => go({ name: 'leaf', key: q.leaf })}>{path(q.leaf)}</button></dd>
      {q.ref && <><dt>Source</dt><dd>{q.url ? <a href={q.url} target="_blank" rel="noreferrer">{q.ref}</a> : q.ref}</dd></>}
      {q.note && <><dt>May change</dt><dd>{q.note}</dd></>}</dl>
  </div>;
}

export function Runner({ quiz, api, go }) {
  const { items, i, ans, checked, marked, exam, done } = quiz;
  const [confirm, setConfirm] = React.useState(false);
  const [now, setNow] = React.useState(Date.now());
  const [grid, setGrid] = React.useState(false);
  React.useEffect(() => { if (!quiz.endsAt || done) return; const t = setInterval(() => setNow(Date.now()), 1000); return () => clearInterval(t); }, [quiz.endsAt, done]);
  React.useEffect(() => { if (quiz.endsAt && !done && now >= quiz.endsAt) api.finish(); }, [now]);
  if (done) return <Results quiz={quiz} api={api} go={go} />;
  const q = items[i], sel = ans[i], shown = !exam && checked[i];
  const unanswered = ans.filter((a, k) => (exam ? a == null : !checked[k])).length;
  const left = Math.max(0, Math.floor((quiz.endsAt - now) / 1000));
  const clock = `${Math.floor(left / 3600)}:${String(Math.floor(left / 60) % 60).padStart(2, '0')}:${String(left % 60).padStart(2, '0')}`;
  const move = k => { api.patch({ i: Math.max(0, Math.min(items.length - 1, k)) }); setConfirm(false); window.scrollTo(0, 0); };
  const choose = k => { if (shown) return; const a = ans.slice(); a[i] = k; api.patch({ ans: a }); };
  const mark = () => { const m = marked.slice(); m[i] = !m[i]; api.patch({ marked: m }); };
  const covered = new Set(items.map(x => LEAF[x.leaf]?.topic)).size;
  return <div className="runner">
    <div className="qhead">
      <div><h1>{quiz.label}</h1><p className="muted">Question {i + 1} of {items.length} · {covered} topic{covered > 1 ? 's' : ''} covered{!exam && ` · ${checked.filter(Boolean).length} checked`}</p></div>
      {quiz.endsAt > 0 && <div className={'timer' + (left < 600 ? ' low' : '')} role="timer">{clock}</div>}
    </div>
    <div className="bar"><span style={{ width: `${((items.length - unanswered) / items.length) * 100}%` }} /></div>
    <div className="card">
      <p className="muted small">{path(q.leaf)}{!exam && ' · ' + DIFF[q.d]}</p>
      <Stimulus q={q} />
      <p className="stem">{q.stem}</p>
      <div className="options" role="radiogroup">{q.options.map((o, k) => {
        const cls = shown ? (k === q.ans ? ' right' : k === sel ? ' wrong' : '') : k === sel ? ' sel' : '';
        return <button key={k} role="radio" aria-checked={sel === k} className={'opt' + cls} onClick={() => choose(k)}><b>{L[k]}</b><Content v={o} />{shown && k === q.ans && <em>Correct</em>}{shown && k === sel && k !== q.ans && <em>Your answer</em>}</button>;
      })}</div>
      <div className="row between">
        <div className="row"><button className="btn ghost" disabled={i === 0} onClick={() => move(i - 1)}>Previous</button><button className="btn ghost" disabled={i === items.length - 1} onClick={() => move(i + 1)}>Next</button></div>
        <div className="row"><button className={'btn ghost' + (marked[i] ? ' on' : '')} aria-pressed={marked[i]} onClick={mark}>{marked[i] ? 'Marked for review' : 'Mark for review'}</button>
          <button className={'btn ghost' + (api.rec(q.id)?.bm ? ' on' : '')} onClick={() => api.bookmark(q)}>{api.rec(q.id)?.bm ? 'Bookmarked' : 'Bookmark'}</button>
          {!exam && !shown && <button className="btn" disabled={sel == null} onClick={() => api.check()}>Check answer</button>}</div>
      </div>
    </div>
    {shown && <><Feedback q={q} chosen={sel} go={go} />
      {sel !== q.ans && <div className="card"><Reflection key={q.id} id={q.id} rec={api.rec(q.id)} onSave={api.reflect} /></div>}
      {(isGenerated(q.leaf)) && <button className="btn ghost" onClick={() => { const s = similar(q, items.map(x => x.id)); if (s) { const at = i + 1, ins = (arr, v) => [...arr.slice(0, at), v, ...arr.slice(at)]; api.patch({ items: ins(items, present(s)), ans: ins(ans, null), checked: ins(checked, false), marked: ins(marked, false), i: at }); window.scrollTo(0, 0); } }}>Try a similar question with new values</button>}
    </>}
    <div className="card">
      <div className="row between"><button className="link" onClick={() => setGrid(!grid)}>{grid || exam ? 'Questions' : 'Show question list'}</button><span className="muted small">{unanswered} unanswered · {marked.filter(Boolean).length} marked</span></div>
      {(grid || exam) && <div className="grid-nav">{items.map((_, k) => <button key={k} onClick={() => move(k)} className={[k === i ? 'cur' : '', checked[k] && !exam ? (ans[k] === items[k].ans ? 'g' : 'r') : ans[k] != null ? 'a' : '', marked[k] ? 'm' : ''].join(' ')} aria-label={`Question ${k + 1}${marked[k] ? ', marked' : ''}`}>{k + 1}</button>)}</div>}
      {confirm ? <div className="confirm" role="alertdialog"><p>{unanswered ? `${unanswered} question${unanswered > 1 ? 's are' : ' is'} still unanswered. ` : 'All questions are answered. '}Submit now?</p><div className="row"><button className="btn" onClick={() => { setConfirm(false); api.finish(); window.scrollTo(0, 0); }}>Yes, submit</button><button className="btn ghost" onClick={() => setConfirm(false)}>Keep working</button><button className="btn danger" onClick={api.discard}>Discard quiz</button></div></div>
        : <button className="btn" onClick={() => setConfirm(true)}>{exam ? 'Submit examination' : 'Finish quiz'}</button>}
    </div>
  </div>;
}

function Results({ quiz, api, go }) {
  const { items, ans, done, marked } = quiz;
  const [open, setOpen] = React.useState(null);
  const [filter, setFilter] = React.useState('wrong');
  const group = f => { const m = {}; items.forEach((q, i) => { const k = f(LEAF[q.leaf]); m[k] ||= [0, 0]; m[k][1]++; if (ans[i] === q.ans) m[k][0]++; }); return Object.entries(m); };
  const names = { A: 'Verbal Ability', B: 'Numerical Ability', C: 'Analytical Ability', D: 'General Information' };
  const table = (title, rows) => <div className="card"><h2>{title}</h2><div className="scroll"><table><tbody>{rows.map(([k, [c, n]]) => <tr key={k}><td>{k}</td><td className="num">{c}/{n}</td><td className="num">{Math.round(c / n * 100)}%</td></tr>)}</tbody></table></div></div>;
  const list = items.map((q, i) => i).filter(i => filter === 'all' || (filter === 'marked' ? marked[i] : ans[i] !== items[i].ans));
  const wrong = items.filter((q, i) => ans[i] != null && ans[i] !== q.ans);
  return <div>
    <h1>{quiz.label}: results</h1>
    <div className="stats"><div><b>{done.correct}/{items.length}</b><span>Score</span></div><div><b>{Math.round(done.correct / items.length * 100)}%</b><span>Accuracy</span></div><div><b>{done.unanswered}</b><span>Unanswered</span></div><div><b>{Math.max(1, Math.round((done.at - quiz.started) / 60000))} min</b><span>Time used</span></div></div>
    {quiz.mode === 'mock' && <p className="muted">The CSC passing mark is a general rating of 80.00. This practice percentage is a guide only and is not computed the way the CSC rates the real examination.</p>}
    <p>{wrong.length ? 'Each miss below is saved in your Mistake Notebook. Read why, then name the kind of mistake.' : 'No incorrect answers to record this time.'}</p>
    {table('By subject', group(l => names[l.subject]))}
    {table('By topic', group(l => l.topicName))}
    <div className="row"><button className="btn" onClick={() => api.discard()}>Done</button>{wrong.length > 0 && <button className="btn ghost" onClick={() => api.start({ mode: 'mistakes', label: 'Retry missed questions', questions: wrong })}>Retry missed questions</button>}</div>
    <div className="chips">{[['wrong', 'Incorrect or unanswered'], ['marked', 'Marked'], ['all', 'All']].map(([k, t]) => <button key={k} className={'chip' + (filter === k ? ' on' : '')} onClick={() => setFilter(k)}>{t}</button>)}</div>
    {!list.length && <p className="muted">No questions in this view.</p>}
    {list.map(i => <div className="card" key={i}>
      <button className="expand" aria-expanded={open === i} onClick={() => setOpen(open === i ? null : i)}><span>{i + 1}. {items[i].stem}</span><span className={ans[i] === items[i].ans ? 'ok-text' : 'bad-text'}>{ans[i] === items[i].ans ? 'Correct' : ans[i] == null ? 'Skipped' : 'Incorrect'}</span></button>
      {open === i && <><Stimulus q={items[i]} /><Feedback q={items[i]} chosen={ans[i]} go={go} />{ans[i] != null && ans[i] !== items[i].ans && <Reflection id={items[i].id} rec={api.rec(items[i].id)} onSave={api.reflect} />}</>}
    </div>)}
  </div>;
}

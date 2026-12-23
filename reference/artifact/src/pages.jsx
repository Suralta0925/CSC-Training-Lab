import { SUBJECTS, LEAVES, LEAF, BANK, ALL, similar } from './bank.js';
import { daysLeft, mistakeStatus, STATUS, questionOf, pick, pool, topicOf, mockItems, MOCK, shuffle, ymd, tally } from './engine.js';
import { path, Reflection, Feedback } from './quiz.jsx';
import { Content, Stimulus } from './visuals.jsx';

export const pct = x => (x == null ? '—' : Math.round(x * 100) + '%');
const keys = list => list.map(l => l.key);
export const Meter = ({ value }) => <div className="bar" role="progressbar" aria-valuenow={Math.round(value * 100)} aria-valuemin="0" aria-valuemax="100"><span style={{ width: value * 100 + '%' }} /></div>;
export const Badge = ({ s }) => <span className={'badge ' + s[0]}>{s[1]}</span>;
const Stat = ({ v, l, onClick }) => onClick ? <button onClick={onClick}><b>{v}</b><span>{l}</span></button> : <div><b>{v}</b><span>{l}</span></div>;
const touched = (st, list) => list.filter(l => st.leaf[l.key].n).length;

export function Dashboard({ st, state, go, api }) {
  const a = st.all, wrong = Object.values(state.recs).filter(r => r.w && !r.lastOk).length;
  const last = st.recent[0];
  return <div>
    <div className="hero"><div><h1>Career Service Examination, Professional</h1><p>Examination date: <b>Sunday, March 14, 2027</b></p><p className="muted">Practice, learn from each miss, reflect, then try again.</p></div><div className="count"><b>{Math.max(0, daysLeft())}</b><span>days to go</span></div></div>
    <div className="stats">
      <Stat v={a.n} l="Questions answered" /><Stat v={pct(a.acc)} l="Overall accuracy" /><Stat v={a.w} l="Incorrect answers" onClick={() => go({ name: 'notebook' })} />
      <Stat v={a.awaiting} l="Due for review" onClick={() => go({ name: 'notebook' })} /><Stat v={st.streak} l="Day study streak" />
    </div>
    <div className="card row between">
      <div><h2>Continue learning</h2><p className="muted">{state.active && !state.active.done ? `Unfinished: ${state.active.label}` : a.awaiting ? `${a.awaiting} missed question${a.awaiting > 1 ? 's are' : ' is'} due` : last ? `Last practiced: ${last.name}` : wrong ? `${wrong} to revisit` : 'Pick any subject below. Nothing is locked.'}</p></div>
      {state.active && !state.active.done ? <button className="btn" onClick={() => go({ name: 'quiz' })}>Resume quiz</button>
        : a.awaiting ? <button className="btn" onClick={() => api.review(r => r.w && r.due <= Date.now(), 'Due for review')}>Review due questions</button>
        : last ? <button className="btn" onClick={() => go({ name: 'leaf', key: last.key })}>Practice again</button>
        : <button className="btn" onClick={() => api.start({ mode: 'mixed', label: 'Warm-up: all subjects', questions: SUBJECTS.flatMap(s => pick(keys(s.leaves), 3, 1, state.recs, topicOf)), progressive: true })}>Start a 12-question warm-up</button>}
    </div>
    <h2>Subjects</h2>
    <div className="cards">{SUBJECTS.map(s => <button className="card subject" key={s.id} onClick={() => go({ name: 'subject', id: s.id })}>
      <h3>{s.name}</h3><div className="row between small"><span>{st.sub[s.id].n} answered</span><b>{pct(st.sub[s.id].acc)}</b></div>
      <Meter value={touched(st, s.leaves) / s.leaves.length} /><span className="muted small">{touched(st, s.leaves)} of {s.leaves.length} subtopics tried</span></button>)}</div>
    <div className="two">
      <div className="card"><h2>Weakest topics</h2>{st.weak.length ? st.weak.slice(0, 5).map(l => <button className="item" key={l.key} onClick={() => go({ name: 'leaf', key: l.key })}><span>{l.name}<small>{l.topicName}</small></span><b className="bad-text">{pct(st.leaf[l.key].recent)}</b></button>) : <p className="muted">Topics appear here after 3 or more answers with recent accuracy below 75%.</p>}</div>
      <div className="card"><h2>Recently practiced</h2>{st.recent.length ? st.recent.slice(0, 5).map(l => <button className="item" key={l.key} onClick={() => go({ name: 'leaf', key: l.key })}><span>{l.name}<small>{l.topicName}</small></span><b>{pct(st.leaf[l.key].acc)}</b></button>) : <p className="muted">Your latest subtopics will show here.</p>}</div>
    </div>
  </div>;
}

export function Subjects({ st, go }) {
  return <div><h1>Subjects</h1><p className="muted">The CSC announces broad coverage areas. The subtopics inside each are study guides and are not a promise of what will appear.</p>
    <div className="cards">{SUBJECTS.map(s => <button className="card subject" key={s.id} onClick={() => go({ name: 'subject', id: s.id })}><h3>{s.name}</h3><p className="small">{s.desc}</p><span className="muted small">{s.topics.length} topics · {s.leaves.length} subtopics · accuracy {pct(st.sub[s.id].acc)}</span></button>)}</div></div>;
}

export function Subject({ id, st, state, go, api }) {
  const s = SUBJECTS.find(x => x.id === id);
  const [find, setFind] = React.useState('');
  const [open, setOpen] = React.useState({});
  const [count, setCount] = React.useState(20);
  const f = find.trim().toLowerCase(), t = st.sub[id];
  const match = l => !f || `${l.name} ${l.group} ${l.topicName}`.toLowerCase().includes(f);
  const quiz = (list, label, n, mode) => api.start({ mode, label, questions: pick(keys(list), n, 0, state.recs, list === s.leaves ? topicOf : k => k) });
  return <div>
    <h1>{s.name}</h1><p>{s.desc}</p>
    <div className="stats"><Stat v={pct(t.acc)} l="Accuracy" /><Stat v={t.n} l="Questions answered" /><Stat v={s.topics.length} l="Topics" /><Stat v={`${touched(st, s.leaves)}/${s.leaves.length}`} l="Subtopics tried" /><Stat v={s.leaves.filter(l => st.leaf[l.key].status[0] === 'master').length} l="Mastered" /></div>
    <div className="card row between"><div><h2>Practice entire subject</h2><p className="muted small">Draws evenly from all {s.topics.length} topics, mixed difficulty. A topic breakdown follows.</p></div>
      <div className="row"><select aria-label="Number of questions" id="subject-count" value={count} onChange={e => setCount(+e.target.value)}>{[12, 20, 30, 50, 100].map(n => <option key={n} value={n}>{n} questions</option>)}</select><button className="btn" onClick={() => quiz(s.leaves, `${s.name}: entire subject`, count, 'subject')}>Practice entire subject</button></div></div>
    <div className="row"><input id="topic-search" className="grow" type="search" placeholder="Search topics and subtopics" value={find} onChange={e => setFind(e.target.value)} />
      <button className="btn ghost" onClick={() => setOpen(Object.fromEntries(s.topics.map(x => [x.code, true])))}>Expand all</button><button className="btn ghost" onClick={() => setOpen({})}>Collapse all</button></div>
    {f && !s.leaves.some(match) && <p className="muted">No subtopic matches “{find}”.</p>}
    {s.topics.map(tp => {
      const list = tp.leaves.filter(match); if (!list.length) return null;
      const isOpen = f ? true : !!open[tp.code], done = touched(st, tp.leaves), m = tp.leaves.filter(l => st.leaf[l.key].status[0] === 'master').length;
      return <section className="card" key={tp.code}>
        <div className="row between"><button className="expand grow" aria-expanded={isOpen} onClick={() => setOpen({ ...open, [tp.code]: !isOpen })}><span><i>{isOpen ? '▾' : '▸'}</i> {tp.name}<small>{done}/{tp.leaves.length} tried · {m} mastered</small></span></button>
          <button className="btn ghost" onClick={() => quiz(tp.leaves, tp.name, Math.max(10, Math.min(20, tp.leaves.length)), 'topic')}>Practice topic</button></div>
        {isOpen && tp.groups.map(g => { const gl = g.leaves.filter(match); return gl.length ? <div key={g.name}>
          {g.name && <div className="row between grouphead"><h4>{g.name}</h4><button className="link" onClick={() => quiz(g.leaves, g.name, Math.max(10, Math.min(20, g.leaves.length)), 'topic')}>Practice group</button></div>}
          {gl.map(l => <div className="leaf" key={l.key}><span>{l.name}<small>{(BANK[l.key] || []).length} questions · {st.leaf[l.key].n ? `${pct(st.leaf[l.key].acc)} of ${st.leaf[l.key].n} answers` : 'no answers yet'}</small></span><Badge s={st.leaf[l.key].status} /><button className="btn small-btn" onClick={() => go({ name: 'leaf', key: l.key })}>Practice</button></div>)}
        </div> : null; })}
      </section>;
    })}
  </div>;
}

export function Leaf({ k, st, state, api }) {
  const l = LEAF[k], t = st.leaf[k];
  const [diff, setDiff] = React.useState(0);
  const [count, setCount] = React.useState(state.prefs.count);
  const avail = pool([k], diff).length, n = count === 'all' ? avail : Math.min(count, avail);
  const names = ['Mixed', 'Easy', 'Intermediate', 'Difficult'];
  return <div><h1>{l.name}</h1><p className="muted">{path(k)}</p>
    <div className="stats"><Stat v={t.n} l="Attempts" /><Stat v={t.c} l="Correct" /><Stat v={t.w} l="Incorrect" /><Stat v={pct(t.acc)} l="Accuracy" /><Stat v={pct(t.firstAcc)} l="First-attempt" /><Stat v={pct(t.recent)} l="Last 10 answers" /><Stat v={t.repeated} l="Repeat mistakes" /></div>
    <p><Badge s={t.status} /></p>
    <div className="card">
      <h2>Set up this practice</h2>
      <h4>Difficulty</h4><div className="chips">{names.map((x, d) => <button key={x} disabled={!pool([k], d).length} className={'chip' + (diff === d ? ' on' : '')} onClick={() => setDiff(d)}>{x} ({pool([k], d).length})</button>)}</div>
      <h4>Number of questions</h4><div className="chips">{[5, 10, 15, 20, 'all'].map(c => <button key={c} className={'chip' + (count === c ? ' on' : '')} onClick={() => { setCount(c); api.prefs({ count: c }); }}>{c === 'all' ? 'All available' : c}</button>)}</div>
      <p className="muted small">This quiz will have {n} question{n === 1 ? '' : 's'}{count !== 'all' && count > avail ? ` (only ${avail} exist at this setting)` : ''}. Mixed difficulty runs from easy to difficult.</p>
      <button className="btn" disabled={!n} onClick={() => api.start({ mode: 'leaf', label: l.name, questions: pick([k], n, diff, state.recs), progressive: !diff })}>Start practice</button>
    </div></div>;
}

export function Practice({ st, state, api }) {
  const [sel, setSel] = React.useState({});
  const [open, setOpen] = React.useState({});
  const [count, setCount] = React.useState(20);
  const [diff, setDiff] = React.useState(0);
  const chosen = Object.keys(sel).filter(k => sel[k]);
  const set = (list, v) => setSel({ ...sel, ...Object.fromEntries(list.map(l => [l.key, v])) });
  const avail = pool(chosen, diff).length;
  const answered = Object.entries(state.recs).filter(([, r]) => r.n);
  return <div><h1>Practice</h1>
    <div className="two">
      <div className="card"><h2>Weak topics</h2><p className="muted small">{st.weak.length ? `${st.weak.length} subtopic${st.weak.length > 1 ? 's' : ''} below 75% recently.` : 'No weak topics identified yet.'}</p><button className="btn" disabled={!st.weak.length} onClick={() => api.start({ mode: 'weak', label: 'Weak topics', questions: pick(keys(st.weak), 20, 0, state.recs) })}>Practice weak topics</button></div>
      <div className="card"><h2>Retake answered questions</h2><p className="muted small">{answered.length} different questions answered so far.</p><button className="btn" disabled={!answered.length} onClick={() => api.start({ mode: 'retake', label: 'Retake', questions: shuffle(answered).slice(0, 20).map(([id, r]) => questionOf(id, r)).filter(Boolean) })}>Retake up to 20</button></div>
    </div>
    <div className="card"><h2>Timed mock examination</h2><p>150 questions, 3 hours 10 minutes. No answers shown until you submit.</p>
      <p className="muted small">Practice distribution (not an official CSC quota): Verbal {MOCK.A}, Numerical {MOCK.B}, Analytical {MOCK.C}, General Information {MOCK.D}. The timer keeps running if you leave.</p>
      <button className="btn" onClick={() => api.start({ mode: 'mock', label: 'Mock examination', exam: true, minutes: 190, questions: mockItems(state.recs) })}>Start mock examination</button></div>
    <div className="card"><h2>Mixed practice</h2><p className="muted small">Tick any topics or subtopics, from any subjects.</p>
      {SUBJECTS.map(s => <div key={s.id}><h4>{s.name}</h4>{s.topics.map(t => { const on = t.leaves.filter(l => sel[l.key]).length; return <div key={t.code}>
        <div className="row pickrow"><label className="check"><input id={'pick-' + t.code} type="checkbox" checked={on === t.leaves.length} ref={e => e && (e.indeterminate = on > 0 && on < t.leaves.length)} onChange={e => set(t.leaves, e.target.checked)} />{t.name}</label><button className="link" aria-expanded={!!open[t.code]} onClick={() => setOpen({ ...open, [t.code]: !open[t.code] })}>{open[t.code] ? 'Hide subtopics' : 'Subtopics'}{on ? ` (${on})` : ''}</button></div>
        {open[t.code] && <div className="subpick">{t.leaves.map(l => <label className="check" key={l.key}><input id={'p-' + l.key} type="checkbox" checked={!!sel[l.key]} onChange={e => set([l], e.target.checked)} />{l.group ? l.group + ': ' : ''}{l.name}</label>)}</div>}
      </div>; })}</div>)}
      <div className="row"><select id="mix-count" aria-label="Number of questions" value={count} onChange={e => setCount(+e.target.value)}>{[5, 10, 15, 20, 30, 50].map(n => <option key={n} value={n}>{n} questions</option>)}</select>
        <select id="mix-diff" aria-label="Difficulty" value={diff} onChange={e => setDiff(+e.target.value)}>{['Mixed difficulty', 'Easy', 'Intermediate', 'Difficult'].map((x, d) => <option key={d} value={d}>{x}</option>)}</select>
        <button className="btn" disabled={!avail} onClick={() => api.start({ mode: 'mixed', label: 'Mixed practice', questions: pick(chosen, count, diff, state.recs, topicOf), progressive: !diff })}>Start mixed practice</button>
        <button className="btn ghost" disabled={!chosen.length} onClick={() => setSel({})}>Clear</button></div>
      <p className="muted small">{chosen.length ? `${chosen.length} subtopics selected, ${avail} questions available.` : 'Select at least one topic.'}</p>
    </div></div>;
}

export function Notebook({ state, api, go }) {
  const [sub, setSub] = React.useState(''), [topic, setTopic] = React.useState(''), [status, setStatus] = React.useState('open'), [open, setOpen] = React.useState(null), [view, setView] = React.useState('mistakes'), [random, setRandom] = React.useState(true), [limit, setLimit] = React.useState(25), [show, setShow] = React.useState(false);
  const now = Date.now();
  const all = Object.entries(state.recs).filter(([id, r]) => (view === 'bookmarks' ? r.bm : r.w) && questionOf(id, r) && LEAF[r.leaf]);
  const list = all.filter(([, r]) => (!sub || LEAF[r.leaf].subject === sub) && (!topic || LEAF[r.leaf].topic === topic) && (view === 'bookmarks' || status === 'all' || (status === 'open' ? r.streak < 3 : status === 'due' ? r.due <= now : mistakeStatus(r) === status))).sort((a, b) => (b[1].lastWrong || b[1].m) - (a[1].lastWrong || a[1].m));
  const retry = items => api.start({ mode: 'mistakes', label: 'Mistake review', questions: (random ? shuffle(items) : items).map(([id, r]) => questionOf(id, r)) });
  const counts = k => all.filter(([, r]) => mistakeStatus(r) === k).length;
  return <div><h1>Mistake Notebook</h1><p className="muted">A question stays here even after you get it right. It counts as consistently correct only after correct answers on three different days.</p>
    <div className="chips"><button className={'chip' + (view === 'mistakes' ? ' on' : '')} onClick={() => { setView('mistakes'); setOpen(null); }}>Mistakes</button><button className={'chip' + (view === 'bookmarks' ? ' on' : '')} onClick={() => { setView('bookmarks'); setOpen(null); }}>Bookmarks</button></div>
    {view === 'mistakes' && <div className="stats"><div><b>{counts('wrong')}</b><span>{STATUS.wrong}</span></div><div><b>{counts('recovering')}</b><span>{STATUS.recovering}</span></div><div><b>{counts('consistent')}</b><span>{STATUS.consistent}</span></div></div>}
    {!all.length ? <div className="card"><p>{view === 'bookmarks' ? 'Nothing bookmarked yet. Use the Bookmark button on any question.' : 'No mistakes recorded yet. They are saved here automatically as you practice.'}</p><button className="btn" onClick={() => go({ name: 'practice' })}>Go to Practice</button></div> : <>
      <div className="row">
        <select id="nb-sub" aria-label="Subject" value={sub} onChange={e => { setSub(e.target.value); setTopic(''); }}><option value="">All subjects</option>{SUBJECTS.map(s => <option key={s.id} value={s.id}>{s.name}</option>)}</select>
        <select id="nb-topic" aria-label="Topic" value={topic} onChange={e => setTopic(e.target.value)}><option value="">All topics</option>{SUBJECTS.filter(s => !sub || s.id === sub).flatMap(s => s.topics).map(t => <option key={t.code} value={t.code}>{t.name}</option>)}</select>
        {view === 'mistakes' && <select id="nb-status" aria-label="Status" value={status} onChange={e => setStatus(e.target.value)}><option value="open">Not yet mastered</option><option value="due">Due now</option><option value="wrong">{STATUS.wrong}</option><option value="recovering">{STATUS.recovering}</option><option value="consistent">{STATUS.consistent}</option><option value="all">All ever incorrect</option></select>}
      </div>
      <div className="row"><button className="btn" disabled={!list.length} onClick={() => retry(list.slice(0, 50))}>Retry {Math.min(50, list.length)} shown</button>
        {view === 'mistakes' && <button className="btn ghost" onClick={() => retry(all)}>Retry all {all.length} mistakes</button>}
        <label className="check"><input id="nb-random" type="checkbox" checked={random} onChange={e => setRandom(e.target.checked)} />Randomize order</label></div>
      {!list.length && <p className="muted">Nothing matches these filters.</p>}
      {list.slice(0, limit).map(([id, r]) => { const q = questionOf(id, r), isOpen = open === id; const st = mistakeStatus(r);
        return <div className="card" key={id}>
          <button className="expand" aria-expanded={isOpen} onClick={() => { setOpen(isOpen ? null : id); setShow(false); }}><span>{q.stem}<small>{path(r.leaf)}</small></span>{st && <span className={'badge ' + { wrong: 'weak', recovering: 'dev', consistent: 'master' }[st]}>{STATUS[st]}</span>}</button>
          {isOpen && <div>
            <Stimulus q={q} />
            <ol type="A" className="plain">{q.options.map((o, i) => <li key={i}><Content v={o} /></li>)}</ol>
            <p className="muted small">{['', 'Easy', 'Intermediate', 'Difficult'][q.d]} · {r.n} attempts ({Math.max(0, r.n - 1)} before the latest) · {r.w} incorrect · {r.w ? (r.hist.some((h, k) => h[1] && r.hist.slice(0, k).some(p => !p[1])) ? 'later answered correctly' : 'not yet answered correctly since a mistake') : 'no mistakes'}{r.due ? ` · next review ${r.due <= now ? 'now' : ymd(r.due)}` : ''}</p>
            <div className="row"><button className="btn" onClick={() => retry([[id, r]])}>Try again (answer hidden)</button><button className="btn ghost" onClick={() => { const s = similar(q); if (s) api.start({ mode: 'mistakes', label: 'Similar question', questions: [s] }); }}>Test me with a similar one</button><button className="btn ghost" onClick={() => setShow(!show)}>{show ? 'Hide answer' : 'Show answer and explanation'}</button>{r.bm && <button className="btn ghost" onClick={() => api.bookmark(q)}>Remove bookmark</button>}</div>
            {show && <><p className="small">Attempts: {r.hist.slice().reverse().map((h, k) => <span key={k} className={'tag ' + (h[1] ? 'ok-text' : 'bad-text')}>{new Date(h[0]).toLocaleString('en-PH', { month: 'short', day: 'numeric', hour: 'numeric', minute: '2-digit' })}: <Content v={h[2]} /> ({h[1] ? 'correct' : 'wrong'})</span>)}</p>
              <Feedback q={q} chosen={q.options.indexOf(r.chosen) >= 0 ? q.options.indexOf(r.chosen) : null} go={go} /></>}
            {r.w > 0 && <Reflection key={id} id={id} rec={r} onSave={api.reflect} />}
          </div>}
        </div>; })}
      {list.length > limit && <button className="btn ghost" onClick={() => setLimit(limit + 25)}>Show more</button>}
    </>}
  </div>;
}

export function Progress({ st, state, go, api, status, tools }) {
  const [all, setAll] = React.useState(false);
  const a = st.all;
  const days = {}; for (const h of a.hist) { const d = ymd(h[0]); days[d] ||= [0, 0]; days[d][0] += h[1]; days[d][1]++; }
  const series = Object.entries(days).sort().slice(-14);
  const tried = st.recent.slice().sort((x, y) => (st.leaf[x.key].recent - st.leaf[y.key].recent));
  const cats = {}; for (const r of Object.values(state.recs)) for (const c of r.refl?.cats || []) cats[c] = (cats[c] || 0) + 1;
  return <div><h1>Progress and Analytics</h1>
    <div className="stats"><Stat v={a.n} l="Attempted" /><Stat v={a.c} l="Correct" /><Stat v={a.w} l="Incorrect" /><Stat v={pct(a.acc)} l="Accuracy" /><Stat v={pct(a.firstAcc)} l="First-attempt accuracy" /><Stat v={a.mastered} l="Questions mastered" /><Stat v={a.awaiting} l="Awaiting review" /></div>
    <div className="card"><h2>Accuracy by study day</h2>{series.length ? <div className="days">{series.map(([d, [c, n]]) => <div key={d} title={`${d}: ${c}/${n}`}><b>{Math.round(c / n * 100)}</b><span style={{ height: Math.max(2, c / n * 90) }} /><small>{d.slice(5)}</small><small>n={n}</small></div>)}</div> : <p className="muted">Answer some questions and your daily accuracy will appear here.</p>}</div>
    <div className="card"><h2>By subject</h2>{SUBJECTS.map(s => { const t = st.sub[s.id]; return <button className="item" key={s.id} onClick={() => go({ name: 'subject', id: s.id })}><span className="grow">{s.name}<small>{t.n} attempts · {t.c} correct · first-attempt {pct(t.firstAcc)}</small><Meter value={t.acc || 0} /></span><b>{pct(t.acc)}</b></button>; })}</div>
    {Object.keys(cats).length > 0 && <div className="card"><h2>Why mistakes happen (from your reflections)</h2>{Object.entries(cats).sort((x, y) => y[1] - x[1]).map(([c, n]) => <div className="row between" key={c}><span>{c}</span><b>{n}</b></div>)}</div>}
    <div className="card"><h2>Subtopics, weakest first</h2><p className="muted small">“Not enough practice” means too few answers to judge. Mastered needs 6 or more answers across at least 2 days, 85% or better on the last 10, and a correct non-easy item.</p>
      {tried.length ? <div className="scroll"><table><thead><tr><th>Subtopic</th><th>Status</th><th>Tries</th><th>Right</th><th>Wrong</th><th>Acc.</th><th>First</th><th>Last 10</th><th>Repeat</th></tr></thead><tbody>{(all ? tried : tried.slice(0, 15)).map(l => { const t = st.leaf[l.key]; return <tr key={l.key}><td><button className="link" onClick={() => go({ name: 'leaf', key: l.key })}>{l.name}</button></td><td><Badge s={t.status} /></td><td>{t.n}</td><td>{t.c}</td><td>{t.w}</td><td>{pct(t.acc)}</td><td>{pct(t.firstAcc)}</td><td>{pct(t.recent)}</td><td>{t.repeated}</td></tr>; })}</tbody></table></div> : <p className="muted">No subtopics practiced yet.</p>}
      {tried.length > 15 && <button className="link" onClick={() => setAll(!all)}>{all ? 'Show fewer' : `Show all ${tried.length}`}</button>}</div>
    {state.sessions.length > 0 && <div className="card"><h2>Quiz history</h2><div className="scroll"><table><tbody>{state.sessions.slice(-12).reverse().map(x => <tr key={x.ts}><td>{ymd(x.ts)}</td><td>{x.label}</td><td className="num">{x.correct}/{x.n}</td></tr>)}</tbody></table></div></div>}
    {tools}
    <div className="card"><h2>About the question bank</h2><p className="small">{ALL.length} practice questions across {LEAVES.length} subtopics. All are original practice items, not actual CSC questions. Math, sequence, data and figure items are computed from templates, so many differ mainly in numbers or shapes. Language, General Information and reasoning subtopics start with about 3 questions each, so you will see repeats there. Check law and Constitution answers against the official texts.</p>
      <p className="small">Exam format sources: <a href="https://www.csc.gov.ph/regional-offices/region-ii/2027-civil-service-examination-schedule" target="_blank" rel="noreferrer">CSC 2027 examination calendar</a>. Item count and time limit follow your brief and published reviewer guides; confirm them in CSC Examination Announcement No. 06, s. 2026.</p></div>
  </div>;
}

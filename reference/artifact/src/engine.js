import { SUBJECTS, LEAVES, LEAF, BANK, BY_ID } from './bank.js';
export const DAY = 864e5;
export const ymd = ts => { const d = new Date(ts); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`; };
export const EXAM = new Date(2027, 2, 14);
export const daysLeft = () => { const n = new Date(); return Math.round((EXAM - new Date(n.getFullYear(), n.getMonth(), n.getDate())) / DAY); };
const GAPS = [1, 3, 7, 16, 35];
export const CATS = ['Concept misunderstanding', 'Forgot the rule or formula', 'Misread the question', 'Calculation mistake', 'Confused between similar concepts', 'Careless mistake', 'Guessed the answer', 'Time pressure'];

export const snapshot = q => ({ id: q.id, leaf: q.leaf, d: q.d, stem: q.stem, passage: q.passage, options: q.options, why: q.why, ans: q.ans, concept: q.concept, tip: q.tip, steps: q.steps, figs: q.figs, table: q.table, chart: q.chart, ref: q.ref, url: q.url, note: q.note });

export function applyAttempt(rec, q, chosen, now = Date.now()) {
  const ok = chosen === q.ans;
  const r = rec ? { ...rec, hist: rec.hist.slice(), days: rec.days.slice() } : { leaf: q.leaf, d: q.d, n: 0, c: 0, w: 0, first: ok ? 1 : 0, streak: 0, days: [], hist: [], due: null };
  r.n++; ok ? r.c++ : r.w++;
  const today = ymd(now);
  if (ok) {
    if (!r.days.includes(today)) { r.days.push(today); r.days = r.days.slice(-5); r.streak++; }
    r.due = r.w ? now + GAPS[Math.min(Math.max(r.streak, 1), GAPS.length) - 1] * DAY : null;
  } else { r.streak = 0; r.days = []; r.due = now; r.lastWrong = now; r.chosen = q.options[chosen]; }
  r.lastOk = ok; r.last = now; r.m = now;
  r.hist.push([now, ok ? 1 : 0, q.options[chosen]]); r.hist = r.hist.slice(-12);
  if (!ok || r.snap || r.bm) r.snap = snapshot(q);
  return r;
}
export const mistakeStatus = r => (!r.w ? null : !r.lastOk ? 'wrong' : r.streak >= 3 ? 'consistent' : 'recovering');
export const STATUS = { wrong: 'Still incorrect', recovering: 'Correct after a mistake', consistent: 'Consistently correct' };
export const questionOf = (id, r) => r?.snap || BY_ID[id];

export function tally(entries) {
  const t = { n: 0, c: 0, w: 0, q: 0, first: 0, mastered: 0, awaiting: 0, repeated: 0, days: new Set(), hist: [], hard: false };
  const now = Date.now();
  for (const [, r] of entries) {
    if (!r.n) continue;
    t.n += r.n; t.c += r.c; t.w += r.w; t.q++; t.first += r.first;
    if (r.streak >= 3) t.mastered++;
    if (r.w && r.due <= now) t.awaiting++;
    if (r.w >= 2) t.repeated++;
    if (r.d > 1 && r.c) t.hard = true;
    for (const h of r.hist) { t.hist.push(h); t.days.add(ymd(h[0])); }
  }
  t.hist.sort((a, b) => a[0] - b[0]);
  t.acc = t.n ? t.c / t.n : null; t.firstAcc = t.q ? t.first / t.q : null;
  const recent = t.hist.slice(-10);
  t.recent = recent.length ? recent.filter(h => h[1]).length / recent.length : null;
  t.last = t.hist.length ? t.hist[t.hist.length - 1][0] : 0;
  return t;
}
export function leafStatus(key, t) {
  if (!t.n) return ['none', 'Not started'];
  const pool = (BANK[key] || []).length, need = Math.min(5, pool);
  if (t.n < 5 && !(t.q >= pool && t.n >= 3)) return ['thin', 'Not enough practice'];
  if (t.recent < 0.6) return ['weak', 'Needs attention'];
  if (t.recent >= 0.85 && t.n >= 6 && t.q >= need && t.days.size >= 2 && t.hard) return ['master', 'Mastered'];
  return ['dev', 'Developing'];
}
export function computeStats(recs) {
  const byLeaf = {}, bySub = {};
  for (const e of Object.entries(recs)) { const l = LEAF[e[1].leaf]; if (!l) continue; (byLeaf[l.key] ||= []).push(e); (bySub[l.subject] ||= []).push(e); }
  const leaf = {}; for (const l of LEAVES) { const t = tally(byLeaf[l.key] || []); t.status = leafStatus(l.key, t); leaf[l.key] = t; }
  const sub = {}; for (const s of SUBJECTS) sub[s.id] = tally(bySub[s.id] || []);
  const all = tally(Object.entries(recs));
  let streak = 0; for (let ts = Date.now(); ; ts -= DAY) { if (all.days.has(ymd(ts))) streak++; else if (ymd(ts) !== ymd(Date.now())) break; }
  const weak = LEAVES.filter(l => leaf[l.key].n >= 3 && leaf[l.key].recent < 0.75).sort((a, b) => leaf[a.key].recent - leaf[b.key].recent || leaf[b.key].w - leaf[a.key].w);
  const recent = LEAVES.filter(l => leaf[l.key].n).sort((a, b) => leaf[b.key].last - leaf[a.key].last);
  return { leaf, sub, all, streak, weak, recent };
}

const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
export { shuffle };
// Shuffle option order each time so answers cannot be memorised by letter
export function present(q) {
  const order = shuffle(q.options.map((_, i) => i));
  const fixed = /^(True|False)$/.test(q.options[0]) ? q.options.map((_, i) => i) : order;
  return { ...snapshot(q), options: fixed.map(i => q.options[i]), why: fixed.map(i => q.why[i]), ans: fixed.indexOf(q.ans) };
}
const rank = (q, recs, now) => { const r = recs[q.id]; if (!r) return 1; if (r.w && r.due <= now) return 0; return 2 + (r.last / now); };
export const pool = (keys, diff) => keys.flatMap(k => BANK[k] || []).filter(q => !diff || q.d === diff);
// Spread picks evenly across groups (topics), and within each group across subtopics
export function pick(keys, count, diff, recs, groupBy = k => k) {
  const now = Date.now(), groups = {};
  for (const k of shuffle(keys)) {
    const all = shuffle(pool([k], diff)), due = all.filter(q => recs[q.id]?.w && recs[q.id].due <= now), fresh = all.filter(q => !recs[q.id]), seen = all.filter(q => recs[q.id] && !due.includes(q)).sort((a, b) => recs[a.id].last - recs[b.id].last);
    const qs = []; // two new questions for every one due for review, then older ones
    while (fresh.length || due.length) { for (let i = 0; i < 2 && fresh.length; i++) qs.push(fresh.pop()); if (due.length) qs.push(due.pop()); }
    qs.push(...seen);
    if (qs.length) (groups[groupBy(k)] ||= []).push(qs);
  }
  const queues = shuffle(Object.values(groups)).map(leaves => { const out = []; for (let i = 0; leaves.some(l => l[i]); i++) for (const l of leaves) if (l[i]) out.push(l[i]); return out; });
  const out = [], stems = new Set();
  for (let i = 0; out.length < count && queues.some(x => i < x.length); i++)
    for (const x of queues) if (x[i] && out.length < count && !stems.has(x[i].id)) { stems.add(x[i].id); out.push(x[i]); }
  return out;
}
export const topicOf = k => LEAF[k].topic;
export const MOCK = { A: 45, B: 40, C: 45, D: 20 };
export function mockItems(recs) { return SUBJECTS.flatMap(s => shuffle(pick(s.leaves.map(l => l.key), MOCK[s.id], 0, recs, topicOf))); }
export function makeQuiz({ mode, label, questions, exam = false, minutes = 0, progressive = false }) {
  let qs = progressive ? questions.slice().sort((a, b) => a.d - b.d) : questions;
  return { mode, label, exam, items: qs.map(present), ans: qs.map(() => null), checked: qs.map(() => false), marked: qs.map(() => false), i: 0, started: Date.now(), endsAt: minutes ? Date.now() + minutes * 60000 : 0, done: null };
}

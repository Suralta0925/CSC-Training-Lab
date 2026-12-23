// Persistence: browser storage always; the artifact database (private per viewer) when available.
const KEY = 'csc-lab-v1', SHARDS = 32;
export const empty = () => ({ v: 1, recs: {}, sessions: [], prefs: { count: 10, diff: 0 }, active: null, resetAt: 0, activeAt: 0 });
const shardOf = id => { let h = 0; for (const c of id) h = (h * 31 + c.charCodeAt(0)) >>> 0; return h % SHARDS; };
export function loadLocal() { try { const s = JSON.parse(localStorage.getItem(KEY)); return s && s.v === 1 ? { ...empty(), ...s } : empty(); } catch { return empty(); } }
function saveLocal(s) { try { localStorage.setItem(KEY, JSON.stringify(s)); return true; } catch { return false; } }
export function merge(a, b) {
  const resetAt = Math.max(a.resetAt || 0, b.resetAt || 0), recs = {};
  for (const src of [a.recs, b.recs]) for (const [id, r] of Object.entries(src || {})) if ((r.m || 0) > resetAt && (!recs[id] || recs[id].m < r.m)) recs[id] = r;
  const ses = {}; for (const x of [...(a.sessions || []), ...(b.sessions || [])]) if (x.ts > resetAt) ses[x.ts] = x;
  const act = (b.activeAt || 0) > (a.activeAt || 0) ? b : a;
  return { ...a, resetAt, recs, sessions: Object.values(ses).sort((x, y) => x.ts - y.ts).slice(-200), active: act.active, activeAt: act.activeAt || 0 };
}
let col = null, timer = null, latest = null, chain = Promise.resolve();
const written = {};
export async function connect(local, onStatus) {
  try {
    const claude = window.claude; if (!claude?.use) return null;
    const [db, user] = await Promise.all([claude.use('db'), claude.use('user')]);
    const uid = db && user ? await user.id() : null; if (!uid) return null;
    const c = db.collection('data/users/' + uid);
    const snap = await c.get();
    const remote = empty();
    for (const doc of snap.docs) {
      const data = JSON.parse(doc.data().json || 'null'); if (!data) continue;
      if (doc.id[0] === 's') { Object.assign(remote.recs, data); written[doc.id] = doc.data().json; }
      else if (doc.id === 'meta') Object.assign(remote, data);
      else if (doc.id === 'active') { remote.active = data.active; remote.activeAt = data.activeAt; }
    }
    col = c;
    return merge(local, remote);
  } catch (e) { onStatus('local'); return null; }
}
async function flush(onStatus) {
  const s = latest; if (!col || !s) return;
  try {
    const shards = Array.from({ length: SHARDS }, () => ({}));
    for (const [id, r] of Object.entries(s.recs)) shards[shardOf(id)][id] = r;
    const docs = shards.map((d, i) => ['s' + i, JSON.stringify(d)]);
    docs.push(['meta', JSON.stringify({ sessions: s.sessions, prefs: s.prefs, resetAt: s.resetAt })]);
    const act = JSON.stringify({ active: s.active, activeAt: s.activeAt });
    docs.push(['active', act.length < 200000 ? act : JSON.stringify({ active: null, activeAt: 0 })]);
    for (const [id, json] of docs) {
      if (written[id] === json || (written[id] === undefined && json === '{}')) continue;
      await col.doc(id).set({ json }); written[id] = json;
    }
    onStatus('cloud');
  } catch (e) { onStatus(e?.code === 'quota_exceeded' || e?.code === 'invalid_argument' ? 'full' : 'error'); }
}
export function save(s, onStatus) {
  latest = s;
  const ok = saveLocal(s);
  if (!col) { onStatus(ok ? 'local' : 'none'); return; }
  clearTimeout(timer);
  timer = setTimeout(() => { chain = chain.then(() => flush(onStatus)); }, 900);
}
export function validate(text) {
  let d; try { d = JSON.parse(text); } catch { throw new Error('This is not valid JSON.'); }
  if (!d || d.app !== 'csc-training-lab' || d.v !== 1 || typeof d.recs !== 'object' || !Array.isArray(d.sessions)) throw new Error('This file is not a CSC Training Lab progress export.');
  for (const [id, r] of Object.entries(d.recs)) {
    if (!r || typeof r.leaf !== 'string' || !['n', 'c', 'w', 'm'].every(k => Number.isFinite(r[k])) || !Array.isArray(r.hist) || !Array.isArray(r.days)) throw new Error('A record is damaged: ' + id);
    const q = r.snap; if (q && !(typeof q.stem === 'string' && Array.isArray(q.options) && q.options.length === 4 && q.options.every(o => typeof o === 'string') && Array.isArray(q.why))) throw new Error('A saved question is damaged: ' + id);
  }
  return { ...empty(), recs: d.recs, sessions: d.sessions.filter(x => x && Number.isFinite(x.ts)), prefs: { ...empty().prefs, ...d.prefs } };
}

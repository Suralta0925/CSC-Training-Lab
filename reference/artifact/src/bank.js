import { SUBJECTS, LEAVES, LEAF } from './syllabus.js';
import v1 from './data/verbal1.js'; import v2 from './data/verbal2.js'; import v3 from './data/verbal3.js';
import logic from './data/logic.js'; import gi1 from './data/gi1.js'; import gi2 from './data/gi2.js';
import analogy from './data/analogy.js';
import { G } from './data/numerical.js'; import { V } from './data/visual.js'; import { W } from './data/vocab.js';
import { rng } from './data/util.js';

export const BANK = {}; // leaf key -> questions
const push = (leaf, q) => { (BANK[leaf] ||= []).push(q); };
export const problems = [];

function written(text) {
  const passages = {}; let leaf, tip, n;
  for (const line of text.split('\n')) {
    if (!line.trim()) continue;
    if (line[0] === '$') { const [k, p] = line.slice(1).split('|'); passages[k] = p; continue; }
    if (line[0] === '@') { [leaf, tip] = line.slice(1).split('|'); n = 0; if (!LEAF[leaf]) problems.push('unknown leaf ' + leaf); continue; }
    const p = line.split('|'); if (p.length !== 7) { problems.push('bad line ' + line.slice(0, 60)); continue; }
    let stem = p[1], passage;
    const m = stem.match(/^\{(\w+)\}\s*/); if (m) { passage = passages[m[1]]; stem = stem.slice(m[0].length); }
    const wrong = p.slice(3, 6).map(x => x.split('~'));
    push(leaf, { id: `${leaf}#w${n++}`, leaf, d: +p[0], stem, passage, options: [p[2], ...wrong.map(w => w[0])], why: [p[6], ...wrong.map(w => w[1])], ans: 0, concept: LEAF[leaf]?.name, tip });
  }
}
[v1, v2, v3, logic].forEach(written);

const NOTES = [
  [/^D2\/SALN|^D2\/Other/, 'SALN forms, review steps and public-access rules are updated by CSC and Ombudsman circulars (access rules changed in 2025). Check the latest issuance.'],
  [/^D3\/Peace and security|^D3\/Human rights in/, 'Statutes can be amended and peace-process arrangements change. Check for newer developments.'],
  [/^D4\/(Philippine environmental|Waste|Disaster)/, 'Laws and implementing rules can be amended. Check the current text.'],
];
const REF = { D1: 'https://www.officialgazette.gov.ph/constitutions/1987-constitution/' };
function concepts(text) {
  let group, ref, rows = [];
  const flush = () => {
    rows.forEach((row, i) => {
      const [head, stem, correct, ...wrong] = row.split('|');
      const eq = head.indexOf('='), name = head.slice(0, eq), mean = head.slice(eq + 1);
      const leaf = `${group}/${name}`; if (!LEAF[leaf]) { problems.push('unknown leaf ' + leaf); return; }
      const r = rng(leaf);
      const sibs = r.shuffle(rows.filter((_, j) => j !== i)).slice(0, 3).map(x => { const h = x.split('|')[0], k = h.indexOf('='); return [h.slice(0, k), h.slice(k + 1)]; });
      const base = { leaf, concept: name, tip: `${name}: ${mean}`, ref, url: REF[group.slice(0, 2)], note: NOTES.find(([re]) => re.test(leaf))?.[1] };
      push(leaf, { ...base, id: leaf + '#term', d: 1, stem: `Which concept matches this description? “${mean}”`, options: [name, ...sibs.map(s => s[0])], why: [`The description is that of “${name}”.`, ...sibs.map(s => `“${s[0]}” means: ${s[1]}`)], ans: 0 });
      push(leaf, { ...base, id: leaf + '#mean', d: 2, stem: `Which statement best describes “${name}”?`, options: [mean, ...sibs.map(s => s[1])], why: [`This is the meaning of “${name}”.`, ...sibs.map(s => `That describes “${s[0]}”.`)], ans: 0 });
      push(leaf, { ...base, id: leaf + '#fact', d: /\d|RA |Which (is|of) NOT|NOT/.test(stem + correct) ? 3 : 2, stem, options: [correct, ...wrong], why: [`Correct. ${mean}`, ...wrong.map(w => `“${w}” is not the answer to this item. The correct answer is “${correct}”.`)], ans: 0 });
    });
    rows = [];
  };
  for (const line of text.split('\n')) {
    if (!line.trim()) continue;
    if (line[0] === '@') { flush(); [group, ref] = line.slice(1).split('|'); } else rows.push(line);
  }
  flush();
}
concepts(gi1); concepts(gi2);

(() => {
  let leaf, rel, n;
  for (const line of analogy.split('\n')) {
    if (!line.trim()) continue;
    if (line[0] === '@') { const [name, r] = line.slice(1).split('|'); leaf = 'C1/' + name; rel = r; n = 0; continue; }
    const [a, b, c, d, ...w] = line.split('|');
    push(leaf, { id: `${leaf}#a${n}`, leaf, d: (n % 3) + 1, stem: `${a.toUpperCase()} : ${b.toUpperCase()} :: ${c.toUpperCase()} : ?`, options: [d, ...w], ans: 0,
      why: [`“${a}” ${rel} “${b}”, and “${c}” ${rel} “${d}”.`, ...w.map(x => `“${c}” ${rel} “${x}” does not hold the way the first pair does.`)],
      concept: LEAF[leaf]?.name, tip: 'Turn the first pair into a sentence, then test each option in the same sentence.' }); n++;
  }
})();

const GEN = { ...G, ...V, ...W };
export const isGenerated = leaf => !!GEN[leaf];
const sig = q => JSON.stringify([q.stem, q.options.slice().sort(), q.figs, q.table, q.chart]);
export function generate(leaf, k) {
  const g = GEN[leaf], d = (k % 3) + 1, t = Math.floor(k / 3) % g.make.length;
  const q = g.make[t](rng(leaf + ':' + k), d, k);
  return { ...q, fmt: undefined, id: `${leaf}#g${k}`, leaf, d, t, concept: g.concept, tip: g.tip };
}
for (const leaf in GEN) {
  if (!LEAF[leaf]) { problems.push('unknown generator leaf ' + leaf); continue; }
  const isW = leaf in W, key = q => (isW ? q.stem : sig(q)); const seen = new Set((BANK[leaf] || []).map(key));
  for (let k = 0; k < (GEN[leaf].n || 15); k++) { const q = generate(leaf, k); const s = key(q); if (!seen.has(s)) { seen.add(s); push(leaf, q); } }
}
// A fresh question on the same skill (only where one can be generated or another exists)
export function similar(q, used = []) {
  if (isGenerated(q.leaf)) {
    for (let i = 0; i < 40; i++) { const n = 15 + Math.floor(Math.random() * 5000); const k = n - (n % 3) + (q.d - 1); const x = generate(q.leaf, k); if (sig(x) !== sig(q)) return x; }
  }
  const others = (BANK[q.leaf] || []).filter(x => x.id !== q.id && !used.includes(x.id));
  return others[Math.floor(Math.random() * others.length)] || null;
}
export const ALL = LEAVES.flatMap(l => BANK[l.key] || []);
export const BY_ID = Object.fromEntries(ALL.map(q => [q.id, q]));
export { SUBJECTS, LEAVES, LEAF };

export const rng = s => { let h = 2166136261; for (const c of s) h = Math.imul(h ^ c.charCodeAt(0), 16777619);
  const f = () => { h = Math.imul(h ^ (h >>> 15), 2246822507); h = Math.imul(h ^ (h >>> 13), 3266489909); return ((h ^= h >>> 16) >>> 0) / 4294967296; };
  f.int = (a, b) => a + Math.floor(f() * (b - a + 1)); f.pick = a => a[Math.floor(f() * a.length)];
  f.shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(f() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  return f; };
export const gcd = (a, b) => (b ? gcd(b, a % b) : Math.abs(a));
export const lcm = (a, b) => (a * b) / gcd(a, b);
export const fr = (n, d) => { const g = gcd(n, d) || 1; n /= g; d /= g; if (d < 0) { n = -n; d = -d; } return d === 1 ? String(n) : n + '/' + d; };
export const num = x => (Math.round(x * 10000) / 10000).toLocaleString('en-US', { maximumFractionDigits: 4 });
export const peso = x => '₱' + num(x);
const slip = 'This value does not satisfy the conditions of the problem; recheck each step of the solution.';
// Build a question from a correct value and [value, reason] distractors; pads numeric gaps.
export function mc(stem, correct, wrongs, why, extra = {}) {
  const show = extra.fmt || (v => (typeof v === 'number' ? num(v) : v));
  const out = [[show(correct), why]]; const seen = new Set([out[0][0]]);
  for (const [v, reason] of wrongs) { const s = show(v); if (out.length < 4 && !seen.has(s)) { seen.add(s); out.push([s, reason || slip]); } }
  for (let k = 1; out.length < 4 && typeof correct === 'number'; k++) {
    const step = Number.isInteger(correct) ? 1 : 0.5;
    for (const v of [correct + k * step, correct - k * step]) { const s = show(v); if (out.length < 4 && v >= Math.min(0, correct) && !seen.has(s)) { seen.add(s); out.push([s, slip]); } }
  }
  // text fallbacks: nudge the first number in a text answer, or the angle/shading of a figure
  for (let k = 1; out.length < 4 && k < 12 && typeof correct === 'string'; k++) {
    let v = null;
    if (correct.startsWith('fig:')) { const o = JSON.parse(correct.slice(4)); v = 'fig:' + JSON.stringify(k % 3 === 1 ? { ...o, r: ((o.r || 0) + 90 * k) % 360 } : k % 3 === 2 ? { ...o, f: o.f ? 0 : 1 } : { ...o, m: o.m ? 0 : 1 }); }
    else if (/\d/.test(correct)) v = correct.replace(/\d+/, d => String(+d + k));
    if (v) { const s = show(v); if (!seen.has(s)) { seen.add(s); out.push([s, slip]); } }
  }
  return { stem, options: out.map(o => o[0]), why: out.map(o => o[1]), ans: 0, ...extra };
}

const PTS = { square: '10,10 50,10 50,50 10,50', triangle: '30,8 52,46 8,46', diamond: '30,6 52,30 30,54 8,30', pentagon: '30,7 52,23 44,50 16,50 8,23', hexagon: '19,10 41,10 52,30 41,50 19,50 8,30', flag: '18,8 46,18 26,28 26,52 18,52' };
export function Fig({ spec }) {
  if (spec === '?') return <span className="fig q">?</span>;
  let o; try { o = JSON.parse(spec.slice(4)); } catch { return <span>{spec}</span>; }
  const n = Math.min(o.n || 1, 6), fill = o.f ? 'currentColor' : 'none';
  const one = k => o.s === 'circle' ? <circle key={k} cx="30" cy="30" r="21" fill={fill} /> : <polygon key={k} points={PTS[o.s] || PTS.square} fill={fill} />;
  return <span className="fig" role="img" aria-label={`${n > 1 ? n + ' ' : ''}${o.f ? 'shaded ' : ''}${o.m ? 'mirrored ' : ''}${o.s}${o.r ? ' turned ' + o.r + ' degrees' : ''}`}>
    {Array.from({ length: n }, (_, k) => <svg key={k} viewBox="0 0 60 60" width={n > 1 ? 28 : 56} height={n > 1 ? 28 : 56} stroke="currentColor" strokeWidth="3" strokeLinejoin="round">
      <g transform={`rotate(${o.r || 0} 30 30)${o.m ? ' translate(60 0) scale(-1 1)' : ''}`}>{one(k)}</g></svg>)}
  </span>;
}
export const Content = ({ v }) => (typeof v === 'string' && v.startsWith('fig:') ? <Fig spec={v} /> : <span>{v}</span>);
const HUES = ['var(--c1)', 'var(--c2)', 'var(--c3)', 'var(--c4)'];
export function Chart({ chart }) {
  const { type, labels, values } = chart, max = Math.max(...values);
  if (type === 'pie') {
    let a = -Math.PI / 2; const tot = values.reduce((x, y) => x + y, 0);
    return <div className="pie"><svg viewBox="0 0 200 200" width="180">{values.map((v, i) => {
      const b = a + (v / tot) * 2 * Math.PI, p = t => `${100 + 90 * Math.cos(t)},${100 + 90 * Math.sin(t)}`;
      const d = `M100,100 L${p(a)} A90,90 0 ${b - a > Math.PI ? 1 : 0} 1 ${p(b)} Z`; a = b;
      return <path key={i} d={d} fill={HUES[i % 4]} stroke="var(--card)" strokeWidth="2" />;
    })}</svg><ul>{labels.map((l, i) => <li key={l}><i style={{ background: HUES[i % 4] }} />{l}: <b>{values[i]}%</b></li>)}</ul></div>;
  }
  if (type === 'picto') return <div className="picto"><p>Each ● = 10</p>{labels.map((l, i) => <div key={l}><span>{l}</span><span className="dots">{'●'.repeat(values[i] / 10)}</span></div>)}</div>;
  const W = 360, H = 190, bw = (W - 20) / values.length, y = v => H - 28 - (v / max) * (H - 55), x = i => 10 + i * bw + bw / 2;
  return <svg className="chart" viewBox={`0 0 ${W} ${H}`}>
    <line x1="8" x2={W - 8} y1={H - 28} y2={H - 28} stroke="var(--line)" />
    {type === 'line' && <polyline points={values.map((v, i) => `${x(i)},${y(v)}`).join(' ')} fill="none" stroke="var(--accent)" strokeWidth="2.5" />}
    {values.map((v, i) => <g key={i}>
      {type === 'line' ? <circle cx={x(i)} cy={y(v)} r="4" fill="var(--accent)" /> : <rect x={x(i) - (type === 'hist' ? bw / 2 : bw * 0.32)} y={y(v)} width={type === 'hist' ? bw - 1 : bw * 0.64} height={H - 28 - y(v)} fill="var(--accent)" />}
      <text x={x(i)} y={y(v) - 8} textAnchor="middle">{v}</text><text x={x(i)} y={H - 10} textAnchor="middle">{labels[i]}</text></g>)}
  </svg>;
}
export const Stimulus = ({ q }) => <>
  {q.passage && <blockquote>{q.passage}</blockquote>}
  {q.table && <div className="scroll"><table><thead><tr>{q.table.head.map(h => <th key={h}>{h}</th>)}</tr></thead><tbody>{q.table.rows.map((r, i) => <tr key={i}>{r.map((c, j) => <td key={j}>{c}</td>)}</tr>)}</tbody></table></div>}
  {q.chart && <Chart chart={q.chart} />}
  {q.figs && <div className="figrow">{q.figs.map((f, i) => <Fig key={i} spec={f} />)}</div>}
</>;

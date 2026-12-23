// Exports the syllabus and the curated (non-generated) questions of the Artifact into JSON seed files.
// Usage (needs esbuild): npx esbuild scripts/export_artifact_seed.mjs --bundle --platform=node --format=esm --outfile=/tmp/export.mjs && node /tmp/export.mjs
import { writeFileSync, mkdirSync } from 'node:fs';
import { SUBJECTS, LEAVES } from '../reference/artifact/src/syllabus.js';
import { ALL } from '../reference/artifact/src/bank.js';

const out = 'backend/app/resources/seed';
mkdirSync(out, { recursive: true });
const syllabus = SUBJECTS.map(s => ({ code: s.id, name: s.name, description: s.desc,
  leaves: s.leaves.map(l => ({ key: l.key, topic_code: l.topic, topic_name: l.topicName, group: l.group || null, name: l.name })) }));
writeFileSync(`${out}/syllabus.json`, JSON.stringify(syllabus, null, 1));
const row = q => ({
  external_id: q.id, leaf: q.leaf, difficulty: q.d, stem: q.stem, passage: q.passage || null,
  options: q.options, answer: q.ans, explanations: q.why || [], concept: q.concept || null, tip: q.tip || null,
  extra: { figs: q.figs, table: q.table, chart: q.chart } });
const isGen = q => /#g\d+$/.test(q.id);
const curated = ALL.filter(q => !isGen(q)).map(row), legacy = ALL.filter(isGen).map(row);
writeFileSync(`${out}/curated_questions.json`, JSON.stringify(curated));
// Questions the Artifact produced with its JavaScript generators; kept so no category loses content until its Python generator replaces it.
writeFileSync(`${out}/legacy_generated_questions.json`, JSON.stringify(legacy));
console.log('subjects', SUBJECTS.length, 'leaves', LEAVES.length, 'curated', curated.length, 'legacy generated', legacy.length);

# Leaf and generator audit

Audit date: 2026-12-24, repository state `38e2354` (branch `main`). Evidence comes from running `scripts/audit_leaves.py`
(read-only, not used at runtime) and from reading the source. The full per-leaf table is in
[LEAF-INVENTORY.md](LEAF-INVENTORY.md) (generated). Statements are marked **Verified** (checked against code or a run),
**Recommendation**, or **Assumption**.

## 1. Executive summary

- **Verified.** The syllabus has 4 subjects, 19 topics and 473 leaves. 209 leaves have a Python generator (Verbal 81 of 81,
  Numerical 79 of 85, Analytical 49 of 88, General Information 0 of 219). The other 264 are served only from stored questions.
- **Verified.** Counts of stored questions per leaf are very uneven. 243 leaves hold exactly 3 stored questions (all 219 General
  Information leaves, plus 24 in Analytical and Numerical). Those leaves repeat after three questions in a session or two.
- **Verified, serious.** Two leaves that share a generator function can produce the *same* question, because
  `QuestionDraft.content_hash` does not include the leaf and `question_stats.content_hash` is unique. 28 leaf pairs overlap
  in a seeded probe; some are fully identical (section 10, finding F1). This affects per-leaf mistake review and spaced
  review, which the project treats as per-leaf.
- **Verified.** 39 generated leaves hardly change when difficulty changes (section 10, finding F3). Difficulty is a label there.
- **Verified.** 27 generated leaves have a small question space (under 40 distinct questions in 300 probe draws). Most are
  A6 reading leaves built from 9 English and 4 Filipino passages.
- **Recommendation.** Keep the current "family plus per-leaf name" approach, but make the leaf-specific rules explicit, give
  shared functions a validated per-leaf configuration, key per-question statistics by (leaf, hash), and stop registering one
  function for leaves whose learning objectives differ. General Information (219 leaves) should stay curated, and the
  curated bank needs to grow before generator work there.
- **Not done.** Question *correctness* of the 3,400 stored questions was not re-verified item by item. Section 10 says what was
  and was not checked.

## 2. Verified syllabus counts and source of truth

The authoritative syllabus is `backend/app/resources/seed/syllabus.json` (exported once from the original Artifact's
`src/syllabus.js` by `scripts/export_artifact_seed.mjs`; the Artifact source is kept in `reference/artifact/`). It is loaded
by `backend/app/services/seed.py`, which only adds missing rows and never deletes.

| Subject | Topics | Leaves |
|---|---|---|
| A Verbal Ability | 6 (A1 to A6) | 81 |
| B Numerical Ability | 3 (B1 to B3) | 85 |
| C Analytical Ability | 6 (C1 to C6) | 88 |
| D General Information | 4 (D1 to D4) | 219 |
| **Total** | **19** | **473** |

Leaf key format (verified): `topic/name` or `topic/group/name`, for example `A1/Synonyms`, `B1/Fractions/Proper fractions`.
Leaf keys are unique (asserted by the audit script). A seeded temporary database has 473 `question_categories` rows and
the stored-question counts equal the counts read from the two seed files. No seed question refers to a leaf that is not in the
syllabus.

## 3. Current question-source and generator coverage

The source labels below come from stored questions only; every generated leaf is also generated. Sources: `curated_questions.json` (1,056 questions: D 657, A 243, C 156), `legacy_generated_questions.json` (2,364 questions
exported from the Artifact's own JavaScript generators: B 1,086, A 820, C 458), and Python generators registered in `app/main.py`.

| Source class (per leaf) | Leaves |
|---|---|
| generated + curated (+ legacy for 8 of them) | 96 (A 81, C 15) |
| generated + legacy | 113 (B 79, C 34) |
| curated only | 248 (D 219, C 29) |
| legacy only | 16 (C 10, B 6) |
| no source | 0 |

Generator coverage by topic: A1 16/16, A2 10/10, A3 15/15, A4 13/13, A5 12/12, A6 15/15, B1 41/47, B2 12/12, B3 26/26,
C1 0/12, C2 25/25, C3 2/12, C4 0/8, C5 0/9, C6 22/22, D 0/219.
The six B1 Number systems leaves (Natural, Whole, Integers, Rational, Irrational, Real numbers) are concept leaves with 3 stored questions each.

Verbal generators that need the WordNet corpus (5 leaves: Synonyms, Antonyms, three Context clues leaves) are registered only when
`app/services/wordnet_status.available()` is true; the audit ran with WordNet on.

## 4. Existing generator implementations

Two registries exist (**Verified**): `FAMILIES` in `generators/numerical/helpers.py` (filled by the `fam()` decorator; used by Numerical,
Analytical and the rule-based grammar code) and `TABLE` in `generators/verbal/bank.py` (filled by `leaf()`; used by the table-driven
vocabulary, paragraph and reading code). `registry.py` maps leaf key to a generator object. The WordNet generator is a class of its own.

| Module | Leaves | Pattern implemented | Reproducible by seed | Notes |
|---|---|---|---|---|
| `numerical.arithmetic` | 41 | Arithmetic, fractions, decimals, percent, ratio, number theory, exponents | Yes | Some functions registered for several leaves (e.g. `forms` for Proper, Improper, Mixed) |
| `numerical.sequences` | 12 | Number sequences | Yes | |
| `numerical.word_problems` | 26 | Templated word problems (ages, work, rates, finance, quantity) | Yes | |
| `analytical.logic` | 25 | Truth tables, equivalences, argument forms, syllogisms | Yes | Answers recomputed independently in `tests/test_analytical_generators.py` |
| `analytical.data_interp` | 22 | Tables, bar, line, pie, histogram data with computed answers | Yes | Figure data sits in `QuestionDraft.extra` |
| `analytical.patterns` | 2 | Number and symbol patterns; odd one out | Yes | |
| `verbal.wordnet_vocab` | 5 | Synonym, antonym and context-clue questions from WordNet | Yes | Distractors can be loose; documented in STATUS.md |
| `verbal.grammar`, `grammar2` | 35 (18 + 17) | Item = template + one controlled error; wrong options from checked tables | Yes | Includes 3 leaves that reuse a function from another leaf |
| `verbal.vocab` | 12 | Table lookups: homophones, senses, idioms, confused words, affixes, roots, figures of speech, Filipino words, context clues | Yes | Tables in `vocab_data.py`, `vocab_data2.py` |
| `verbal.paragraph` | 14 | A5 organization from topic and pattern tables; A2 relationships; A4 phrases and arrangement | Yes | Tables in `paragraph_data.py` |
| `verbal.reading` | 15 | A6 questions written against 9 English and 4 Filipino passages | Yes | Table in `reading_data.py` |

**Verified for every registered generator** (probe: 100 seeded draws at each of 3 difficulties, 209 generators): 0 exceptions,
0 validator failures, 0 mismatches of the difficulty tag, identical output for identical seeds. The probe checks structure
(four unique non-empty options, an in-range answer, one explanation per option), not semantic correctness.

Runtime pipeline (`services/questions.py`): when a generator exists it is used with probability 0.7 (always when no stored
question exists), up to 25 attempts, each run through `validators/question.validate` including a within-session duplicate check;
on repeated failure the curated bank is used. The seed for every generated question is stored on the draft.

## 5. Recommended reusable generator families

**Recommendation.** Keep reuse at the level of a *family function plus a per-leaf configuration*, not one class per leaf and not one
giant function. Families that are already shared and sound:

| Family | Shared across | Why it is sound |
|---|---|---|
| Fraction-form conversions | 3 leaves share `numerical.arithmetic.forms` | Only partly: see F2 |
| Percent applications (`pct_apply`) | Discounts, Markup and markdown, Commission, Tax, Simple interest | One function that branches on the leaf name; Commission, Tax and Simple interest each get their own branch, but Discounts and Markup and markdown share one (F1) |
| Arithmetic and geometric sequences | `numerical.sequences` | One sequence builder per rule |
| Logic forms | C2 leaves registered through lambdas (one lambda serves up to 7 leaves) | Each leaf names its form |
| Grammar items with controlled error | 35 A2/A3/A4 leaves | One pattern: frame + one wrong filler per distractor |
| Table lookup with sampled distractors | 12 A1 leaves, `bank.mcq` | One pattern: row, ask, sample wrong rows |
| Passage + question | 15 A6 leaves | One passage table, one function per question type |

Proposed shared shape (simplest design that makes rules explicit and testable):

```python
@dataclass(frozen=True)
class LeafSpec:              # one per leaf key, in Python next to the generator that uses it
    key: str                 # must exist in syllabus.json (checked at import and in a test)
    fn: Callable             # the family function
    concept: str
    tip: str
    config: Mapping[str, object] = field(default_factory=dict)   # e.g. {"form": "improper"}
```

The family function receives the spec, so `forms(r, d, spec)` reads `spec.config["form"]` instead of testing `k.endswith(...)`.
Configuration stays in Python, not in the database: it changes with code, needs type checks, and must stay in step with the tests
(**Assumption:** typed data files are only worth it if non-programmers will edit configurations). Each spec is validated against the
syllabus when the module is imported, and a family-level test runs every spec of a family with the same checks.

## 6. Complete leaf to generator or curated-source mapping

**Complete.** All 473 leaves are in [LEAF-INVENTORY.md](LEAF-INVENTORY.md): leaf key, source class, implementing function (with the
number of leaves sharing it), stored questions by difficulty for the curated and legacy pools, probe variety per difficulty, and flags.
The learning objective is not stored anywhere in the repository except as the leaf name and the topic name; the inventory does not
invent more detail than that (**Assumption:** a leaf's objective is read from its name and topic).

## 7. Leaf-specific configuration requirements

Examples showing one family, different rules, independent progress (progress is per `question_categories.id` in `study_progress`, and
per question in `question_stats`):

1. `A2/Transitional words` and `A5/Paragraph coherence and cohesion` share `grammar.transitions`. Both ask for a transition word, but
   A5 should present a short paragraph and ask about the link between two of its sentences. Needs a config `{"frame": "sentence" | "paragraph"}`.
2. `B1/Fractions/Proper fractions`, `Improper fractions` and `Mixed numbers` share `arithmetic.forms`. Needs `{"form": "proper" | "improper" | "mixed"}`
   so that Proper fractions asks about proper fractions (identify, compare, order), Improper asks to convert and compare improper fractions, and so on.
3. `B1/Percentages/Discounts` and `Markup and markdown` share one branch of `pct_apply` (both ask for a sale price after a discount); Markup and markdown
   needs its own scenario (cost, mark-up percent, selling price). Commission, Tax calculations and Simple interest already have their own branches.
4. `A4/Active and passive voice`, `A4/Direct and indirect speech` and `A4/Sentence transformation` share two functions. Transformation should
   mix them with a config `{"types": ["voice", "speech"]}` and, ideally, add sentence-type changes.
5. `C2/Argument validity/Modus ponens` and `Modus tollens` use one form each, which is correct, but have only 18 distinct questions
   each; config should add vocabulary frames (subject domains) rather than more code.

## 8. Categories that should remain curated

- **General Information, 219 leaves (D1 77, D2 38, D3 50, D4 54).** Content is factual (Constitution, RA 6713, human rights, environmental law).
  Generating facts without a verified offline source risks wrong answers. Currently each leaf has exactly 3 stored questions, so the
  priority is more verified, referenced questions; no generator work is recommended. **Assumption:** the user wants to write or review
  these questions; the audit did not check the existing 657 for factual accuracy.
- **B1 Number systems, 6 leaves.** Concept definitions (natural, whole, rational, irrational, real); a small curated bank with a handful of
  variants is enough, or a small family of classification questions ("Which of these is irrational?") could be built and verified.
- **C4 critical reasoning (8) and C5 drawing conclusions (9).** Need passages written by a person. The 17 leaves have 3 stored questions each.

## 9. Categories needing specialised algorithms or offline resources

- **C1 word analogy (12 leaves).** Needs a verified word-relation resource (WordNet has hypernym, meronym and antonym links usable for several
  relations) plus screening like the WordNet vocabulary code; "worker-to-workplace" and "tool-to-user" need curated pairs.
- **C3 figure problems (10 leaves).** Needs a shape renderer (SVG) with transformations (rotation, reflection, symmetry), and independent verification
  of answers by geometry code. This is the largest generator task left.
- **A6 and A5.** Done with small tables; more passages and paragraphs are the only way to widen variety. Licences for any imported text must be recorded.
- **A1 Idioms, Filipino vocabulary, confused words.** Tables of 50, 59 and 51 entries were hand-written; the Filipino entries have not been reviewed by a
  Filipino-language expert (**unknown**, section 15).

## 10. Question-quality, duplication and difficulty issues

**F1 (Verified, High; resolved 2026-12-25 for every pair except the intentional A6 mixes, see CHANGELOG and `scripts/probe_leaf_overlap.py`).** Cross-leaf identical questions. The probe (150 draws per leaf and difficulty, then compare hash sets across leaves) found 28
leaf pairs that produce identical questions. Fully identical spaces: `B1/Decimals/Decimal operations` and `Decimal place values` (449 of 449),
`A2/Articles` and `A3/Incorrect article usage` (444 of 444, a different question format would be needed), `B1/Percentages/Discounts` and
`Markup and markdown` (406), `A2/Transitional words` and `A5/Paragraph coherence and cohesion` (379), `A3/Faulty parallelism` and
`A4/Parallel sentence construction` (367), `B2/Arithmetic sequences`, `Difference patterns`, `Increasing patterns` (322 each), `Proper` and
`Improper fractions` (221). The A6 overlaps are intentional (`English reading comprehension` mixes the other A6 question types).
Consequence: `question_stats.content_hash` is unique (`models/progress.py`) and `services/progress.apply_attempt` looks a row up by hash only, so the
second leaf's attempt updates the first leaf's row, which keeps the first leaf's `category_id`. Mistake and due lists filtered by category can
then show a question under the wrong leaf. Per-leaf `study_progress` is unaffected because it is derived from answers by category.

**F2 (Verified, High; resolved 2026-12-25 for the leaves listed in F1).** One function for leaves with different objectives. Example: `arithmetic.forms` (lines 66 to 72) branches on `k.endswith("Mixed numbers")`
only; Proper and Improper fractions get the same "write as improper fraction" item, so "Proper fractions" never tests proper fractions.

**F3 (Verified, Medium).** Difficulty has no effect on 39 generated leaves (A 26, B 7, C 6): the probe's difficulty 1 and difficulty 3 question sets
overlap by more than 50 percent. Many of these are small question spaces where overlap is expected (A3 Dangling modifiers 100 percent), but the
A6 leaves and the grammar items simply ignore the `difficulty` argument. The difficulty tag is correct on every draw, which is not the same as the
question being harder.

**F4 (Verified, Medium).** Low variety: 27 leaves with fewer than 40 distinct questions in 300 draws (listed in the inventory and in STATUS.md).
Repeats inside one session are prevented (`validate(seen_hashes=...)`); repeats across sessions are not.

**F5 (Verified, High).** Stored-question volume. 243 leaves have exactly 3 stored questions. 164 stored-only leaves (D 158, B1 Number systems 6) have no stored question at difficulty 3,
and the six Number systems leaves also have none at difficulty 2; asking for a missing difficulty falls back to whatever exists (`services/questions.draw`: `same or curated`).

**F6 (Verified, Medium).** Duplicate suppression at seed time is global: `seed.seed()` skips a question whose hash already exists anywhere, so
identical text intended for two leaves is stored under only one. The audit found no leaf made empty by this (file counts equal database counts).

**Not verified.** Correctness of individual stored questions, factual accuracy of D content, Filipino-language quality, WordNet distractor quality beyond the
existing tests, and visual rendering of every figure type. Independent-answer tests exist for Numerical (`test_numerical_generators.py`, 171 tests),
Analytical (`test_analytical_generators.py`) and the new Verbal families (a/an by pronunciation with cmudict, homophones with cmudict, subject-verb
agreement, voice, ordering).

## 11. Documentation versus source

| Document statement | Source reality | Action |
|---|---|---|
| README "Python generators create fresh questions: ... Numerical ... and WordNet-based Synonyms, Antonyms and Context clues" | 209 leaves in all four Verbal topics, Analytical and Numerical | README updated in this change |
| `docs/PHASE-1-extraction-architecture-plan.md`: "nothing implemented" | Written before implementation; the standalone repository is implemented | Banner added to that file |
| Phase 1 proposed `Generator` Protocol and a registry | Implemented in `generators/base.py` and `registry.py` as proposed | None |
| Phase 1 proposed a single registry mechanism | Two registration helpers coexist (`fam` and `bank.leaf`) | Recommendation in section 5 |
| STATUS.md said 165 of 473 | 209 after the A1, A5, A6 work | STATUS.md updated (earlier today) |
| `scripts/setup.sh` installs `requirements.txt` only | cmudict-based tests are skipped unless `requirements-dev.txt` is installed | Documented in TODO.md |

## 12. Architectural risks and trade-offs

1. **Stat identity (F1).** The cheapest correct fix is a composite unique key (`category_id`, `content_hash`) via an Alembic migration with a data
   check; changing the hash to include the leaf would orphan existing `question_stats`, `session_questions.content_hash` history and the unique `questions.content_hash`.
2. **Two registries.** Small cost today; confusing for new contributors. Merge when the `LeafSpec` change is made.
3. **Hand-written tables.** Cheap to audit, small in space. The tradeoff is variety versus correctness; each table has data-consistency tests.
4. **Generator probability 0.7.** A leaf with a good generator still serves curated questions 30 percent of the time; when the curated bank is tiny it repeats quickly.
5. **Config changes and old sessions.** Safe: sessions store a full snapshot in `session_questions.snapshot_json`; `question_stats` is keyed by content, so
   changing a generator makes old statistics refer to questions that may never appear again (harmless).
6. **Concurrency.** NLTK WordNet reads are serialised with `WN_LOCK`; the rest of the generators are pure functions of the seed.

## 13. Prioritised implementation recommendations

1. Make `question_stats` unique per (category, hash); add a test using two leaves that share a function (F1). Alembic 0003, backup before migrating (already done by `migrate.upgrade`).
2. Fix F2: give `forms`, `pct_apply`, the decimal and sequence functions per-leaf rules, and add a family test that asserts two leaves of a family do not share more than a small fraction of questions.
3. Write more stored questions for the 243 leaves with 3 questions, starting with D1 and D2, each with a source reference; add difficulty 3.
4. Make the grammar and A6 generators honour difficulty, or relabel difficulty as "not applicable" in the UI for those leaves.
5. Widen the thin tables: A6 passages (target 30), A5 patterns, A3 punctuation and modifiers, C2 forms.
6. C1 analogies from WordNet relations with screening; C3 figures with an SVG renderer and geometric verification.
7. Merge the two registries into `LeafSpec` and add a syllabus-key check for every registration (extend the existing C-key test).

## 14. Testing strategy

- **Family level.** For every family function: validity, determinism by seed, the correct option is derived independently of the generator's own data (examples:
  `test_grammar_generators.py` subject-verb analysis, `test_vocab_generators.py` cmudict homophones), no distractor that is also correct.
- **Leaf level.** Each leaf key registered exists in the syllabus; each leaf's questions at difficulty 1, 2 and 3 pass validation; two leaves of one family
  differ by their configuration (needs the F2 fix first).
- **Integration.** `tests/test_exam.py` and `test_analytics.py` run sessions end to end; add a session that answers one shared-hash question under two leaves and
  checks both mistake lists (fails today, see F1).
- **Probe.** `scripts/audit_leaves.py` is the repeatable cross-check of syllabus, seed files, database and generators.

## 15. Explicit unknowns that need a human decision

1. Should General Information stay curated-only? If so, who supplies and reviews the sources, and what citation format is required?
2. Who reviews the Filipino vocabulary, sawikain and passages?
3. Is the composite key (`category_id`, `content_hash`) acceptable, which means a question shown under two leaves has two separate review histories?
4. Should shared leaves (for example `A2/Articles` and `A3/Incorrect article usage`) show different formats, or is identical content acceptable?
5. Is a difficulty label required for every leaf, including leaves where only one level makes sense (A3 punctuation)?
6. Minimum acceptable bank size per leaf (the audit used a flag below 10 stored questions for stored-only leaves and below 40 distinct for generated leaves; both numbers are the auditor's choice, not a project rule).

## Commands run for this audit

- `PYTHONPATH=backend .venv/bin/python scripts/audit_leaves.py --draws 100` (writes `docs/LEAF-INVENTORY.md`): syllabus 4 subjects, 19 topics, 473 leaves;
  database categories 473; no seed question for an unknown leaf; no file/database count mismatch; 209 generated leaves; 0 probe failures.
- A separate probe (150 draws per leaf and difficulty, hash sets compared across leaves) produced the 28 overlapping leaf pairs in F1; it is not committed as a script.
- `cd backend && pytest`: 287 passed. `cd frontend && npm test`: 31 passed. `npm run build` (type check and production build): succeeded.

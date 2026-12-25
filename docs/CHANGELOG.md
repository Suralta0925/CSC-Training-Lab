# Changelog

Reconstructed from `git log` and the documents in `docs/`. Dates are commit dates. Types: **feature**, **fix**, **data**, **architecture**, **docs**.

## 2026-12-26
- **architecture** Frontend package manager changed from npm to pnpm 10.28 (`packageManager` field, `pnpm-lock.yaml` imported from `package-lock.json` so versions are unchanged, `onlyBuiltDependencies: [esbuild]`). `setup.sh` and `run.sh` use `pnpm install --frozen-lockfile` and enable pnpm through Corepack if it is missing. `package-lock.json` removed.
- **data** T3 third increment. 120 sourced questions for the 15 D1 "Other constitutional articles" leaves (Articles IV to XVIII); each leaf now has 10 to 11 stored questions. 482 hand-written questions in total for 66 leaves. Leaves with audit flags: 249 to 234. One fact from a source summary (a limit on sequestration orders) disagreed with my reading of Article XVIII, Sec. 26, so it was left out.

## 2026-12-25
- **data** T3 second increment. 115 sourced questions for the 16 D1 Bill of Rights leaves (Article III and related provisions); each leaf now has 10 to 11 stored questions. 362 hand-written questions in total for 51 leaves. Questions resting on doctrine (not constitutional text) say so in their reference. The death-penalty question notes that RA 9346 prohibits it today.
- **data** T3 first increment. 247 hand-written, sourced questions for 35 D1 leaves (Fundamental principles, Legislative, Executive, Judicial, Constitutional Commissions); each leaf now has 10 to 11 stored questions at all three difficulties. New seed file `curated_questions_d.json` built by `scripts/build_curated_d.py` from `scripts/content/d1_*.py`; seed version 3 delivers it to existing databases without touching history. Every question cites a constitutional section in `extra.ref`. New `docs/CONTENT-SOURCES.md` (what was and was not verified; no human review yet). 4 new tests; 343 backend tests. Leaves with audit flags: 300 to 265.
- **fix / data** Audit F1/F2 resolved (T2). Leaves that shared one generator function now each ask their own kind of question; the overlap probe (`scripts/probe_leaf_overlap.py`, new) reports 0 pairs above 10 percent shared questions (was 16 of 28 pairs). Reworked: B1 Proper/Improper fractions and Mixed numbers, Decimal operations vs Decimal place values (new), Discounts vs Markup and markdown (new formats, successive discounts, percent markdown), Percentage change vs Percentage increase and decrease (reverse problems), B2 Arithmetic/Increasing/Decreasing/Missing-number/Difference patterns and Geometric vs Multiplication and division patterns, B3 Combined work rates vs Time required, A3 Incorrect article usage (find the wrong article), A5 Paragraph coherence (paragraph context and relationship questions), A4 Parallel sentence construction (best revision with "No change is needed"), A4 Sentence transformation (negative and question forms). 49 new tests (`test_leaf_overlap.py`); 339 backend tests.
- **fix** Real defects found while doing this: B1 percent generators used floor division on amounts that were not multiples of 100, so some answers were wrong (for example 5 percent off P50, or 12 percent of 20); amounts are now multiples of 100 and tests recompute them exactly. Two defects in the new generators (an auto-padded duplicate improper fraction; a trailing zero missing from a number shown in a place-value question) were caught by the new tests and fixed before merge. Questions generated before this change have different content hashes, so their statistics are not carried to the new questions; stored history and snapshots are untouched.
- **fix / architecture** Audit F1 resolved. `question_stats` is now unique per `(category_id, content_hash)` (migration `0003_question_stats_per_leaf`, table rebuilt, all rows kept). `repo.stat` and `repo.latest_snapshot` take the category; mistakes mode, `/mistakes`, and the Notebook list key use leaf plus hash. The JSON export now includes each statistic's leaf. 3 new tests (`test_stats_per_leaf.py`); 290 backend tests.

## 2026-12-24
- **docs** Documentation system (`ARCHITECTURE`, `DECISIONS`, `CHANGELOG`, `TODO`, `SESSION-HANDOFF`), `LEAF-GENERATOR-AUDIT.md`, generated `LEAF-INVENTORY.md`, `scripts/audit_leaves.py`.
- **feature** (`38e2354`, `031f79c`, `3cdf53f`) Verbal A1 vocabulary, A2 relationships and contextual vocabulary, A4 phrase identification and arrangement, A5 paragraph organization, and A6 reading generators. All 81 Verbal leaves now have a generator. 287 backend tests.
- **feature** (`310b708`, `baad288`) 32 rule-based grammar generators (A2, A3, A4). A mock-exam duplicate check was tightened (it compared stem and options only).
- **feature** (`fae0144`, `65e53c5`) Analytical generators: C2 logic (25), C3 number/symbol patterns and odd one out (2), C6 data interpretation (22), with independently recomputed answers.
- **feature** (`9341105`, `9de2270`) Analytics, progress page, category page, JSON export, progress reset, docs.
- **fix** Progress counted answers from unsubmitted timed sessions; submit now sets `submitted_at` first and queries exclude unsubmitted timed answers.

## 2026-12-23
- **feature** (`bbb3751`, `9e60d28`) React frontend, static serving with SPA fallback.
- **fix** WordNet thread race; NLTK reads are serialised with `WN_LOCK`.
- **feature** (`9906499`, `a402147`) Offline WordNet generators for Synonyms, Antonyms and three Context clues leaves.
- **feature** (`b394b2d`, `2a4ddfa`) 79 Numerical generators, legacy generated pool, independent answer recomputation tests.
- **feature** (`49d7101`, `0c787e1`) Examination engine: sessions, timers, scoring, spaced review, mistake review, progress, catalog API.
- **data** (`7d644d7`, `f0945d7`) Artifact reference snapshot, JSON seed (4 subjects, 473 leaves, curated questions), seed loader, validator.
- **architecture** (`9411431`, `3d40bfc`) Backend foundation: SQLAlchemy models, Alembic initial migration, backup and restore, settings API, setup and run scripts.
- **docs** (`8b327a2`) Phase 1 extraction report and migration plan.

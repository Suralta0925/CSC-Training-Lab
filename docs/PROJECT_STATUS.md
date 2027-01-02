# PROJECT STATUS (learning overhaul)

Main checkpoint for the learning-experience overhaul started 2026-12-27. Older status (generator coverage, content counts): [STATUS.md](STATUS.md). Roadmap: [IMPLEMENTATION_PLAN.md](IMPLEMENTATION_PLAN.md). History: [DEVELOPMENT_LOG.md](DEVELOPMENT_LOG.md).

## Current state
- 2026-12-31: **active priority is the frontend redesign, UX first** (owner request). Phase A (audit, journeys, plan) is done: [UX-AUDIT.md](UX-AUDIT.md). Next: B1 fix the "Topic" label on unfinished sessions, then B2 new navigation shell. Lesson writing (D, 219 leaves), etymology and grammar feedback are paused, not dropped.
- 2026-12-28: tech-debt remediation done except the owner's sample review of stored questions (the owner confirmed there is no real data to rehearse on). See [TECH-DEBT.md](TECH-DEBT.md); the design and the plan for Phases 2 to 6 are in [SYSTEM-DESIGN.md](SYSTEM-DESIGN.md).
- Active phase: **Phase 1 (concept help panel): mechanism done, content in progress.** Phases 0 and 0.1 done.
- Completed phases: none of the overhaul yet. The earlier migration work is complete up to C (Analytical) generators; see STATUS.md.
- Baseline at start: `main` at `2004f65`, 497 backend tests passing, 32 frontend tests (counts from the last runs; not rerun at audit time).

## Verified findings (Phase 0, from the repository)
1. **Catalog is already data-driven.** `subjects` (code, name), `question_categories` (leaf_key, topic_code, topic_name, group_name, name) load from `resources/seed/syllabus.json`. No ENUM columns, no fixed subject columns. A leaf (473) is the unit of progress and works as the "concept".
2. **No examination entity.** `subjects.code` is globally unique (4 chars) and `question_categories.leaf_key` is globally unique. A second examination would collide on codes or keys and would appear in the same lists.
3. **CSC coupling found** (small):
   - `services/exam.py:13` `MOCK_DISTRIBUTION = {"A":45,"B":40,"C":45,"D":20}` (also 150 items / 190 minutes).
   - `frontend/src/pages/practice/Practice.tsx:16` defaults the subject to `'A'`.
   - Seeding reads one fixed `syllabus.json` and fixed curated files; `SEED_VERSION` is global.
   - Generator registry keys are CSC leaf keys (expected; generators are content, not the learning engine).
   The learning code (`services/progress.py`: attempts, mastery, spaced review `GAPS`) uses leaf ids and no CSC names. It is reusable as is.
4. **No concept relationships, lessons, etymology, XP, streak goals or achievements.** A streak is computed in analytics only (not stored, no goals).
5. **Feedback already explains every option.** Each question has one explanation per option plus `concept` and `tip`; `Feedback.tsx` shows them for correct and incorrect answers. Missing for Phase 3: rule name, corrected sentence, a second example, an explicit "why your answer is wrong" line, and structured grammar metadata (A2/A3 generators build items from template + controlled error, so this data exists at generation time).
6. **WordNet** is installed locally (definitions, synonyms, antonyms). There is no etymology data in the repository. Licensing of any etymology source is not yet evaluated.
7. **Question stats and history are keyed by `(category_id, content_hash)`** and sessions store full snapshots, so changing content does not erase history.
8. **SQL outside repositories** in `services/progress.py`, `analytics.py`, `userdata.py` (known, TODO L1).

## Deferred (preserved, not discarded)
All open items in [TODO.md](TODO.md) (T3 D-content, T3b, T4, T5, T8-T10, L1-L4) stay as written. They resume in Phase 6.

## Phase 1 status
- Done: `?` button on every category (subject page rows, category page), side panel with the full lesson layout, "Learn and search" in the navigation, offline search by name, alias, keyword and formula, honest "no lesson yet" state, prerequisites and related links that open other lessons.
- Content written: 167 lessons (46 Numerical, 39 Verbal, 29 Analytical, 53 General Information: analogies, symbolic logic, abstract reasoning, assumptions, conclusions, data interpretation) (B1: Percentages 4, Fractions 5, Decimals 3, Ratio and proportion 5, Other arithmetic 5, Operations and number systems 4; B2 sequences 5; B3 word problems 15). Covers all 473 of 473 leaves (the 219 General Information ones are all of D1 Constitution, D2 RA 6713, D3 human rights and peace, and D4 environment and disaster risk reduction): all 85 Numerical leaves, plus all 81 Verbal leaves (A1 to A6) and all 88 Analytical leaves (C1 to C6). Abstract-reasoning figures are described in text and arrows, since the lesson panel shows text only. Verbal lessons use multiple-choice items with an explanation for every wrong option; their wording is unreviewed. Status `authored`: arithmetic is recomputed by tests, wording has not been reviewed by a teacher.
- Missing content (not invented): lessons for the other 219 leaves, all General Information (D). Facts must be checked against official sources before they are written.

## Next exact action
Done as of 2027-01-02: UX redesign (Phases A to D except the items below), lessons for all 473 leaves, corrected-sentence feedback for A3 and A2 transition items.

Next, in order: Phase 3 rest (rule name, second example, A2 article items), Phase 2 etymology (source options and licence notes in [ETYMOLOGY-SOURCE.md](ETYMOLOGY-SOURCE.md); waiting for the owner to choose CC BY-SA data or hand-written notes), Phase 5 integration and validation, Phase 6 backlog (TODO.md, including T8), owner review of lessons and stored questions. Open UX checks: real screen reader, Firefox and Safari, long Filipino text.

## Files created or modified (Phase 1 first slice)
`backend/app/services/lessons.py`, `backend/app/resources/lessons/b1_percentages.json`, `backend/app/api/routes/catalog.py`, `backend/tests/test_lessons.py`, `frontend/src/components/Lesson.tsx` and `.test.tsx`, `layouts/Shell.tsx`, `pages/subjects/*`, `services/api.ts`, `types/api.ts`, `style.css`.

## Files created or modified (Phase 0.1)
`backend/alembic/versions/0004_examinations_prerequisites.py`, `backend/app/models/catalog.py`, `models/__init__.py`, `repositories/examinations.py` (new), `repositories/exam.py`, `services/content_pack.py` (new), `services/seed.py`, `services/exam.py`, `api/routes/catalog.py`, `resources/seed/csc_professional.json` (new), `frontend/src/pages/practice/Practice.tsx`, `backend/tests/test_examinations.py` (new), docs.

## Database changes
Migration `0004`: tables `examinations`, `concept_prerequisites`; column `subjects.examination_id` (backfilled to `csc_professional`). Upgrade from 0003 with data and downgrade are tested. Existing rows kept.

## Known bugs
None known. Fixed 2026-12-28: the Practice question-count field snapped to 1 while typing. Open limits are in TODO.md and TECH-DEBT.md.

## Tests
Latest, 2027-01-02: backend 897 passed, ruff and mypy clean; frontend 94 passed, eslint, prettier, `tsc` and `pnpm build` clean. GitHub CI passes on `main` (first confirmed 2027-01-01). Not verified: real screen reader, Firefox and Safari, macOS and Windows installs, Termux scripts (syntax only).
Latest, 2026-12-28 (after the tech-debt work): backend 580 passed (about 90 s under coverage, 98% lines), ruff and mypy clean; frontend 74 passed (88.6% statements), eslint, prettier and `tsc` clean, `pnpm build` ok; `pip-audit` and `pnpm audit --prod` report nothing. Not run: the CI workflow on GitHub, a browser pass after the Router 7 upgrade.
Earlier, 2026-12-27: backend 519 passed (497 before, 22 new in `test_examinations.py`); frontend 33 passed; `pnpm build` ok; app run on a fresh database: `/api/examinations` lists only CSC, 4 subjects with 81/85/88/219 leaves, a mock session has 150 items and a 190-minute deadline.
Not done: upgrade of a copy of the owner's real database (the tests use a synthetic 0003 database), browser check of the Practice page after the default-subject change.

## Architectural readiness
Done for the current need (D15): examinations, scoped catalog, prerequisite graph, validated content packs, mock layout in data, and a hidden second examination proven by tests. Not built: an examination chooser UI, a pack importer command or UI, pack questions loading (questions still load through `services/seed`).

# PROJECT STATUS (learning overhaul)

Main checkpoint for the learning-experience overhaul started 2026-12-27. Older status (generator coverage, content counts): [STATUS.md](STATUS.md). Roadmap: [IMPLEMENTATION_PLAN.md](IMPLEMENTATION_PLAN.md). History: [DEVELOPMENT_LOG.md](DEVELOPMENT_LOG.md).

## Current state
- Active phase: **Phase 0 and Phase 0.1 done. Phase 1 (concept help panel) next.**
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

## Next exact action
Phase 1: add concept lesson content storage (`concept_lessons`, keyed by leaf key, content-version aware), an API to read a lesson and search, and the `?` button on every leaf in the subjects and practice pages. Start with Numerical Ability (B) lessons, written from the existing leaf list; each lesson is marked verified or sample.

## Files created or modified (Phase 0.1)
`backend/alembic/versions/0004_examinations_prerequisites.py`, `backend/app/models/catalog.py`, `models/__init__.py`, `repositories/examinations.py` (new), `repositories/exam.py`, `services/content_pack.py` (new), `services/seed.py`, `services/exam.py`, `api/routes/catalog.py`, `resources/seed/csc_professional.json` (new), `frontend/src/pages/practice/Practice.tsx`, `backend/tests/test_examinations.py` (new), docs.

## Database changes
Migration `0004`: tables `examinations`, `concept_prerequisites`; column `subjects.examination_id` (backfilled to `csc_professional`). Upgrade from 0003 with data and downgrade are tested. Existing rows kept.

## Known bugs
None new. Open limits are in TODO.md.

## Tests
Done 2026-12-27: backend 519 passed (497 before, 22 new in `test_examinations.py`); frontend 33 passed; `pnpm build` ok; app run on a fresh database: `/api/examinations` lists only CSC, 4 subjects with 81/85/88/219 leaves, a mock session has 150 items and a 190-minute deadline.
Not done: upgrade of a copy of the owner's real database (the tests use a synthetic 0003 database), browser check of the Practice page after the default-subject change.

## Architectural readiness
Done for the current need (D15): examinations, scoped catalog, prerequisite graph, validated content packs, mock layout in data, and a hidden second examination proven by tests. Not built: an examination chooser UI, a pack importer command or UI, pack questions loading (questions still load through `services/seed`).

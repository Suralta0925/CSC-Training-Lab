# PROJECT STATUS (learning overhaul)

Main checkpoint for the learning-experience overhaul started 2026-12-27. Older status (generator coverage, content counts): [STATUS.md](STATUS.md). Roadmap: [IMPLEMENTATION_PLAN.md](IMPLEMENTATION_PLAN.md). History: [DEVELOPMENT_LOG.md](DEVELOPMENT_LOG.md).

## Current state
- Active phase: **Phase 0 (audit) done; Phase 0.1 (extensible architecture) next.**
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
Implement Phase 0.1: migration `0004` adding `examinations`, `subjects.examination_id`, `concept_prerequisites`; move the mock-exam structure into examination settings; API returns only active examinations; content-pack validator; test fixture with a hidden second examination.

## Files created or modified
This checkpoint: `docs/PROJECT_STATUS.md`, `docs/IMPLEMENTATION_PLAN.md`, `docs/DEVELOPMENT_LOG.md` (new).

## Database changes
None yet.

## Known bugs
None new. Open limits are in TODO.md.

## Tests
Done: baseline counts above. Required: migration upgrade on a copy of a real database, CSC regression (sessions, mock structure, progress), hidden-exam fixture, content-pack validation errors.

## Architectural readiness
Partial. Catalog and learning code are data-driven; there is no examination scope, concept graph or content pack yet (Phase 0.1).

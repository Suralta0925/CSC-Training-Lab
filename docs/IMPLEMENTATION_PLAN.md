# IMPLEMENTATION PLAN

Source: owner brief of 2026-12-27. Status lives in [PROJECT_STATUS.md](PROJECT_STATUS.md).

## Scope
In scope now: Civil Service Examination (Professional). **Future scope, not to be built now:** CSC Subprofessional, DOST JLSS, Science content, college entrance and scholarship examinations. No Science or DOST content, no visible second examination.

## Re-prioritisation of 2026-12-31
The owner moved the full frontend redesign (UX first) ahead of the remaining features. Order now: UX audit (done), UX and navigation restructuring, visual redesign, responsive and accessibility pass, browser testing, then the rest of the table below. Details and steps: [UX-AUDIT.md](UX-AUDIT.md). DOST JLSS and Science content remain out of scope.

## Order and dependencies
| # | Phase | Depends on | Size |
|---|---|---|---|
| 0 | Audit and roadmap | none | done |
| 0.1 | Extensible architecture: `examinations`, subject scope, concept prerequisites, content-pack validator, hidden test exam | 0 | done 2026-12-27 |
| 1 | Concept help panel: lesson content, `?` icon on every leaf, offline search | 0.1 | mechanism done 2026-12-27; content in progress (114 lessons, 254 of 473 leaves) |
| 2 | Vocabulary etymology: licensed offline dataset, word panel, word families, roots and affixes | 0.1; licence check | medium |
| 3 | Grammar feedback: structured rule, corrected sentence, second example, "your answer" line, for A2/A3 first | 0 | medium |
| 4 | UI/UX redesign and gamification: XP, streaks, daily goals, achievements, learning path, dashboard | 1 to 3 give it content; XP needs events from the learning engine | large |
| 5 | Integration and validation | 1 to 4 | medium |
| 6 | Resume deferred tasks (TODO.md) | 5 | as listed |

## Principles
- Reuse what exists: leaf = concept, `study_progress` = mastery, `question_stats` = spaced review, per-option explanations.
- One small migration per need; never drop data; backup before migrating (already automatic).
- Stable keys, never positions or display names. Content version is separate from student progress.
- Only verified content is shipped as content; sample data is labelled sample and kept to tests.
- No placeholder UI reported as complete.

## Phase 0.1 specification
- `examinations`: `id`, `key` (stable, unique, e.g. `csc_professional`), `name`, `description`, `exam_type`, `content_version`, `is_active` (visible to users), `sort_order`, `settings_json` (mock structure, assessment types).
- `subjects.examination_id` (backfilled to CSC); `code` unique per examination.
- `concept_prerequisites(concept_id, prerequisite_id)`, many-to-many, no cycles (validated).
- Mock-exam structure read from examination settings, not constants.
- API lists active examinations only; subjects and progress are scoped to the active examination.
- Content pack = one JSON file: manifest (`pack_id`, `examination_key`, `version`, `schema_version`), subjects, leaves with stable keys, optional prerequisites. Validator reports every problem; import is add-or-update by key and never touches attempts, stats or sessions.
- Acceptance: the 8 criteria of brief section 4.9, checked by tests (CSC behaviour identical, a hidden second examination registers and stays invisible, existing database upgrades with all rows intact).

## Phase acceptance criteria (summary)
- P1: every leaf has a working `?` that opens a panel with content or an honest "no lesson yet" state; search finds concepts by name, alias and formula, offline.
- P2: each word in the learning material has etymology only where the dataset has it; uncertain origins are labelled; licence recorded in LICENSES.md.
- P3: after any answer, feedback shows rule, why correct, why chosen is wrong, corrected sentence, second example.
- P4: progression persists after restart; reduced-motion respected; usable at 360 px width; no unearned XP for repeating easy items.

## Deferred
All TODO.md items; DOST JLSS and Science content; online distribution of packs.

# Decisions

Only decisions supported by code, tests, documents, Git history, or an explicit statement by the project owner are listed. "Alternatives considered" appears only
where there is evidence of one. Status: **implemented**, **proposed**, **unresolved**.

## D1. Local-first, offline-first app (implemented)
- **Context.** The owner studies for a fixed exam date and wants no accounts, cloud, paid API or runtime network call (project brief; README).
- **Reasoning and evidence.** Fonts are bundled (`@fontsource`), WordNet is downloaded only by `scripts/setup.sh`, no runtime code makes outbound requests; the backend suite was also run with outbound connections blocked.
- **Consequence.** All data lives in one SQLite file under `data/`; every generator must work from local data.

## D2. Separate React/TypeScript frontend and FastAPI backend (implemented)
- **Context.** The original was a single Claude Artifact. The brief required a standalone app with business logic outside UI components.
- **Evidence.** `frontend/` and `backend/`; scoring, mastery and scheduling are in `backend/app/services`; the built frontend is served by FastAPI so one process runs the app (`main._serve_frontend`).
- **Trade-off.** Two toolchains to install (`scripts/setup.sh` covers both).

## D3. SQLite with Alembic migrations, add-only seeding (implemented)
- **Context.** One user, one machine, updates must never delete history (brief).
- **Evidence.** `models/`, `alembic/versions/0001` and `0002`; `services/seed.ensure_seeded` only adds; `services/migrate.upgrade` backs up before migrating; `docs/UPDATING.md`.
- **Consequence.** Schema changes need a migration plus a data check (see TODO T1).

## D4. SQL in repositories and services, never in generators or components (implemented, with exceptions)
- **Evidence.** `generators/` imports no SQLAlchemy except through `services`; `repositories/exam.py` holds the main queries.
- **Exceptions.** `services/progress.py`, `analytics.py` and `userdata.py` also build queries; moving them is optional cleanup (TODO L1).

## D5. Validators are separate from generators (implemented)
- **Evidence.** `validators/question.py` is called by `services/questions.draw` for every generated question; generators never validate themselves; tests call `validate` on every family.
- **Reason.** A single quality gate protects the learner from any generator bug; invalid output is retried, then falls back to the stored bank.

## D6. Every shown question is stored as a snapshot in its session (implemented)
- **Evidence.** `session_questions.snapshot_json` plus the seed on the draft; history and review read the snapshot.
- **Reason.** Generated questions are not stored in `questions`, and generator changes must not alter past reviews.

## D7. Leaves keep independent learning histories (implemented, including per-question statistics)
- **Evidence.** `study_progress.category_id` unique per leaf; `question_stats` unique on `(category_id, content_hash)` since migration 0003; mastery and the weakest-leaf list work per leaf.
- **Decision (2026-12-25).** The same question content under two leaves has two review histories: a mistake in one leaf does not mark the other, and due dates are separate. Chosen because the leaf is the unit of progress (D7) and because the owner asked to continue without further questions; the audit had recommended this key.
- **Consequence.** Overlapping leaves still show identical questions (TODO T2), but they no longer corrupt each other's statistics.

## D8. Mix of generated, curated and legacy questions (implemented)
- **Evidence.** `services/questions.draw`: generator with probability 0.7 when one exists, otherwise or on failure the stored bank. The legacy pool (2,364 questions exported from the Artifact's JavaScript generators) keeps Numerical and Analytical leaves usable and Artifact parity.
- **Reason (stated in STATUS.md).** General Information is fact recall and is expected to stay curated; fabricating facts is unsafe (`LEAF-GENERATOR-AUDIT.md`, section 8).

## D9. Shared generator functions for similar leaves (implemented, **needs rework**)
- **Evidence.** `fam()` can register one function for several leaf names; 32 functions serve more than one leaf. Some leaves therefore receive questions about a different objective (audit F2).
- **Proposed (not implemented).** A `LeafSpec` with a validated per-leaf configuration (`LEAF-GENERATOR-AUDIT.md`, section 5).

## D10. Hand-written tables for Verbal vocabulary, paragraph and reading categories (implemented)
- **Context.** These need language data the repository cannot download at runtime.
- **Evidence.** `verbal/vocab_data*.py`, `paragraph_data.py`, `reading_data.py`, each with data-consistency tests; homophones are checked against cmudict.
- **Trade-off.** Auditable and offline, but the space of questions is small and Filipino content has not had expert review.

## D11. WordNet generators only when the corpus is installed (implemented)
- **Evidence.** `verbal.register_all()` returns false when `wordnet_status.available()` is false; the corpus is downloaded by setup, never at runtime; access is serialised with `WN_LOCK` because NLTK's reader is not thread-safe.

## D12. Practice locks answers at once; timed and mock sessions defer scoring until submit (implemented)
- **Evidence.** `services/exam.answer`, `repo.counted`, tests in `tests/test_exam.py` and `test_analytics.py`; a bug where unsubmitted timed answers counted toward progress was found and fixed.

## D13. No importer for old Artifact progress (decision by omission, unresolved)
- The Artifact identified questions differently, so matching old progress to new questions is not possible without a mapping. STATUS.md states starting fresh is the supported path. Revisit only if the owner has data worth carrying over.

## D14. Figure questions use the existing figure renderer, verified by geometry (implemented 2026-12-26)
- A figure is a small spec (shape, count, shading, turn, mirror) drawn by `Stimulus.tsx`. No new renderer was needed. Only the flag, triangle and pentagon show a turn, and only the flag shows a mirror image, so rotation and reflection questions use those shapes.
- Each question's options must look different (`vkey`). Tests compute the rendered coordinates and compare them with the answer, rather than trusting the generator's own algebra.
- Spatial relationships and symmetry are text questions, because the renderer draws no regular polygons or cubes. Letter symmetry leaves out letters whose symmetry depends on the font (B, E, I, K, N, S, Z).

## D15. One leaf is one concept; examinations are a thin scope above subjects (implemented 2026-12-27)
- The brief asks for Examination, Subject, Topic, Concept. The existing leaf already is the unit of progress, mastery and spaced review, so it is the concept. No new concept table was added; `concept_prerequisites` links leaves.
- Added only `examinations` and `subjects.examination_id`. Topic stays a column of the leaf (`topic_code`, `topic_name`) because nothing needed it as a row.
- `subjects.code` and `question_categories.leaf_key` stay globally unique (rebuilding `subjects` under SQLite foreign keys was riskier than the benefit). The pack validator enforces the rule and another examination namespaces its keys (for example `jlss:M1/Algebra`).
- Visibility is `examinations.is_active`. The current examination is the first active one by `sort_order`; a chooser is not built because only one examination exists.
- The migration adds the column with plain `ALTER TABLE ADD COLUMN`. A downgrade leaves that nullable column in place (SQLite cannot drop a foreign-key column without rebuilding the referenced table) and removes the new tables.
- Content version (`examinations.content_version`) is separate from student progress. Packs never delete attempts, statistics, sessions or settings.

## D16. Architecture review of 2026-12-27 (accepted)
**Context.** After Phase 0.1 and the first Phase 1 slice, `main` (`e781508`, identical to the GitHub remote) was checked against `ARCHITECTURE.md` and against the brief's acceptance criteria (4.9): routes, tables, tests, SQL boundaries, CSC coupling and interface leaks.
**Verified good.** Layers hold; engine code is free of CSC names; the hidden second examination never reaches the UI; seeding and packs never touch student data; snapshots keep history stable when content changes.
**Defects found and fixed.** With a second examination current, `/api/progress` raised `KeyError` and mistake-review sessions raised `StopIteration`, because student rows from the other examination were not filtered. `/api/mistakes` also listed them. Not visible today (one examination), but it broke acceptance criterion 4.9.7 in spirit. Fixed and covered by a regression test.
**Limits accepted for now.**
- Seed and content-pack code query the session directly (installer code, not request logic).
- `subjects.code` and `leaf_key` are globally unique (D15).
- The "current examination" is the first active one; there is no chooser because there is one examination.
- Lessons are read into memory once (`lru_cache`) and searched by scanning; fine for hundreds of lessons, not measured beyond that.
**Limits to resolve (recommendations, not done).**
- A1. Two sources of truth for prerequisites: lesson files list them, `concept_prerequisites` is empty for CSC. Load lesson prerequisites into the table at seed time before building the learning path (Phase 4).
- A2. Question identity is a content hash. Editing a question creates a new identity and new statistics; history stays readable through snapshots but is not linked. Add a stable question id before content updates are common.
- A3. Move the remaining SQL out of progress, analytics and userdata (L1).
- A4. Add an examination chooser and scope the export if a second examination is ever activated.
**Consequences.** Safe to continue Phases 1 to 4 on the current structure. A1 should be done before the learning-path work.

## D17. Tech-debt remediation (2026-12-28)
**Decisions.**
- Prerequisites: lesson files are the source of truth; `concept_prerequisites` is derived from them at seed time (A1 closed). A prerequisite pack for another source would be added to the pack's own `prerequisites` list.
- All SQL lives in repositories except installer code (L1 closed, D4 closed).
- Tests copy a database seeded once per run instead of seeding per test.
- Pinned `constraints.txt` is the tested set; `requirements*.txt` keep lower bounds so the constraints can be regenerated.
- Coverage floors: backend 95% (measured 98%), frontend 85% statements (measured 88.6%). Raise them when coverage rises; never lower one to pass.
- T8 (merge the two generator registries) is deferred on purpose.
**Consequences.** The learning path (Phase 4) can read prerequisites from one table. A change that adds a route, a migration or a broken doc link now fails a test. The design for Phases 2 to 6 is in [SYSTEM-DESIGN.md](SYSTEM-DESIGN.md).

## D18. Android Termux support (2026-12-31)
**Decisions.**
- Platform differences are environment markers in `constraints.txt` and `requirements-dev.txt`, plus one `is_termux` check in `scripts/lib.sh`. Desktop pins are unchanged.
- `pydantic_core` comes from the Termux User Repository wheel builds, a third-party source, so the two wheel URLs carry fixed SHA-256 values in `setup.sh`. They must be updated together with the pins.
- Python 3.13 on Android uses pydantic 2.12.5 (`pydantic_core` 2.41.5) to avoid a long Rust build. Drop this once 3.13 is no longer supported there.
- pnpm on Termux is the pinned version installed into `.tools/`, because pnpm's self-switch needs a native binary that Android does not have.
**Consequences.** A dependency bump has to check for Android wheels. Android is not covered by CI.

# Architecture (current implementation)

Describes what `main` does today (verified against commit `e781508` plus the 2026-12-27 review fixes; the remote and local `main` matched). Status tags: **implemented**, **partial**, **not implemented**.
Plans live in [PHASE-1-extraction-architecture-plan.md](PHASE-1-extraction-architecture-plan.md) (historical). Decisions and reasons: [DECISIONS.md](DECISIONS.md).

## 1. Stack

| Layer | Technology (from manifests) |
|---|---|
| Frontend | React 18.3, TypeScript 5.9, Vite 5, react-router 6, `@fontsource` Inter and Source Serif 4 (fonts bundled, no CDN); Vitest 2, Testing Library, jsdom |
| Backend | Python (developed and tested on 3.13, venv at `.venv`), FastAPI, Pydantic 2, SQLAlchemy 2, Alembic, uvicorn; pytest, httpx |
| Data | SQLite file in `data/` (`CSC_DATA_DIR` overrides), Alembic migrations |
| Language data | NLTK WordNet (downloaded once by `scripts/setup.sh`), `wordfreq` (bundled data); `cmudict` only for tests (`backend/requirements-dev.txt`) |
| Scripts | `scripts/setup.sh`, `run.sh`, `stop.sh`, `backup.sh`, `audit_leaves.py` (read-only), `export_artifact_seed.mjs` (one-time export from the Artifact) |

Runtime network use: none. Setup downloads Python and pnpm packages and the WordNet corpus. Licences: [LICENSES.md](LICENSES.md).

## 2. Structure

```mermaid
flowchart LR
  UI[React pages and hooks<br/>frontend/src] -->|/api JSON| API[FastAPI routes<br/>app/api/routes]
  API --> SVC[Services<br/>exam, questions, progress, analytics, backup, userdata, seed, migrate]
  SVC --> REPO[Repositories<br/>app/repositories]
  REPO --> DB[(SQLite)]
  SVC --> REG[Generator registry<br/>app/generators]
  REG --> GEN[Generator families<br/>numerical, analytical, verbal]
  SVC --> VAL[Validator<br/>app/validators/question.py]
  SEED[Seed JSON<br/>app/resources/seed] --> SVC
  FE[frontend/dist] -.served by.-> API
```

- **Frontend** (`frontend/src`, implemented): `pages/` (dashboard, subjects, category, practice, examination session and results, history, notebook, progress, settings),
  `components/` (stimulus renderer for passages, tables and charts, options, timer, question navigator), `hooks/` (async loading, countdown, session), `services/api.ts`
  (all `fetch` calls), `types/api.ts`. No business rules in components: scoring, mastery and scheduling happen in the backend.
- **Backend** (`backend/app`, implemented): `api/routes` (HTTP only), `services` (rules and orchestration), `repositories` (all SQL; `exam.py`, `settings.py`, `examinations.py`, `analytics.py`, `userdata.py`),
  `models` (ORM), `schemas` (Pydantic), `generators` (question builders, no SQL), `validators` (separate from generators), `resources/seed` (JSON).
  Note: services contain no SQL (L1 done 2026-12-28, D17). The exceptions are installer code in `services/seed.py` and `services/content_pack.py` (accepted, D16) and one `SELECT 1` health check in `api/routes/system.py`.
- **Serving**: if `frontend/dist/index.html` exists, FastAPI serves it with an SPA fallback; `/api/*` unknown paths return a JSON 404; path traversal is guarded (`main._serve_frontend`).

### Content packs (Phase 0.1, implemented)
`services/content_pack.py`: `validate(pack, db)` lists every problem (schema, duplicates, keys owned by another examination, unknown or cyclic prerequisites, mock layout that does not add up); `install` adds or updates structure by stable key and never touches student data. `services/seed` installs the CSC pack. Questions load separately.

### Concept lessons (Phase 1, partial)
`resources/lessons/*.json` hold lessons keyed by leaf key (one lesson may serve several leaves). `services/lessons` loads them, resolves prerequisite and related names, and ranks search results; `components/Lesson.tsx` is the panel, with no rules in it. Each lesson has `status`: `authored` (written here, arithmetic verified by tests) or `reviewed` (a person checked it). Coverage today: 254 of 473 leaves. Numeric items carry `check` and `expect` (recomputed by the tests); language items carry `options`, `correct` and `why_not` (one reason per wrong option), which the tests only check for consistency. Logic items add a `logic` field that `tests/logic_check.py` recomputes with a truth table.

### Scoping rule (added after the 2026-12-27 review)
Only `repositories/exam.categories()` and `subjects()` are scoped to the current examination (the first active one). Anything that reads student rows by category id (progress, mistakes, mistake-review sessions) must first filter to those categories; two such places did not and crashed once a second examination became current (fixed, `test_switching_the_current_examination_keeps_other_endpoints_working`). Session history, the export and the streak are deliberately across all examinations.

## 3. API routes (verified from the route files)

| Area | Routes |
|---|---|
| System | `GET /api/health`, `GET/PUT /api/settings`, `GET/POST /api/backups`, `POST /api/backups/restore`, `GET /api/export`, `POST /api/progress/reset` |
| Catalog | `GET /api/lesson`, `GET /api/lessons/search`, `GET /api/examinations`, `GET /api/subjects`, `/api/progress`, `/api/mistakes`, `/api/error-categories`, `/api/analytics` |
| Sessions | `POST /api/sessions`, `GET /api/sessions`, `GET /api/sessions/{sid}`, `PUT /api/sessions/{sid}/answers/{pos}`, `PUT /api/sessions/{sid}/answers/{pos}/reflection`, `PUT /api/sessions/{sid}/questions/{pos}/mark`, `POST /api/sessions/{sid}/submit` |

## 4. Database (migrations `0001` to `0005`: `0005_etymology`)

| Table | Purpose | Notes |
|---|---|---|
| `examinations` | Stable `key`, `is_active`, `content_version`, `settings_json` (mock layout) | One row today: `csc_professional` |
| `subjects` | 4 rows, `examination_id` | `code` globally unique |
| `question_categories` | 473 leaves: `leaf_key` unique, `topic_code`, `topic_name`, `group_name`, `name`, `subject_id` (index) | The leaf is the unit of progress |
| `questions`, `question_options` | Curated and legacy questions, `source`, `difficulty`, `content_hash` (unique), 4 options with explanations | Index `(category_id, difficulty)`; options unique per `(question_id, position)` |
| `exam_sessions` | mode, scope, seed, `started_at`, `deadline_at`, `submitted_at` (index), score, total | `deadline_at` set for timed and mock sessions |
| `session_questions` | One row per shown question: `snapshot_json` (full question as shown), `content_hash` (index), `category_id` (index), optional `question_id` | Unique `(session_id, position)`; the snapshot is what reviews display |
| `user_answers` | chosen position, correctness, time, error category, reflection | One per session question |
| `study_progress` | Per leaf: attempts, correct, streak, `mastery_status`, last attempt | `category_id` unique |
| `question_stats` | Per question memory: attempts, `ever_wrong`, `last_ok`, `streak`, `due_at` (index), `days_json` | Unique per `(category_id, content_hash)`: identical content under two leaves has two rows |
| `concept_prerequisites` | (concept, prerequisite) pairs between leaves | Empty for CSC; filled by content packs |
| `etymology_sources` | Where word-origin claims come from: `key` (unique), `kind`, `license`, `attribution_text`, `url` | Content, empty until Phase 3. See [ETYMOLOGY-DESIGN.md](ETYMOLOGY-DESIGN.md) |
| `etymology_entries` | One origin per word and sense: `lemma_norm` (indexed), `origin_language`, `root_word`, `root_meaning`, `development`, `verification_status` and evidence, `source_id`, `source_ref` | Unique on (`lemma_norm`, `pos`, `sense_key`); CHECK: `verified` needs evidence of a check |
| `application_settings` | key/value, including `seed_version` (4: examinations and content packs; 3 added `curated_questions_d.json`) | |

Migrations run on every start (`services/migrate.upgrade`), after a backup when a migration is pending. Seeding (`services/seed.ensure_seeded`) is add-only.

## 5. Question pipeline

```mermaid
flowchart TD
  A[session request: mode, scope, count, difficulty, seed] --> B[spread across topics, random leaf]
  B --> C{generator registered<br/>for the leaf?}
  C -- yes, p=0.7 or no stored questions --> D[generate with a seeded Random]
  D --> E{validate: 4 unique options,<br/>answer in range, explanations,<br/>not a duplicate in this session}
  E -- ok --> H[snapshot stored in session_questions]
  E -- fail, up to 25 tries --> D
  E -- still failing --> F
  C -- no --> F[curated or legacy question,<br/>weighted toward due and unseen]
  F --> H
```

- Registry: `generators/registry.py` maps a leaf key to a generator object. `main.lifespan` registers `numerical`, `analytical` and `verbal` (WordNet part only when the corpus exists).
- Interface: `generators/base.py` defines `QuestionDraft` and the `Generator` protocol (`leaf_keys`, `generate(leaf_key, difficulty, rng)`), as proposed in Phase 1.
- Two registration helpers feed it: `fam()` (decorator, table `FAMILIES`) and `verbal/bank.leaf()` (table `TABLE`).
- Per-leaf configuration is currently implicit: a function may read the leaf name (`k.endswith(...)`, `k.split("/")[-1]`). An explicit configuration object is proposed in the audit, not implemented.
- Validator (`validators/question.py`, **implemented**): non-empty stem and options, at least two options, no duplicate options, answer in range, one explanation per option, difficulty 1 to 3, leaf key shape, optional duplicate check.
- Failure behavior: errors are logged; after 25 failed attempts the stored question is used, and if none exists the leaf is dropped from the session spread.

## 6. Sessions, answers, scoring, timers

- Practice (no deadline): choosing an answer locks it and updates progress immediately.
- Timed and mock (`deadline_at` set): answers can be changed and are hidden until submission; progress is recorded only on submit. `repo.counted()` excludes answers of unsubmitted timed sessions from every progress query.
  A session past its deadline is submitted on the next read (`services/exam._expire`).
- Mock exam: read from the current examination's `settings_json.mock` (CSC: 150 items, 190 minutes, A 45, B 40, C 45, D 20).
- Each generated question is stored as `snapshot_json` with the seed; history and review use the snapshot, never regenerate.

## 7. Mistakes, mastery, spaced review

- Per question (`services/progress.apply_attempt`): wrong sets `ever_wrong`, resets the streak and makes the question due now; correct increments the streak (once per day) and, for a question ever missed, schedules the next review after `GAPS = [1, 3, 7, 16, 35]` days.
- Mistake status: `wrong` (last attempt wrong), `recovering`, `consistent` (streak of 3 or more).
- Per leaf mastery (`leaf_status`): at least 6 answers on at least 2 days, at least 85 percent of the last 10, enough distinct questions, and one correct non-easy item; below 60 percent recent accuracy is "Needs attention".
- Analytics (`services/analytics.build`): streak, 14-day accuracy, per-subject and per-leaf tables, error causes, due count, bank counts.

## 8. Backup, restore, export, reset

- `services/backup`: `create_backup` copies the SQLite file; `restore_backup` verifies the copy and first takes a safety copy of the current database. Backups are also taken before migrations and before a progress reset. `scripts/backup.sh` wraps it.
- `GET /api/export`: JSON of answers, sessions, stats and progress (`services/userdata`, `EXPORT_VERSION = 1`).
- Import of an export or of the old Artifact's backup: **not implemented**.
- `POST /api/progress/reset` with `{"confirm": "RESET"}`: deletes answers, sessions, stats and progress after a backup; keeps the bank and settings.

## 9. Offline behavior

- The browser app uses bundled fonts and makes calls only to its own `/api`.
- The generators use only local data (WordNet in `~/nltk_data` after setup, wordfreq's bundled data, tables in the repository).
- The test suite also passed with outbound connections blocked (a socket-guard plugin, last run during the Analytical work).

## 10. Design review (2026-12-27)
Verified: the layering holds (routes call services, generators and validators contain no SQL, services reach the database through the session or repositories); nothing in `services/`, `repositories/`, `models/` or `validators/` names CSC apart from export and backup labels; no Science or DOST text reaches the frontend or the CSC pack; snapshots protect history from content changes; migrations 0001 to 0004 are tested with data. Open limits are recorded in D16 and [TODO.md](TODO.md) (A1 to A4).

## 11. Tests and verification commands

| Command | Covers |
|---|---|
| `pytest backend` (from the repository root) | 580 tests, about 50 s (98% line coverage, `coverage run -m pytest backend`): seed, migrations, exam rules, analytics, userdata, numerical (including 6 number-systems leaves), analytical, grammar, vocabulary, paragraph/reading, WordNet |
| `cd frontend && pnpm test:coverage` | 74 tests in 14 files, 88.6% statements (floor 85%) |
| `ruff check backend scripts`, `ruff format --check backend scripts`, `mypy`, `pnpm lint`, `pnpm format:check` | lint, format, types; run by CI (`.github/workflows/ci.yml`) |
| `PYTHONPATH=backend .venv/bin/python scripts/verify_stored.py` | structure of the 3,902 stored questions; `--out review.csv` writes a sample sheet for a human reviewer |
| `cd frontend && pnpm build` | `tsc --noEmit` and the production build |
| `PYTHONPATH=backend .venv/bin/python scripts/audit_leaves.py` | Cross-check of syllabus, seed files, database and generators; rewrites `docs/LEAF-INVENTORY.md` |

Not automated: a complete 150-item mock in a browser, screen-reader checks, macOS and Windows runs.

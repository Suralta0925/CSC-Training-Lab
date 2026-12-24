> **Historical document.** Written before implementation began; it describes the plan, not the current repository. For the current state see [STATUS.md](STATUS.md) and [ARCHITECTURE.md](ARCHITECTURE.md).

# CSC Training Lab: Phase 1 report

Extraction report, architecture proposal, database design and migration plan.
Source audited: the published Claude Artifact (React, one HTML page), source in `/home/claude/csc` at the time of writing. Nothing has been implemented yet.

## 1. Extraction report

### 1.1 Stack and runtime dependencies of the Artifact
| Item | Finding | Migration impact |
|---|---|---|
| Language | JavaScript (JSX), ~2,550 lines of source in 21 files, bundled with esbuild | Frontend ports to TypeScript. Generators port to Python. |
| UI | React 18.3.1 (CDN), Inter + Source Serif 4 (Google Fonts), hand-written CSS (`style.css`) | Reuse CSS and components as-is. Self-host the fonts for offline use. |
| State | One React state tree (`attempts/recs`, `quizzes`, `settings`) plus `loadLocal`/`merge` in `store.js` | Replaced by SQLite via REST. `merge()` logic is not needed. |
| Persistence | `localStorage` plus the Artifact-only `claude.use('db')`/`user`/`downloads` capabilities, sharded into 32 docs | Not migratable. Replaced by SQLite plus JSON export/import. |
| Navigation | In-memory stack: dashboard, subjects, subject, leaf, practice, quiz, notebook, progress; breadcrumbs | Move to React Router routes. |
| Network | None at runtime (page is locked down) | No change. |

Artifact-only features that cannot migrate directly:
- Saving to the Claude account database. Equivalent: SQLite, plus export/import of the existing JSON (`app: csc-training-lab, v: 1`) so old progress can be imported.
- The `downloads` capability. Equivalent: a normal browser download from a REST endpoint.
- Not verified: the account-database path was never exercised in a live session, only the local fallback.

### 1.2 Subjects and categories (all must be preserved)
4 subjects, 19 topics, 473 leaf categories (leaf key format `topicCode/[group/]name`).
| Subject | Topics | Leaves | Question source today |
|---|---|---|---|
| A Verbal Ability | A1 Vocabulary and Word Meaning, A2 Sentence Completion, A3 Error Recognition, A4 Sentence Structure, A5 Paragraph Organization, A6 Reading Comprehension | 81 | Hand-written lines (3 per leaf plus reading passages) and vocabulary generators |
| B Numerical Ability | B1 Basic Arithmetic Operations, B2 Number Sequences, B3 Mathematical Word Problems | 85 | Parametric generators (`numerical.js`) |
| C Analytical Ability | C1 Word Analogy, C2 Symbolic Logic, C3 Abstract Reasoning, C4 Identifying Assumptions, C5 Drawing Conclusions, C6 Data Interpretation | 88 | Hand-written (`analogy.js`, `logic.js`) and SVG figure generators (`visual.js`) |
| D General Information | D1 Philippine Constitution, D2 Code of Conduct and Ethical Standards (RA 6713), D3 Peace and Human Rights, D4 Environmental Management and Protection | 219 | Curated concept rows (`gi1.js`, `gi2.js`), 3 questions per leaf |

The authoritative list is `src/syllabus.js`. Phase 2 exports it to JSON and the backend seeds `subjects` and `question_categories` from that file, so no leaf is dropped.

### 1.3 Question engine as it exists
- Question shape: `{id, leaf, d(1-3), stem, options[4], ans, why[per option], concept, tip, passage?, figs?, table?, chart?}`.
- Generated items are deterministic: seeded `rng(leaf:k)`, makers `(r, d, k)`, difficulty `d=(k%3)+1`, maker `floor(k/3)%makers`.
- Options are shuffled at presentation time (`present()`); True/False items stay fixed.
- Duplicate control: vocabulary leaves dedupe by stem, others by a signature.
- `similar(q)` builds a fresh variant of a generated question.
- Static, hand-written content is a large share of Verbal and Analytical. Only Numerical, figure items and vocabulary are algorithmic.
- Known thin areas: about 330 of 473 leaves still have fewer than 5 questions.

### 1.4 Examination and study features (feature inventory)
Practice modes: topic practice, whole-subject quiz (even spread across topics), mixed practice, mistake review, and a 150-item mock exam with a 3h10m timer (distribution A45/B40/C45/D20, labelled as a practice distribution). Also: previous/next navigation, mark for review, per-option feedback, "try a similar question", reflection with 8 error categories, Mistake Notebook (statuses: still incorrect, correct after a mistake, consistent), spaced review gaps `[1,3,7,16,35]` days, mastery rules (at least 6 answers over at least 2 days, at least 85% on the last 10, at least 3 distinct correct days, one correct non-easy item), dashboard with exam countdown (March 14, 2027), progress analytics, export, import (merge or replace) and reset.

### 1.5 Reuse versus rewrite
| Component | Decision |
|---|---|
| `style.css`, layout, component structure (`pages`, `quiz`, `visuals`) | Reuse, convert to TSX |
| `visuals.jsx` SVG figures and charts | Reuse (render from a JSON spec returned by the API) |
| `engine.js` scoring, mastery, spaced review | Rewrite in Python services, port tests from known cases |
| `numerical.js`, `visual.js`, `vocab.js`, `wn.js` generators | Rewrite in Python (backend generators) |
| Hand-written banks (`verbal*.js`, `logic.js`, `analogy.js`, `gi*.js`) | Export once to JSON seed files, reviewed and kept as curated data |
| `store.js`, `app.jsx` DataTools | Rewrite (API client, SQLite, backup/restore) |

### 1.6 Details that cannot be determined from the Artifact (not guessed)
1. The CSC's official item count, duration and passing rating. The 150 items and 3h10m come from your brief and reviewer guides, and the passing rating of 80.00 comes from a reviewer guide, not from a CSC document I could open.
2. Whether any progress is saved in your Claude account database (never exercised). Please export from the Artifact (Progress, Export) if you want existing progress imported.
3. The WordNet-based vocabulary is still being screened in the Artifact copy; see section 4 on resources.

## 2. Architecture proposal

Adopting the suggested layout, adjusted:
```
csc-training-lab/
  frontend/   Vite + React + TypeScript (components, layouts, pages, hooks, services, types), Vitest
  backend/
    app/
      api/routes/      HTTP only
      schemas/         Pydantic request/response
      models/          SQLAlchemy 2.0 models
      repositories/    all SQL
      services/        exam engine, scoring, progress, spaced review, backup
      generators/      verbal/ numerical/ analytical/ general_information/  (one class per leaf family)
      validators/      question quality checks (separate from generators)
      resources/       offline word lists, curated JSON seeds, licences
      core/            config, db session, logging
      main.py
    alembic/  tests/  requirements.txt
  data/        csc_training.db and backups/ (git-ignored, outside source)
  scripts/     setup, run, stop, backup, restore, export_artifact_seed
  docs/
```
Rules enforced: no business logic in React components, no SQL in generators, validators separate from generators, no circular imports.

Generator interface (all subjects):
```python
class Generator(Protocol):
    leaf_keys: list[str]
    def generate(self, leaf_key: str, difficulty: int, rng: random.Random) -> QuestionDraft: ...
```
`QuestionDraft` is a plain dataclass. The registry maps each leaf key to a generator, and the question service calls `generate`, then `validate`, then retries up to N times with a new seed, then falls back to the curated bank. Failures are logged and never returned silently. Seeds are stored with each snapshot for reproducibility.

Validators: exactly one correct option, 4 unique non-empty options, answer key in range, explanation per option, difficulty in 1 to 3, no duplicate stem within a session, plus subject checks (numerical answers recomputed independently, logic answers checked by truth table or brute force, vocabulary part-of-speech match).

Exam engine (`services/exam.py`): create session, assign question snapshots, timer (server-side start time and deadline, client displays a countdown), save or change answers before submit, mark for review, score on submit, summary, history. It knows nothing about generators beyond the `QuestionDraft` snapshot.

REST outline: `GET /api/subjects`, `POST /api/sessions` (mode, scope, count, difficulty, seed), `GET /api/sessions/{id}`, `PUT /api/sessions/{id}/answers/{n}`, `POST /api/sessions/{id}/submit`, `GET /api/sessions` (history), `GET /api/progress`, `GET /api/mistakes`, `PUT/GET /api/settings`, `POST /api/backup`, `POST /api/restore`, `GET /api/health` (including WordNet availability).

## 3. Database design (SQLite, SQLAlchemy 2.0, Alembic)
`PRAGMA foreign_keys=ON` on every connection; WAL mode; one transaction per request through a session dependency. No users table.

| Table | Key columns |
|---|---|
| subjects | id PK, code UNIQUE, name, description |
| question_categories | id PK, subject_id FK, topic_code, group_name NULL, name, leaf_key UNIQUE, generator_name NULL |
| questions | id PK, category_id FK, source ("curated" or "generated"), difficulty, stem, passage NULL, extra_json (figures, tables, charts), concept, tip, content_hash UNIQUE |
| question_options | id PK, question_id FK, position, text, is_correct, explanation; UNIQUE(question_id, position) |
| exam_sessions | id PK, mode, label, scope_json, seed, started_at, deadline_at NULL, submitted_at NULL, duration_s NULL, score NULL, total |
| session_questions | id PK, session_id FK, position, question_id FK NULL, snapshot_json (stem, options, correct, explanation, category, difficulty, metadata), marked_for_review; UNIQUE(session_id, position) |
| user_answers | id PK, session_question_id FK UNIQUE, chosen_position NULL, is_correct, answered_at, time_spent_s, error_category NULL, reflection NULL |
| study_progress | id PK, category_id FK UNIQUE, attempts, correct, last_attempt_at, streak, mastery_status, next_review_at NULL |
| question_stats | question_id/content_hash, wrong flag, last result, due date (drives mistake review and spaced review) |
| application_settings | key PK, value_json |

Indexes: `session_questions(session_id)`, `user_answers(session_question_id)`, `study_progress(next_review_at)`, `questions(category_id, difficulty)`. The snapshot keeps old sessions reproducible when generators change. Migrations only ever alter forward; no code path drops or recreates the database, and a backup copy is taken automatically before any migration runs. Backup/restore uses SQLite's online backup API into `data/backups/`.

## 4. Offline resources and licences
- WordNet via NLTK (`nltk.download('wordnet')` during `scripts/setup`; app verifies `nltk.corpus.wordnet` at start and disables WordNet generators with a clear message if absent). Licence: Princeton WordNet 3.0 licence (permissive, attribution required); documented in `docs/LICENSES.md`.
- Word frequency: `wordfreq` (Apache-2.0, data CC BY-SA 4.0) for difficulty banding, installed with pip.
- Nothing is downloaded at runtime.
- Note from the Artifact work: raw WordNet output needed heavy filtering (frequency band, same part of speech, same sense, profanity, proper nouns, spelling variants) and still left weak pairs, and some distractors were also valid answers. The Python vocabulary generator will use the same filters plus the validator, and these questions will be labelled as machine-generated.
- Categories that need curated, referenced data rather than algorithmic generation: all of General Information (D), reading comprehension passages, error recognition and sentence arrangement (rule-based with a curated sentence set), Filipino vocabulary, idioms, and denotation/connotation.

## 5. Migration plan and phases
| # | Phase | Output | Tests |
|---|---|---|---|
| 1 | This report (done) | docs | n/a |
| 2 | Repository skeleton, `.gitignore`, README stub, scripts | repo structure | lint/CI smoke |
| 3 | Backend foundation: models, Alembic initial migration, repositories, health route, settings, backup/restore | `backend/` | pytest: DB, FK enforcement, migrations keep data |
| 4 | Frontend foundation: Vite+TS, Artifact CSS and layout, router, API client | `frontend/` | Vitest |
| 5 | Seed export: script converts the Artifact syllabus and hand-written banks to JSON; seed loader | `resources/seed/` | count equals 473 leaves, no loss |
| 6 | Exam engine and sessions API; scoring; timer; history; mistake and spaced review | services | pytest on scoring, timer, persistence across restart |
| 7 | Generators: Numerical first (most verifiable), then Analytical and figures, then Verbal (WordNet), General Information from curated data | generators and validators | pytest: validator rejects bad items; randomness and duplicate prevention; answers recomputed |
| 8 | Page migration, one subject at a time, parity checked against the Artifact | pages | Vitest and browser test |
| 9 | Offline test (network disabled), restart test, full regression | report | all |
| 10 | README, setup, run, update and backup docs | docs, scripts | clean clone install |

Each phase ends with a commit to a feature branch and a short report (work done, files, tests, open issues, next phase). Phase 3 and later will be done on branches and merged only when tests pass.

## 6. Decisions needed from you
1. Should the Artifact stay as the reference during migration? (Planned: yes, unchanged.)
2. OK to keep the hand-written banks as curated seed data in the repo?
3. Python and Node versions on the Kali machine (assumed Python 3.11+ with `venv` and Node 20+; pnpm or npm, your choice).

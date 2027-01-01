# System design: CSC Training Lab

Date: 2026-12-28. Code: `main` after the tech-debt work (see [TECH-DEBT.md](TECH-DEBT.md)). Part 1 describes the system as built and checked. Part 2 is the design for the rest of the project; nothing in Part 2 exists yet unless it says so. Facts about counts, routes and versions have one owner each: see [README.md](README.md) in this folder.

## 1. Requirements

**Functional**
- Practice by subject, topic and category (473 categories in 4 subjects), mixed practice, mistake review, timed mock (150 items, 190 minutes).
- Immediate feedback that explains every option; reflection on mistakes; spaced review of missed questions; mastery per category.
- Progress, analytics, attempts history; backup, restore, export, reset.
- Concept help (`?` panel and search) for every category (all 473 written; status `authored`, not yet owner-reviewed).
- Later: etymology, detailed sentence-correction feedback, gamification, learning path, other examinations as content packs.

**Non-functional**
| Need | Target | Evidence today |
|---|---|---|
| Works offline, no accounts, no runtime network | no outbound calls after setup | tested with sockets blocked |
| One student, one machine | tens of thousands of answers at most | 600 answers: progress 143 ms, analytics 148 ms (before batching) |
| Never lose student data on update | upgrade keeps all rows, backup before migrating | rehearsed on synthetic data 0003 to 0004; **not** on a real backup |
| Question correctness | no wrong keys | structural scan passes; facts **not** reviewed by a person |
| Reproducible setup from a clean clone | pinned dependencies | `backend/constraints.txt`, `pnpm-lock.yaml`, CI |
| Accessible, mobile-friendly | keyboard use, reduced motion | partly tested; no screen-reader run |

**Constraints:** one developer, free tooling only, the exam is on 2027-03-14, SQLite file, Python 3.12+, Node 22.

## 2. High-level design (as built)

```
 Browser (React 18, TypeScript, Vite, Router 7)
   pages -> hooks (useAsync) -> services/api.ts -> fetch /api/*
                                   |
 FastAPI app (one process, serves the built frontend too)
   api/routes   thin: validate input, call a service, shape the response
   services     rules: sessions, scoring, mastery, analytics, lessons, content packs, seed, backup
   repositories all SQL (SQLAlchemy 2 ORM and select)
   generators   question content: rule-based, table-driven, WordNet-based; no SQL, no I/O at runtime
   validators   separate from generators; every question is checked before use
   models       SQLAlchemy tables
                                   |
 SQLite file (data/csc_training.db) + Alembic migrations + data/backups/
 Static content shipped with the code: resources/seed/*.json, resources/lessons/*.json, local WordNet corpus
```

Rules that keep this shape (checked in review, partly by tests):
1. No business logic in React components; pages call the API and render.
2. No SQL outside `repositories/` and installer code (`seed`, `content_pack`).
3. Generators and validators are separate; generators never touch the database.
4. Every question served is stored as a snapshot in the session, so changing content never changes history.
5. Updates never delete the database, history, answers or settings; a backup is taken before a migration.

### Data flow: answering a question
1. `POST /api/sessions` picks categories from the current examination, draws questions (stored or generated, 70/30 when both exist), validates them, stores a snapshot per question.
2. `PUT /api/sessions/{id}/answers/{pos}` records the choice and, in practice mode, reveals the explanations; in timed mode it only locks the answer until submit. The deadline is enforced on the server.
3. After a graded answer `services/progress.refresh_category` updates attempts, streak and the category status; `question_stats` (keyed by category and content hash) drives the mistake notebook and spaced review (1, 3, 7, 16, 35 days).
4. `GET /api/progress` and `GET /api/analytics` read the answers back. Both compute every category's status from two batched queries (`leaf_statuses`), not two queries per category.

## 3. Deep dive

### Data model
`examinations` (stable `key`, `is_active`, `content_version`, `settings_json` with the mock layout) -> `subjects` -> `question_categories` (a leaf is a concept; `leaf_key` unique) -> `questions` -> `question_options`. Learner data: `exam_sessions` -> `session_questions` (snapshot JSON) -> `user_answers`; `study_progress` per category; `question_stats` per (category, content hash). `concept_prerequisites(concept_id, prerequisite_id)` holds the prerequisite graph (self-reference rejected by a check; cycles rejected by `content_pack.validate`). Migrations 0001 to 0004.

Identity rules: `leaf_key` and `subjects.code` are globally unique (D15), so another examination must namespace its keys. A question's identity is its content hash (limit A2, see 5.3).

### API contract
Routes are listed once, in [ARCHITECTURE.md](ARCHITECTURE.md) section 3, and a test fails if the app has a route that file does not mention. Conventions: JSON only; errors are `{detail: string}` with 4xx for the caller's mistake and 5xx for ours; one transaction per request (committed after the handler, rolled back on any exception); no pagination yet because lists are small (history, mistakes), to be added if a list passes a few thousand rows.

### Caching and performance
No cache. Lessons are read once into memory (`lru_cache`) and searched by scanning, which is fine for a few hundred documents. The only measured hot spots were the per-category queries in progress and analytics; they are batched. Re-measure with `scripts` against a database with several thousand answers before adding any cache.

### Error handling
- Generators raise `GenerationError`; the draw loop retries up to `MAX_ATTEMPTS` with a new seed, logs a warning, and falls back to stored questions. A category with neither returns a clear 4xx.
- Validation failures reject the question, never fix it silently.
- Route errors keep their cause chained internally and show a plain message to the student.
- Frontend: every page has loading, error-with-retry and empty states (tested).
- Migration or restore failure: the pre-migration backup stays; restore always makes a safety copy first.

## 4. Scale and reliability

One user, one process, one file. Load is not a problem: a request is a few indexed SQLite queries. What can go wrong is data loss, so reliability work goes there:
- Backups: automatic before migrations and reset; manual from Settings; export to JSON. Restore verified by tests.
- Integrity: foreign keys on; migrations tested with data, downgrade tested.
- Monitoring: `GET /api/health` (database and WordNet state) and logs on stdout. There is no alerting because there is no operator; a failure is visible to the one student, so errors must be plain and recoverable.
- If it ever needed more than one user: SQLite to PostgreSQL (SQLAlchemy already abstracts it), add accounts, move generation behind a queue. None of this is planned.

## 5. Trade-offs

| Decision | Chosen | Gave up | Revisit when |
|---|---|---|---|
| Local-first SQLite, no accounts | zero setup, works offline | sync between devices | a second device matters |
| A leaf is the concept | no new hierarchy, progress keeps working | finer concepts inside a leaf | lessons need to teach one skill across leaves |
| Lessons as versioned JSON, not DB rows | reviewable in git, tests recompute them | editing in the app | non-developers write lessons |
| Hash identity for questions | no id bookkeeping | editing a question resets its statistics | content edits become common (5.3) |
| Generators plus stored questions | unlimited practice, exact answers | stored questions need human review | always |
| Two generator registries (`fam`, `leaf`) | no risky rewrite before the exam | one way to register | a third subject needs a third registry (T8, accepted) |
| Mastery thresholds fixed in code | simple, explainable | per-student tuning | the data shows they are wrong |

### 5.1 Tech debt: what is fixed and what is not
See [TECH-DEBT.md](TECH-DEBT.md) for the item-by-item result. In short: pinned dependencies, ruff, mypy, ESLint, Prettier and CI exist and pass; the code is formatted; progress, analytics and userdata have no SQL; the suite runs in about 50 seconds; six pages gained tests. Still open and needing a person: the owner's review of a sample of stored questions (D3). D2 is closed: no real data exists yet; rehearse on a real backup before the first schema change after real use begins.

## 6. Continuation design (Phases 2 to 6)

Order from the owner's brief: 2 etymology, 3 sentence-correction feedback, 4 UI and gamification, 5 integration and validation, 6 old backlog. Lesson writing continues alongside.

### 6.1 Phase 2: vocabulary etymology
- **Data first, UI second.** There is no etymology data in the repository and WordNet is not an etymology dictionary. Nothing is shown until a source is chosen and its licence checked.
- **Candidate sources** (to be verified, not assumed): Wiktionary-derived datasets (CC BY-SA, share-alike affects how the data file is licensed), hand-written entries for a bounded word list, or both. Record the decision and licence in `LICENSES.md` before any import.
- **Shape.** A read-only file `resources/etymology/*.json` loaded like lessons: `{word, pos?, origin: [{language, form, meaning}], root_family: [words], source, status: "sourced"|"authored"}`. Words without an entry show nothing, never a guess. A build script (`scripts/build_etymology.py`) is the only thing that touches the raw dump; the app never reads it.
- **Use.** Vocabulary feedback gets an "Origin" block when an entry exists; a lesson for A1 word-building (prefixes, suffixes, roots) links to the same data. Entries carry their source so a reviewer can check them.
- **Test.** Schema test, every word is a word a generator or a stored question uses, and a licence field is present on every entry.

### 6.2 Phase 3: detailed sentence-correction feedback
- **Why it is feasible:** grammar items (A2, A3) are built from a template plus a controlled error, so the rule and the correction exist at generation time. Today they are thrown away after the explanation text is written.
- **Shape.** Add optional `feedback` to the question `extra` (and to stored questions): `{rule, why_correct, why_chosen_wrong: {<option index>: text}, corrected_sentence, second_example, distractors: [text per option]}`. `Feedback.tsx` renders the block when present and falls back to today's explanations when absent, so old stored questions keep working and no migration is needed.
- **Generators** return the structured fields; the validator requires them for the listed leaves and checks that the corrected sentence differs from the erroneous option and equals the correct option.
- **Stored questions** without the structured block stay as they are; they are upgraded leaf by leaf, each with a test.
- **Correct answers** get feedback too (rule and second example), as the brief asks.

### 6.3 Phase 4: UI redesign and gamification
Principle: the learning engine records facts; gamification derives from them. Nothing in XP or streaks can change a question, a score or mastery.
- **Event model.** New table `learning_events(id, at, kind, ref, value)` with kinds such as `answer`, `session_submitted`, `lesson_opened`, `review_done`. Written from the same service calls that record answers (one place), never from the frontend.
- **Derived state.** XP, level, streak, daily goal and achievements are computed from events by `services/gamification.py` (pure functions, unit tested). Achievement definitions are data (`resources/achievements.json`: id, title, rule). Because they are derived, rules can change without migrating data, and a reset deletes events with everything else.
- **Settings.** Daily goal (questions per day) lives in `settings`. Rewards stay modest and never punish: a missed day lowers nothing already earned.
- **Learning path.** A recommended order per category using `concept_prerequisites` (now filled from the lesson files) and mastery status: next = unmastered categories whose prerequisites are mastered, weak ones first, plus due reviews. Pure function over the graph; tested on small graphs including a cycle-free guarantee.
- **UI.** Redesign after the six pages have tests (they do now). Reduced-motion media query on every animation, 44 px touch targets, keyboard paths kept, one dashboard with "today", "continue", "weak spots". Visual design is a separate step from this document.

### 6.4 Phase 5: integration and validation
Run the full mock in a real browser on a 1,000-answer database; screen-reader pass on the session page; macOS and Windows install from a clean clone; restart persistence; offline run with the network disabled; upgrade rehearsal on the owner's real backup; the human review sample (6.6).

### 6.5 Phase 6: old backlog
D-subject content (stored General Information questions are many, generators few), remaining generator and audit items in [TODO.md](TODO.md). Content here follows the rule: no fabricated facts; mark sample data apart from verified data.

### 6.6 Content quality gate (applies to every phase)
`scripts/verify_stored.py` checks structure (0 errors on 3,902 stored questions; 14 repeated-content warnings that seeding ignores). It cannot check truth. A person must review a random sample per subject (`--out review.csv` writes a 100-per-subject sheet with a blank verdict column); the error rate decides whether a full review is needed. Until then stored questions are marked unreviewed in [CONTENT-SOURCES.md](CONTENT-SOURCES.md).

### 6.7 Other examinations (not planned, kept possible)
A second examination is a content pack: manifest, namespaced subject codes and leaf keys, prerequisites, a mock layout in `settings_json`, its own questions. Hidden until activated. Before activating one: add a chooser (A4), scope export and backup labels, and decide how `learning_events` and progress are separated per examination.

## 7. Open risks, in order
1. Stored question correctness is unverified by a person (D3).
2. No rehearsal on a real user database (D2): none exists yet. Rehearse before the first schema change after real use begins.
3. Lesson coverage is 473 of 473 categories, all still status `authored` (not reviewed by the owner).
4. Question identity by hash (A2) will hurt once content is edited often; add a stable id before Phase 3 edits many stored questions.
5. Browser, screen-reader, macOS and Windows checks have not been run.

## 8. What I would revisit as it grows
Stable question ids; a pagination convention; a second registry merge (T8); moving lessons into a searchable index if they pass a few thousand; per-examination progress separation; PostgreSQL only if more than one student ever shares an instance.

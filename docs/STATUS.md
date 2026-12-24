# Project status

Last updated 2026-12-24. This lists what the standalone app covers compared with the original Artifact,
and what is not finished.

## Artifact feature parity

| Artifact feature | Standalone app |
|---|---|
| Dashboard: exam countdown, totals, streak, resume unfinished, weakest and recent categories, subject cards | Done |
| Subjects, topics, categories (473), filter | Done |
| Per-category page: stats, difficulty, question count | Done (`/category`) |
| Practice: mixed, subject, topic, category, mistake review | Done |
| Timer and 150-item, 190-minute mock exam (answers hidden until submit) | Done (server-side deadline) |
| Immediate feedback with per-option explanations, concept, tip | Done |
| Mark for review, question navigator, finish confirmation | Done |
| Reflection after a wrong answer (cause and note) | Done |
| Mistake notebook with wrong / recovering / consistent status | Done |
| Spaced review (1, 3, 7, 16, 35 days) | Done |
| Mastery rules (6+ answers, 2+ days, 85% of last 10, one non-easy correct) | Done |
| Progress page: by day, by subject, causes of mistakes, category table, quiz history | Done (Progress and Attempts) |
| Light, dark and system theme | Done |
| Export progress as JSON | Done (Settings) |
| Reset progress | Done, with an automatic backup first |
| Backups | Done (file backups in `data/backups/`, restore with safety copy) |
| **Import an Artifact progress backup (JSON)** | **Not implemented.** The Artifact identified questions differently, so old progress cannot be matched to the new database. Starting fresh is the supported path. |

## Question generation coverage

Python generators exist for **165 of 473** categories:

| Subject | Categories | With a Python generator |
|---|---|---|
| A Verbal | 81 | 37 (Synonyms, Antonyms and three Context clues categories via WordNet; 32 grammar categories in A2, A3 and A4 from rules and checked word tables) |
| B Numerical | 85 | 79 (the 6 Number systems concept categories are curated) |
| C Analytical | 88 | 49 (C2 logic: 25, C3 number/symbol patterns and odd-one-out: 2, C6 data interpretation: 22) |
| D General Information | 219 | 0 |

Every category still has questions: the other 308 are served from the curated bank (~1,000 questions) and the
legacy pool (~2,400 questions exported from the Artifact's own generators). Those categories repeat questions
sooner than generated ones do.

Not yet generated:
- **C1 verbal analogies** (12 categories), **C4 critical reasoning** and **C5 inference** (17 categories): these need
  written sentences or word-relation data, so they remain curated.
- **C3 figure problems** (rotations, reflections, symmetry, figure analogies and the like, 10 categories): they need a
  shape renderer; the number and symbol pattern and odd-one-out categories are done.
- **Verbal vocabulary and reading** (44 categories): homonyms, idioms, prefixes and roots, Filipino vocabulary, paragraph organization (A5) and reading comprehension (A6) need word data or passages. A5 and A6 have only three curated questions each, so they repeat quickly. **General Information** (all 219, mostly
  fact recall, expected to stay curated), and **General Information** (all 219, mostly
  fact recall, expected to stay curated).

Small logic categories (for example Modus ponens) have only a few dozen distinct generated questions, because the
space of valid forms is small. The engine mixes them with curated questions and never repeats one inside a session.

## Verification

- Backend: pytest suite (264 tests), run with outbound network blocked. Covers seeding, migrations preserving data, backup and
  restore, exam rules, scoring, timers, analytics, reset and export, independent recomputation of numerical, logic
  (truth tables, equivalences, argument forms), data-interpretation and number-pattern answers, WordNet generators and grammar generators (subject-verb agreement, a/an by pronunciation through cmudict, passive voice, sentence types and others).
- Frontend: Vitest component and hook tests, type check, production build.
- Browser: dashboard, practice flow, mock exam start, progress page, phone width, restart persistence.
- Not covered by automated tests: a real full 150-item mock run in the browser, screen-reader checks.

## Known limits

- WordNet questions are machine-generated. Adjective distractors can occasionally be near-synonyms of the answer.
- `scripts/setup.sh` needs internet once (pip, npm, WordNet). The app does not need it afterwards.
- Tested on Linux only.

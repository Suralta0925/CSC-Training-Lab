# Project status

Last updated 2026-12-27. For the learning overhaul (architecture, concept help, etymology, feedback, UI) see [PROJECT_STATUS.md](PROJECT_STATUS.md). This lists what the standalone app covers compared with the original Artifact,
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

A per-leaf audit with the known problems is in [LEAF-GENERATOR-AUDIT.md](LEAF-GENERATOR-AUDIT.md) and [LEAF-INVENTORY.md](LEAF-INVENTORY.md). Open work is in [TODO.md](TODO.md).

Python generators exist for **254 of 473** categories:

| Subject | Categories | With a Python generator |
|---|---|---|
| A Verbal | 81 | 81. Synonyms, Antonyms and Context clues via WordNet; grammar (A2, A3, A4) from rules and checked tables; A1 vocabulary, A5 paragraph organization and A6 reading from hand-written tables and passages |
| B Numerical | 85 | 85. The 6 Number systems categories are generated from a classifier that re-derives each answer; the audit shows no flags for B |
| C Analytical | 88 | 88 (C1 analogies: 12, C4 critical reasoning: 8, C5 inference: 9, C2 logic: 25, C3 figures, number patterns and odd-one-out: 12, C6 data interpretation: 22) |
| D General Information | 219 | 0 |

Every category still has questions: the other 219 are served from the curated bank (1,056 questions from the Artifact, plus
482 sourced General Information questions added since 2026-12-25) and the legacy pool (2,364 questions exported from the
Artifact's own generators). Those categories repeat questions sooner than generated ones do.

Recent changes to coverage (details in [CHANGELOG.md](CHANGELOG.md)):
- Analytical (C) is complete: all 88 leaves have generators and the audit reports no flags on B or C. The six C2 leaves that had low variety or no difficulty effect (contrapositive, converse and inverse, modus ponens, modus tollens, compound propositions, syllogisms) now reword the statements (if, only if, whenever), draw on a larger pool of statements, add an unrelated premise at difficulty 3, and use three disguised connectives. Remaining audit flags are in A (26 leaves) and D (153 leaves).
- C4 critical reasoning (8 leaves) is generated. Seven leaves use 18 hand-written short arguments, each with a necessary assumption, a sufficient rule, a statement that weakens, one that strengthens, an irrelevant statement, two supported claims and one unsupported claim; the role of every option comes from which field it was taken from, and tests check the structure (the premise and conclusion share no key term, each assumption names both terms). Hidden premises are rule-based and checked by enumerating possible worlds. The argument texts have not been reviewed by a second person, so their wording and the judgment that, for example, a statement is "necessary" are the author's, not independently verified.
- C5 inference (9 leaves) is generated: deduction from a rule and a fact, syllogisms, if-then reasoning, ordering and assignment puzzles, induction from a sample, cause versus association, and supported or unestablished conclusions from small data series. Each key is recomputed by enumerating possible worlds, truth tables, brute-force solving or the numbers shown. Wording of the stems is plain templates, so the questions read alike; a human has not reviewed them.
- C1 verbal analogies (12 leaves) are generated from hand-written word-pair tables (about 20 to 28 pairs per relationship; 13 chains and 20 scales for order and degree). Each leaf gives about 360 distinct questions in the audit probe. The word lists are small, so they will repeat over many sessions; they have not been reviewed by a second person.
- Numerical (B) is complete: the 6 Number systems leaves have generators, and fractions to decimals, decimal to fraction, direct, inverse and unit-rate problems, exponents, square roots, square and cube patterns, Fibonacci-type and combined-operation sequences were rewritten so difficulty changes the questions and variety is higher. The audit reports no flags on any B leaf.
- Statistics are kept per leaf (migration 0003), so the same question in two leaves no longer shares one record.
- C3 figure problems (rotations, reflections, symmetry, figure sequences, patterns, grids, classification, analogies, spatial relationships, visual transformations) are generated, using the figure renderer that was already in the frontend. Rotation and reflection answers are checked against the renderer's own coordinates. Spatial relationships and symmetry are text questions (compass turns, rows, dice, lines of symmetry, letters).
- Overlapping leaves (fractions, percent, sequences, work problems, article errors, paragraph tasks) now ask different things; the overlap probe reports 0 pairs over the limit.
- General Information: 66 of the 77 D1 leaves (Articles II to XVIII and all of the Bill of Rights) hold 10 to 11 sourced questions, each with a constitutional reference. Not yet done: the 11 D1 Government structure leaves, and all of D2, D3 and D4. About 177 of 473 leaves still hold only 3 stored questions, mostly in D2 to D4.
- No human has reviewed the new General Information questions yet (TODO T3b). See [CONTENT-SOURCES.md](CONTENT-SOURCES.md).

Not yet generated:
- **General Information** (all 219, mostly fact recall, expected to stay curated).

Verbal is generated in all 81 categories, but several rest on small hand-written tables, so they repeat sooner than the rule-based ones:
A6 reading comprehension has 9 English and 4 Filipino passages (about 9 to 18 distinct questions per category), A5 compare-and-contrast and
spatial organization have 3 to 4 paragraphs each, and A4 Subject and predicate has about 12 distinct questions. Commonly confused words has 51 sentences.
Adding passages and rows is the way to improve these.

Small logic categories (for example Modus ponens) have only a few dozen distinct generated questions, because the
space of valid forms is small. The engine mixes them with curated questions and never repeats one inside a session.

## Verification

- Backend: pytest suite (560 tests as of 2026-12-27; 392 when this line was first written), run with outbound network blocked. Covers seeding, migrations preserving data, backup and
  restore, exam rules, scoring, timers, analytics, reset and export, independent recomputation of numerical, logic
  (truth tables, equivalences, argument forms), data-interpretation and number-pattern answers, WordNet generators and grammar, vocabulary, paragraph and reading generators (subject-verb agreement, a/an by pronunciation through cmudict, passive voice, sentence types and others).
- Frontend: Vitest component and hook tests (39 tests; 6 added for the lesson panel 2026-12-27), type check, production build. Run again on 2026-12-27 after the lesson panel was added.
- Browser: dashboard, practice flow, mock exam start, progress page, phone width, restart persistence.
- Not rechecked in a browser since 2026-12-24: the UI after migration 0003. Restoring a real user backup after migration 0003 has not been tried.
- Not covered by automated tests: a real full 150-item mock run in the browser, screen-reader checks.

## Known limits

- WordNet questions are machine-generated. Adjective distractors can occasionally be near-synonyms of the answer.
- `scripts/setup.sh` needs internet once (pip, pnpm, WordNet). The app does not need it afterwards.
- Tested on Linux only.

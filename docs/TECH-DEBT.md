# Technical debt review

Date: 2026-12-27. Code at `main` `14b51c8`. Everything under "Evidence" was measured in this session; items marked *judgement* are opinions. Open work from earlier audits (T-, L-, A- items) is in [TODO.md](TODO.md); this file ranks it together with what the review found.

Scoring: Impact (1 to 5) and Risk (1 to 5) as defined in the brief, Effort 1 (hours) to 5 (weeks). **Priority = (Impact + Risk) × (6 − Effort).**

## Result of the remediation (2026-12-28)
Measured after the work; the review below is the baseline from 2026-12-27.

| # | Result | Status |
|---|---|---|
| D1 | `backend/constraints.txt` (full freeze from a clean venv) used by `scripts/setup.sh` and CI; runtime and dev requirements split | Done |
| D2 | Upgrade 0003 to 0004 rehearsed on synthetic data made by the old code (`scripts/rehearsal/`): old rows unchanged, 37 prerequisite rows added, app starts. Not done on the owner's real backup | **Closed 2026-12-28:** the owner confirmed no real data exists yet. Repeat the rehearsal on a real backup before the first schema change after real use begins |
| D3 | `scripts/verify_stored.py` scans all 3,902 stored questions (0 errors, 14 repeated-content warnings that seeding ignores) and writes a 100-per-subject review sheet. Validator coverage 65% to 100%. Nobody has checked the facts | **Partly:** the owner is the only reviewer for now (a friend may help later). Run `verify_stored.py --out review.csv` and review the sheet |
| D4 | `react-router-dom` 7.18.8; `pnpm audit --prod` reports nothing | Done |
| D5 | ruff, mypy (74 files), ESLint, Prettier, `.github/workflows/ci.yml` (lint, format, types, tests with coverage floors, build, audit). The first GitHub run failed on pnpm setup (the version lives in `frontend/package.json`, so the action now gets `package_json_file`); re-run pending | Done locally; first CI run pending |
| D6 | Lesson prerequisites are copied into `concept_prerequisites` at seed time (seed version 5); lesson files stay authoritative (D17) | Done |
| D7 | Tests for Dashboard, Practice, Subjects, Notebook, History, Results; 74 frontend tests, 88.6% statements, floor 85%. The tests found and fixed a real bug (question-count field snapped to 1 while typing) | Done |
| D8 | One seeded template database copied per test: 135 s to about 50 s | Done |
| D9 | `docs/README.md` names one owner file per fact; `test_docs.py` fails on a missing route, a stale migration name or a broken link | Done |
| D10 | `ruff format` and Prettier applied in one commit with no behaviour change | Done |
| D11 | SQL moved out of progress, analytics and userdata (L1). Two generator registries (T8) left on purpose: the verbal table has a different function signature and merging it before the exam adds risk without a user-visible gain | L1 done; **T8 deferred** |
| D12 | `__import__` removed, `cap` shared (`generators/textutil.py`), dead variables and duplicate function removed, `raise ... from None`. Broad `except Exception` in `database/session.py` (re-raises after rollback) and `wordnet_status.py` (returns False) kept: both are deliberate. `content_pack.validate` (71 lines) and `analytics.build` (about 60) not split | Mostly done |
| D13 | vite 6, vitest 3, pnpm overrides for tinypool. 8 moderate dev-only advisories remain (vitest 3 and glob in the coverage plugin; the fix needs vitest 4 and a newer Node). React 18 kept | Accepted, dev only |
| D14 | `leaf_statuses` does two queries in total instead of two per category | Done (not re-measured with 600 answers) |

Not measured after the work: a browser run after the Router 7 upgrade, a large-history timing, macOS and Windows installs, screen-reader use.

## Evidence (baseline, 2026-12-27)
| Measure | Result |
|---|---|
| Size | backend app 8,632 lines, backend tests 4,284, frontend 1,318, scripts 997 |
| Backend tests | 560 passed, 98% line coverage (5,249 statements, 109 missed). Only `validators/question.py` is under 80% (65%). The suite takes 140 s (215 s under coverage). Slowest items are fixture setup (up to 11 s in `test_analytics.py`) |
| Frontend tests | 39 tests, 8 files. Pages without a test: Dashboard, Practice, Subjects/SubjectPage, Notebook, History, Results. No frontend coverage tool |
| Python dependencies | `requirements.txt` has only lower bounds (`>=`), no lock or constraints file. `pip-audit`: no known vulnerabilities. Outdated: fastapi 0.168.4 vs 0.169.0 (minor) |
| Frontend dependencies | `pnpm audit`: 8 production advisories (2 high) all in `react-router`/`@remix-run/router`. Installed `react-router-dom` is 6.28.0; 6.30.6 is available inside the `^6.28.0` range. Two advisories (including a high ReDoS in `matchPath`) list 7.18.3 as the first fix, so they need the v7 migration. Dev tools (vite 5, vitest 2, tinypool, parse5) carry critical or high advisories that affect the dev server and test runner only |
| Tooling | No CI workflow, no ruff, mypy, ESLint, Prettier or pre-commit. `useAsync.ts` has two `eslint-disable` comments for a linter that is not installed |
| Code shape | 1,181 backend lines are over 140 characters (434 over 200) and 140 in the frontend. Two functions are over 60 lines: `content_pack.validate` (71), `analytics.build` (70). No `TODO`/`FIXME` markers |
| Small smells | `__import__` used in `main.py:24` and `api/routes/system.py:15`; two broad `except Exception` (`database/session.py:49`, `wordnet_status.py:10`); helper `cap` duplicated in `logic.py`, `inference.py`, `reasoning.py` |
| Structure | Two generator registries (`numerical/helpers.fam`, `verbal/bank.leaf`); SQL in `services/progress`, `analytics`, `userdata` (and installer code in `seed`, `content_pack`) |
| Performance | With about 600 answers: `/api/progress` 143 ms, `/api/analytics` 148 ms, `/api/mistakes` 91 ms, export 96 ms, mock session creation 0.2 s. `leaf_status` runs two queries per leaf, so these grow with history |
| Content | The Artifact export (1,056 curated and 2,364 legacy questions) and the 482 General Information questions have not been checked by anyone but the author. Filipino content is unreviewed by a Filipino speaker |
| Docs | 1,682 lines in 13 files. Today's review found stale commit references, seed version and test counts in `ARCHITECTURE.md` and `STATUS.md` |

Not measured: frontend coverage, browser behaviour on the full 150-item mock, screen-reader use, macOS and Windows installs, behaviour on a real user database.

## Prioritised list
| # | Debt | Type | I | R | E | Priority | Why it matters |
|---|---|---|---|---|---|---|---|
| D1 | Python dependencies unpinned; no lock file | Dependency | 3 | 4 | 2 | **28** | "Setup from a clean clone" is a project requirement. Today a new install pulls whatever is newest, so a student's copy can differ from the tested one, offline-first or not |
| D2 | Migrations 0003 and 0004 never rehearsed on a real user backup | Test | 3 | 4 | 2 | **28** | Student progress is the one thing that must not be lost. Tests use synthetic databases; a backup is taken before migrating, which limits but does not remove the risk |
| D3 | Stored questions not independently verified | Content | 4 | 5 | 3 | **27** | A wrong key teaches a wrong answer before the 2027-03-14 exam. A random sample review is cheaper than a full one and tells us the error rate |
| D4 | `react-router-dom` 6.28.0 installed with 6 fixable advisories | Dependency | 2 | 3 | 1 | **25** | One command inside the existing version range. The app is local and serves no untrusted URLs, so real exposure is low, but it is the cheapest item here |
| D5 | No linter, formatter, type checker for Python, or CI | Infrastructure | 3 | 3 | 2 | **24** | The workflow requires "run the linter if available" and none is. Regressions are caught only when someone runs the tests by hand |
| D6 | Prerequisites live in lesson files and in an empty `concept_prerequisites` table (A1) | Architecture | 3 | 3 | 2 | **24** | Phase 4's learning path needs one source. Cheaper now than after more lessons are written |
| D7 | Six pages have no tests, and Phase 4 will rewrite them | Test | 4 | 3 | 3 | **21** | A redesign without regression tests cannot show that practice, notebook, history and results still work |
| D8 | Backend suite is slow because most tests seed the full database | Test | 3 | 2 | 2 | **20** | Slow feedback discourages running it. A seeded template database copied per test should cut most of the 140 s (not measured) |
| D9 | Documentation drift across overlapping status files | Documentation | 2 | 3 | 2 | **20** | Four files describe status (`STATUS`, `PROJECT_STATUS`, `SESSION-HANDOFF`, `TODO`). Today's review found stale numbers in two |
| D10 | Very long lines, no formatter | Code | 3 | 2 | 3 | **15** | Hard to review diffs and spot errors. One formatter commit, kept separate from feature work |
| D11 | SQL in services (L1) and two generator registries (T8) | Architecture | 3 | 2 | 3 | **15** | Both already recorded. They get more expensive as more generators and queries are added |
| D12 | Small smells: `__import__`, broad excepts, duplicated `cap`, two 70-line functions | Code | 1 | 1 | 1 | **10** | Fix when touching those files |
| D13 | Dev-tool advisories (vite, vitest, tinypool, parse5); React 18 and Router 6 are a major behind | Dependency | 1 | 2 | 3 | **9** | Affects developers only. Combine with a planned upgrade rather than chase it |
| D14 | N+1 queries in progress and analytics | Performance | 1 | 2 | 3 | **9** | Fine today; revisit if the dashboard passes about 500 ms |

## Phased plan (alongside feature work)
- **Phase A, before more features (about one day).** D1 pin with `pip freeze` into a constraints file and use it in `setup.sh`; D4 `pnpm update react-router-dom`; D5 add ruff (check only), ESLint with the react-hooks rules, and a GitHub Actions workflow that runs pytest, vitest and the build; D2 restore a copy of the owner's real backup (if one exists) into a scratch folder and run the upgrade.
- **Phase B, during Phases 1 to 4.** D6 before the learning-path work; D7 write tests for the six pages before the UI redesign starts; D8 when the suite passes five minutes under CI; D9 make `PROJECT_STATUS.md` the single status page and have the other files point to it.
- **Phase C, Phase 6 or a quiet week.** D3 sampled review (for example 100 random stored questions per subject, errors logged in `CONTENT-SOURCES.md`); D10 one formatting commit; D11 L1 and T8; D12 as files are touched; D13 with a React 19 and Router 7 decision; D14 on measurement.

## Decisions from the owner (2026-12-28)
- D3: the owner reviews the sample himself; a friend may take over later. Error rate from the sample decides whether a full review is needed.
- D2: no real data exists yet, so there is nothing to rehearse on.

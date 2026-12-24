# Session handoff

Written 2026-12-24 (Asia/Manila evening). Read this first, then [STATUS.md](STATUS.md) and [TODO.md](TODO.md). Verify it against `git status` and `git log` before trusting it.

## State
- Branch `main`. Code base commit: `38e2354` (Verbal generators merged and pushed). The documentation commit that adds this file follows it; `git log -3` shows both.
- Working tree: clean when this was written (nothing uncommitted, nothing stashed). Remote `origin` is `https://github.com/Suralta0925/csc-training-lab` (the old SSH URL moved; the project owner said not to use SSH any more, push over HTTPS through the session's GitHub connection).

## Last completed task
Documentation system and per-leaf audit (owner's "Documentation and Leaf Audit" brief): `docs/ARCHITECTURE.md`, `DECISIONS.md`, `CHANGELOG.md`, `TODO.md`, this file,
`LEAF-GENERATOR-AUDIT.md`, generated `LEAF-INVENTORY.md`, and `scripts/audit_leaves.py`. README and STATUS were corrected (209 of 473 leaves generated; README had listed only the WordNet leaves).
No application code was changed in this task.

Before it: all 81 Verbal leaves got generators (A1 tables, A2/A3/A4 grammar, A5 paragraphs, A6 passages).

## Current task
None in progress. The audit found problems that need a decision before code changes (see TODO T1 and the "unknowns" in the audit, section 15).

## Next concrete action
Ask the owner audit question 3, then do **TODO T1**:
1. Add `backend/alembic/versions/0003_*.py` making `question_stats` unique on `(category_id, content_hash)`; drop the unique on `content_hash`; merge or keep existing rows without deleting data.
2. Change `backend/app/repositories/exam.py::stat` and its callers (`services/progress.apply_attempt`, `services/questions.draw`) to pass the category.
3. Add the failing test first: answer identical content under `B1/Fractions/Proper fractions` and `Improper fractions`, check both leaves' mistake lists and due dates.
4. Run `cd backend && pytest`, then restore a pre-migration backup into a temporary data dir and open it.

## Known problems (details in the audit)
- F1: leaves that share a generator can produce identical questions and share one `question_stats` row. F2: some shared functions ignore the leaf (Proper fractions get improper-fraction items).
- 243 leaves have only 3 stored questions (all 219 General Information leaves). 39 generated leaves ignore difficulty. 27 have fewer than 40 distinct questions.
- Filipino vocabulary, sawikain and passages are unreviewed by a Filipino speaker. Correctness of stored questions was not re-verified.
- Failed tests: none known.

## Tests run on `38e2354` (actual results)
- `cd backend && pytest`: 287 passed, 1 warning (a Starlette deprecation about `httpx`).
- `cd frontend && npm test`: 7 files, 31 tests passed. `npm run build`: type check and production build succeeded.
- `PYTHONPATH=backend .venv/bin/python scripts/audit_leaves.py`: 473 leaves, database and seed files agree, 0 probe failures.
- Not run: a full 150-item mock in a browser, screen-reader checks, any macOS or Windows run. The cmudict tests only run when `backend/requirements-dev.txt` is installed (it was in the session's venv).

## Environment notes
- The previous sessions ran in a cloud container, not on the owner's laptop: repo at `/home/claude/csc-training-lab`, venv `.venv`. A new session needs `scripts/setup.sh` (installs Python and npm packages and downloads WordNet) and `pip install -r backend/requirements-dev.txt`.
- Local git identity used: "Vince Ian R. Suralta". Commit trailers: `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>` and `Claude-Session: <session url>`.

## Safety rules from the owner (keep following them)
- Feature branch, then `git merge --no-ff` into `main`, then push. Never force-push, never delete remote branches, never overwrite unrelated remote commits, never commit secrets or `data/`.
- Run tests, type check and build, inspect `git diff`, and look for secrets before every push. Never claim a test passed that did not run.
- Never delete the database, history, answers or settings; take a backup before any migration or reset; do not change leaf keys.
- After every push, report: Development (implemented, improved, remaining), Testing (what ran and its results), Git (message, hash, branch, push status).
- Update `STATUS.md`, `CHANGELOG.md`, `TODO.md` and this file when work changes them.

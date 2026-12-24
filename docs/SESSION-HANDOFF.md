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
None in progress. Last finished: TODO T1 (statistics per leaf, migration 0003).

## Next concrete action
Do **TODO T2** (per-leaf rules for the 28 overlapping pairs; start with B1 Proper vs Improper fractions, Decimal operations vs place values, Discounts vs Markup and markdown), then T3 (stored questions for the 243 leaves with 3). Re-run `PYTHONPATH=backend .venv/bin/python scripts/audit_leaves.py --draws 100` after T2 and check each pair shares under 10 percent of questions.

## Known problems (details in the audit)
- F1 (statistics sharing) is fixed; leaves that share a generator can still produce identical questions (T2). F2: some shared functions ignore the leaf (Proper fractions get improper-fraction items).
- 243 leaves have only 3 stored questions (all 219 General Information leaves). 39 generated leaves ignore difficulty. 27 have fewer than 40 distinct questions.
- Filipino vocabulary, sawikain and passages are unreviewed by a Filipino speaker. Correctness of stored questions was not re-verified.
- Failed tests: none known.

## Tests run on the T1 branch (actual results)
- `cd backend && pytest`: 290 passed, 1 warning (a Starlette deprecation about `httpx`).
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

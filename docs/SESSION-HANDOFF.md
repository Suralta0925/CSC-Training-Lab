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
Owner's order (2026-12-26): finish the Analytical category (C) before more General Information (D). Done so far: B Numerical completed (85 of 85 leaves generated, no audit flags) and C3 figure problems (10 leaves), both 2026-12-26. In progress: none. Left in C: C1 analogies (12 leaves, TODO T6), C4 critical reasoning (8) and C5 inference (9) (17 leaves at 3 stored questions each), thin spots in C2 (low variety: contrapositive, converse and inverse, modus ponens, modus tollens; difficulty has little effect).

## Next concrete action
Write C1 analogies: a table of word pairs per relationship (synonym, antonym, part-whole, function, cause-effect, tool-user, category-example, degree, worker-workplace, characteristic, sequence), a generator that builds "A : B :: C : ?" with distractors taken from other relationships, and tests that recompute each answer from the table. Then C4/C5 (rule-based syllogisms and conditionals for C5, hand-written arguments with a verified answer key for C4), then the C2 variety fixes. D1 Government structure (RA 7160) and D2 to D4 wait until C is done (`d1_government_structure.py`; RA 7160 fetched only up to Sec. 89).

## Known problems (details in the audit)
- F1 and F2 are fixed (statistics per leaf; overlapping leaves reworked). A6 reading leaves still overlap on purpose.
- About 192 leaves still have only 3 stored questions (D1 Bill of Rights, other articles, government structure; all of D2 to D4). 39 generated leaves ignore difficulty. 27 have fewer than 40 distinct questions.
- Filipino vocabulary, sawikain and passages are unreviewed by a Filipino speaker. Correctness of stored questions was not re-verified.
- Failed tests: none known.

## Tests run on the T1 branch (actual results)
- `cd backend && pytest`: 392 passed, 1 warning (a Starlette deprecation about `httpx`).
- `cd frontend && pnpm test`: 7 files, 32 tests passed. `pnpm build`: type check and production build succeeded.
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

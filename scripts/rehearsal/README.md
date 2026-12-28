# Upgrade rehearsal

Proves that a database made by an older release survives an upgrade with the current code (rows kept, new tables filled).

1. `git worktree add /tmp/old <old-commit>` (the commit before the migration under test).
2. Edit the paths at the top of `make_old.py` to that worktree and a scratch data dir, then run it with the project venv: it plays two sessions through the old API.
3. `dump.py before.json` records the old rows, `upgrade_new.py` starts the current app on the same data dir (this runs the migrations),
   then compare the old rows with the new database (old rows must be unchanged, new columns appended).

Last run: 0003 -> 0004 on synthetic data, all old rows unchanged, 37 prerequisite rows added. A rehearsal on the owner's real backup has not been done.

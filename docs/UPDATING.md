# Updating without losing your data

Your progress lives in `data/csc_training.db`, which is git-ignored, so `git pull` never touches it.

```bash
scripts/backup.sh     # optional extra safety copy
scripts/stop.sh
git pull
scripts/setup.sh      # reinstalls dependencies, rebuilds the frontend, applies migrations
scripts/run.sh
```

On Android see the Termux section of the [README](../README.md#android-termux), in particular after a Python upgrade.

What the app guarantees on update:
- **Migrations only add or alter.** Alembic migrations give new columns defaults, so existing rows survive.
  A backup is written to `data/backups/` before any migration that touches existing data.
- **Seeding is add-only.** New curated questions are added; existing questions, your attempts, answers,
  reflections and settings are never overwritten or deleted.
- **Sessions keep snapshots** of every question you were shown, so old attempts still display correctly
  even if a generator or the question bank changes.

If something looks wrong after an update, stop the app and restore: `scripts/backup.sh restore <file>`.
If `git pull` reports a conflict, do not discard your changes; resolve it or ask for help first.
Never commit `data/`.

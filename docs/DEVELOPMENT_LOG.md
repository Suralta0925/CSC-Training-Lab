# DEVELOPMENT LOG (learning overhaul)

Concise, chronological. Earlier history: [CHANGELOG.md](CHANGELOG.md).

## 2026-12-27
- Owner brief received: re-prioritised to architecture readiness, concept help, etymology, grammar feedback, UI and gamification. Older tasks preserved in TODO.md and deferred to Phase 6.
- Phase 0 audit done (findings in PROJECT_STATUS.md). Key decision: treat the existing leaf as the concept, and add only an `examinations` table, a subject-to-examination link and a prerequisite table instead of a new content hierarchy.
- Phase 0.1 built (migration `0004`, `content_pack` service, examination-scoped catalog, mock layout in data). Problem: rebuilding `subjects` with `batch_alter_table` failed on SQLite foreign keys (`question_categories` points at it); solved with a plain `ALTER TABLE ADD COLUMN`, documented in D15. Problem: the CSC mock constants lived in `services/exam.py`; moved to examination settings. Verified by 22 new tests, the full suite and a live run.

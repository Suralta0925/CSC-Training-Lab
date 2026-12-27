# DEVELOPMENT LOG (learning overhaul)

Concise, chronological. Earlier history: [CHANGELOG.md](CHANGELOG.md).

## 2026-12-27
- Owner brief received: re-prioritised to architecture readiness, concept help, etymology, grammar feedback, UI and gamification. Older tasks preserved in TODO.md and deferred to Phase 6.
- Phase 0 audit done (findings in PROJECT_STATUS.md). Key decision: treat the existing leaf as the concept, and add only an `examinations` table, a subject-to-examination link and a prerequisite table instead of a new content hierarchy.
- Phase 0.1 built (migration `0004`, `content_pack` service, examination-scoped catalog, mock layout in data). Problem: rebuilding `subjects` with `batch_alter_table` failed on SQLite foreign keys (`question_categories` points at it); solved with a plain `ALTER TABLE ADD COLUMN`, documented in D15. Problem: the CSC mock constants lived in `services/exam.py`; moved to examination settings. Verified by 22 new tests, the full suite and a live run.
- Phase 1 mechanism built: lesson JSON store, search, API, `?` panel, "Learn and search". Decision: lessons stay in versioned JSON files read-only at runtime (no DB table) because they are content, not student data, and search over a few hundred documents needs no index. Problem: the category heading got the help button inside the `<h1>`, which changed its accessible name and broke a test; the button moved beside the heading. Problem: two covered leaves share the name "Discounts"; the panel now shows the group (`Financial problems › Simple interest`). Content is the long part: 4 of an eventual ~470 lessons written.

# Changelog

Reconstructed from `git log` and the documents in `docs/`. Dates are commit dates. Types: **feature**, **fix**, **data**, **architecture**, **docs**.

## 2026-12-25
- **fix / architecture** Audit F1 resolved. `question_stats` is now unique per `(category_id, content_hash)` (migration `0003_question_stats_per_leaf`, table rebuilt, all rows kept). `repo.stat` and `repo.latest_snapshot` take the category; mistakes mode, `/mistakes`, and the Notebook list key use leaf plus hash. The JSON export now includes each statistic's leaf. 3 new tests (`test_stats_per_leaf.py`); 290 backend tests.

## 2026-12-24
- **docs** Documentation system (`ARCHITECTURE`, `DECISIONS`, `CHANGELOG`, `TODO`, `SESSION-HANDOFF`), `LEAF-GENERATOR-AUDIT.md`, generated `LEAF-INVENTORY.md`, `scripts/audit_leaves.py`.
- **feature** (`38e2354`, `031f79c`, `3cdf53f`) Verbal A1 vocabulary, A2 relationships and contextual vocabulary, A4 phrase identification and arrangement, A5 paragraph organization, and A6 reading generators. All 81 Verbal leaves now have a generator. 287 backend tests.
- **feature** (`310b708`, `baad288`) 32 rule-based grammar generators (A2, A3, A4). A mock-exam duplicate check was tightened (it compared stem and options only).
- **feature** (`fae0144`, `65e53c5`) Analytical generators: C2 logic (25), C3 number/symbol patterns and odd one out (2), C6 data interpretation (22), with independently recomputed answers.
- **feature** (`9341105`, `9de2270`) Analytics, progress page, category page, JSON export, progress reset, docs.
- **fix** Progress counted answers from unsubmitted timed sessions; submit now sets `submitted_at` first and queries exclude unsubmitted timed answers.

## 2026-12-23
- **feature** (`bbb3751`, `9e60d28`) React frontend, static serving with SPA fallback.
- **fix** WordNet thread race; NLTK reads are serialised with `WN_LOCK`.
- **feature** (`9906499`, `a402147`) Offline WordNet generators for Synonyms, Antonyms and three Context clues leaves.
- **feature** (`b394b2d`, `2a4ddfa`) 79 Numerical generators, legacy generated pool, independent answer recomputation tests.
- **feature** (`49d7101`, `0c787e1`) Examination engine: sessions, timers, scoring, spaced review, mistake review, progress, catalog API.
- **data** (`7d644d7`, `f0945d7`) Artifact reference snapshot, JSON seed (4 subjects, 473 leaves, curated questions), seed loader, validator.
- **architecture** (`9411431`, `3d40bfc`) Backend foundation: SQLAlchemy models, Alembic initial migration, backup and restore, settings API, setup and run scripts.
- **docs** (`8b327a2`) Phase 1 extraction report and migration plan.

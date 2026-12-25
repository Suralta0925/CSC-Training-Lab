# TODO

Open work only. Completed items go to [CHANGELOG.md](CHANGELOG.md). Evidence for each item is in [LEAF-GENERATOR-AUDIT.md](LEAF-GENERATOR-AUDIT.md).

## Critical
None open. (T1 per-leaf statistics and T2 overlapping leaves are done: see CHANGELOG 2026-12-25.)

## High
- **T3. Stored questions for the General Information and other thin leaves (in progress).** Done 2026-12-25: 51 D1 leaves (Articles II, III, VI, VII, VIII, IX and related provisions) have 10 to 11 sourced questions. Still at 3 stored questions: D1 Other constitutional articles (15), D1 Government structure (11), all of D2 (38), D3 (50) and D4 (54), and C1, C3, C4, C5 and B1 Number systems partly. Next: D1 Other constitutional articles (Articles IV, V, X, XI, XII, XIV to XVIII; the text is already fetched and cross-checked in the session notes, re-fetch to be safe) and Government structure, then D2 (RA 6713 and civil service law, which need sources fetched first).
  Rules: every question cites its source, facts are cross-checked against a fetched text, and `docs/CONTENT-SOURCES.md` says what was and was not verified. Verify: `scripts/audit_leaves.py` flags clear (at least 10 stored, every difficulty present); `backend/tests/test_curated_d.py` passes. A human review of the questions is still needed (T3b).
- **T3b. Human review of the new General Information questions.** Nobody has checked them but the assistant; ask the owner or a reviewer to spot-check a sample against the Constitution.
- **T4. Difficulty has no real effect on 39 generated leaves (F3).** Either implement difficulty (A6 passages, grammar items) or show "no difficulty" in the UI for those leaves. Verify: probe overlap between difficulty 1 and 3 under 50 percent or the label removed.

## Medium
- **T5. Thin question spaces (F4).** 27 generated leaves with under 40 distinct questions: A6 passages (9 English, 4 Filipino), A3 punctuation, dangling and misplaced modifiers, A4 subject and predicate, A5 compare and contrast, C2 forms, B2 geometric patterns. Verify: the inventory shows at least 40.
- **T6. C1 word analogies (12 leaves)** from WordNet relations plus curated pairs, with screening and an independent check.
- **T7. C3 figure problems (10 leaves)** need an SVG renderer and geometric verification.
- **T8. Merge the two registries (`fam`, `bank.leaf`) into `LeafSpec` with per-leaf configuration** and a syllabus-key check for every registration (audit section 5).
- **T9. Install dev requirements in `scripts/setup.sh` or document `pip install -r backend/requirements-dev.txt`**; without it the cmudict tests skip silently.
- **T10. Review Filipino content** (vocabulary, sawikain, 4 passages) with a Filipino speaker.

## Low
- **L1. Move the SQL in `services/progress.py`, `analytics.py`, `userdata.py` into repositories** (decision D4).
- **L2. Importer for Artifact progress backups** (decision D13) only if the owner has data to keep.
- **L3. Automated full 150-item mock run in a browser; screen-reader audit; macOS and Windows runs.**
- **L4. WordNet distractor quality** (loose distractors are documented, not fixed).

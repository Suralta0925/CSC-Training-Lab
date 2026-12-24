# TODO

Open work only. Completed items go to [CHANGELOG.md](CHANGELOG.md). Evidence for each item is in [LEAF-GENERATOR-AUDIT.md](LEAF-GENERATOR-AUDIT.md).

## Critical
- **T1. Per-question statistics shared across leaves (audit F1).** `question_stats.content_hash` is unique and `progress.apply_attempt` finds rows by hash only, so two leaves that emit identical content share one row and one `category_id`.
  Fix: Alembic migration 0003 with unique `(category_id, content_hash)`, update `repo.stat` and every caller to pass the category, migrate existing rows without loss.
  Blocker: decision on audit question 3. Verify: a test that answers the same content under two leaves and checks both mistake lists and due dates; the full suite passes; a backup restores after the migration.

## High
- **T2. Leaves with objectives that differ but share one function (F2).** `arithmetic.forms` (Proper/Improper fractions), `pct_apply` (Discounts vs Markup and markdown), decimal operations vs place values, B2 sequence leaves, B3 work leaves, A2 Articles vs A3 Incorrect article usage and others (28 pairs).
  Verify: re-run the overlap probe in the audit; each pair shares under 10 percent of questions.
- **T3. 243 leaves have only 3 stored questions** (D 219, C1 and C3 partly, C4, C5, B1 Number systems). Write verified, referenced questions at difficulties 1 to 3, start with D1 and D2.
  Verify: `scripts/audit_leaves.py` flags clear (at least 10 stored questions, every difficulty present).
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

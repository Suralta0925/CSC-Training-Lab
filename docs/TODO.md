# TODO

Open work only. A ranked view with scores and a phased plan is in [TECH-DEBT.md](TECH-DEBT.md). Completed items go to [CHANGELOG.md](CHANGELOG.md). Evidence for each item is in [LEAF-GENERATOR-AUDIT.md](LEAF-GENERATOR-AUDIT.md).

## Critical
None open. (T1 per-leaf statistics and T2 overlapping leaves are done: see CHANGELOG 2026-12-25.)

## High
- **T3. Stored questions for the General Information and other thin leaves (in progress).** Done 2026-12-26: 66 D1 leaves (Articles II to IX and related provisions, and all 15 Articles IV to XVIII leaves) have 10 to 11 sourced questions. Still at 3 stored questions: D1 Government structure (11), all of D2 (38), D3 (50) and D4 (54), and C1, C3, C4, C5 and B1 Number systems partly. Next: D1 Government structure (needs RA 7160 sections 284 and 384 onward fetched first), then D2 (RA 6713 and civil service law, which need sources fetched first).
  Rules: every question cites its source, facts are cross-checked against a fetched text, and `docs/CONTENT-SOURCES.md` says what was and was not verified. Verify: `scripts/audit_leaves.py` flags clear (at least 10 stored, every difficulty present); `backend/tests/test_curated_d.py` passes. A human review of the questions is still needed (T3b).
- **T3b. Human review of the new General Information questions.** Nobody has checked them but the assistant; ask the owner or a reviewer to spot-check a sample against the Constitution.
- **T4. Difficulty has no real effect on generated leaves outside B (F3; B is done).** Either implement difficulty (A6 passages, grammar items) or show "no difficulty" in the UI for those leaves. Verify: probe overlap between difficulty 1 and 3 under 50 percent or the label removed.

## Medium
- **T5. Thin question spaces (F4).** 27 generated leaves with under 40 distinct questions: A6 passages (9 English, 4 Filipino), A3 punctuation, dangling and misplaced modifiers, A4 subject and predicate, A5 compare and contrast, C2 forms, B2 geometric patterns. Verify: the inventory shows at least 40.
- **T6. C1 word analogies (12 leaves): done 2026-12-26** (`generators/analytical/analogies.py`, tables in `analogy_data.py`, tested in `test_analogies.py`). Open: a second person should read the word tables for ambiguous pairs.
- **T6d. C2 variety fixes: done 2026-12-26** (`logic.py`, `test_logic_variety.py`).
- **T6c. C4 critical reasoning (8 leaves): done 2026-12-26** (`generators/analytical/reasoning.py`, bank in `reasoning_data.py`, `test_reasoning.py`). Open: a second person should read the 18 arguments; adding more arguments raises variety (about 250 to 430 distinct questions per leaf now).
- **T6b. C5 inference (9 leaves): done 2026-12-26** (`generators/analytical/inference.py`, tested in `test_inference.py`).
- **T7. C3 figure problems (10 leaves): done 2026-12-26** (`generators/analytical/figures.py`, tested against the renderer's geometry). Left: a browser look at the figure questions, and a wider set of shapes that show rotation (only the flag, triangle and pentagon do).
- **T8. (deferred, see D17) Merge the two registries (`fam`, `bank.leaf`) into `LeafSpec` with per-leaf configuration** and a syllabus-key check for every registration (audit section 5).
- **T9. Done 2026-12-28**: `scripts/setup.sh` installs the dev requirements with the constraints file.
- **T10. Review Filipino content** (vocabulary, sawikain, 4 passages) with a Filipino speaker.

## Low
- **L1. Done 2026-12-28** (SQL moved into repositories, D17).
- **L2. Importer for Artifact progress backups** (decision D13) only if the owner has data to keep.
- **L3. Automated full 150-item mock run in a browser; screen-reader audit; macOS and Windows runs.**
- **L4. WordNet distractor quality** (loose distractors are documented, not fixed).

## Overhaul backlog (owner brief of 2026-12-27; see PROJECT_STATUS.md)
- **P1c. Write lessons for the remaining 449 leaves**, in the order listed in PROJECT_STATUS.md. A lesson is not complete without `check`/`expect` on numeric examples. A second person should review the `authored` lessons.
- **P2. Vocabulary etymology** (needs an offline dataset and a licence check first).
- **P3. Sentence-correction feedback** (rule, corrected sentence, second example, "why your answer is wrong").
- **P4. UI redesign and gamification.**
- **A1. Done 2026-12-28**: lesson prerequisites are loaded into `concept_prerequisites` at seed time (D17).
- **A2. Stable question ids** so edited questions keep their statistics (D16).
- **A4. Examination chooser, and scoped export** if a second examination is ever activated.

- **T11. General Information practice depth (found 2027-01-02 by `scripts/audit_leaves.py`).** 153 leaves have only 3 stored questions and 110 have none at difficulty 3, almost all in subject D; 26 generated leaves barely change with difficulty and 10 have low variety (8 to 36 distinct questions in 300 draws). Lessons now exist for every leaf, and their examples and exercises carry options and explanations, so they could seed more D questions. Done for D4 (`facts_d4.py`, 51 of 54 leaves) and D2 (`facts_d2.py`). Next: recheck the table facts against primary sources, reword clues that repeat the answer, and add rows for leaves that are still stored-only (D1 to D4 all have tables now, in `facts_d1.py` to `facts_d4.py`), and add rows for the thin D4 leaves (Natural resources, Renewable and nonrenewable resources). The lesson already shows these answers, so they work as memory checks rather than fresh practice.

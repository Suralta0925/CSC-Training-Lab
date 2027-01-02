# DEVELOPMENT LOG (learning overhaul)

Concise, chronological. Earlier history: [CHANGELOG.md](CHANGELOG.md).

## 2026-12-28
- Owner asked to fix all debt in TECH-DEBT.md, format the code and document the system design and its continuation. Order: tooling (D1, D4, D5, D13), format (D10), lint and type cleanup (D12), refactors (D6, D8, D11, D14), tests (D7, D3 tooling, D2 rehearsal), docs (D9).
- Problem: a line-level rename of a variable `l` left an undefined name in `scripts/audit_leaves.py`; caught by ruff F821. Problem: an import added above `from __future__` broke three files; ruff F404 caught it. Problem: `coverage` run from `backend/` found no files because the configured source path is relative to the repository root; the CI step now runs from the root.
- The new Practice page test exposed a real bug (the question-count field could not be edited normally); fixed.
- Rehearsal of the 0003 to 0004 upgrade on data made by the old code passed. It used synthetic data; the owner's real backup is still needed.
- Stored-question scan found 0 structural errors and 14 duplicate questions in the seed files (ignored by seeding). Whether the facts are right needs a person.
- Not done, on purpose: T8 (registries), splitting two 60 to 70 line functions, upgrading to vitest 4.

## 2026-12-27
- Owner brief received: re-prioritised to architecture readiness, concept help, etymology, grammar feedback, UI and gamification. Older tasks preserved in TODO.md and deferred to Phase 6.
- Phase 0 audit done (findings in PROJECT_STATUS.md). Key decision: treat the existing leaf as the concept, and add only an `examinations` table, a subject-to-examination link and a prerequisite table instead of a new content hierarchy.
- Phase 0.1 built (migration `0004`, `content_pack` service, examination-scoped catalog, mock layout in data). Problem: rebuilding `subjects` with `batch_alter_table` failed on SQLite foreign keys (`question_categories` points at it); solved with a plain `ALTER TABLE ADD COLUMN`, documented in D15. Problem: the CSC mock constants lived in `services/exam.py`; moved to examination settings. Verified by 22 new tests, the full suite and a live run.
- Phase 1 mechanism built: lesson JSON store, search, API, `?` panel, "Learn and search". Decision: lessons stay in versioned JSON files read-only at runtime (no DB table) because they are content, not student data, and search over a few hundred documents needs no index. Problem: the category heading got the help button inside the `<h1>`, which changed its accessible name and broke a test; the button moved beside the heading. Problem: two covered leaves share the name "Discounts"; the panel now shows the group (`Financial problems › Simple interest`). Content is the long part: 4 of an eventual ~470 lessons written.
- Lessons for B1 Fractions and Decimals written (8 lessons, 14 leaves). The first test version only checked that the recomputed number appeared as plain text, which could not match "3 2/5" against 17/5; it now parses printed answers (mixed numbers, fractions, decimals, percents) and compares exact values. Rounding examples are checked with half-up rounding because plain arithmetic cannot verify them.
- Architecture review: remote and local `main` matched (`e781508`). Probing a switched current examination exposed two crashes (progress overview, mistake review); fixed with a regression test. Docs corrected (stale commit reference and seed version in ARCHITECTURE.md, old test counts in STATUS.md). Recommendations A1 to A4 recorded in D16.

## 2026-12-31
- Owner re-prioritised: complete frontend redesign, UX first, before the other pending features (lessons for D, etymology, grammar feedback stay queued). Phase A done: app run and captured at 1280, 820 and 390 px; findings, journeys and plan in [UX-AUDIT.md](UX-AUDIT.md). 0 P0, 7 P1, 16 P2, 3 P3. Nothing in the UI changed yet. The `impeccable` launcher was not executable here, so its checklist was followed by hand.
- UX B1 and B2 done: readable session names; new five-destination shell with phone bottom bar, skip link and `/` search shortcut. Frontend 80 tests pass; backend 787. Known: Settings still scrolls sideways on phones, small controls on Practice, Progress and Past sessions (next steps).
- UX B3 done: new Home with a single next step, newcomer view, welcome-back copy, plain-language stats. Frontend 83 tests.
- UX B4 done: Practice setup with mode choices, settings summary and Adjust drawer.
- UX B5 done (partly): gentler verdict, answer first, other options folded, lesson link, optional reflection. Open: bottom action bar, answer formatting such as "260/7%".

## 2027-01-01
- UX B6 done: Learn area with skill states and Lesson/Practice actions; lesson panel suggestions; fixed stats regression from B3. Next: B7 Progress (plain labels, strengths and weaknesses, milestones, past sessions with discard of stale ones), then Phase C visual identity.
- UX B7 done (partly): Progress rewritten in plain language with strengths, next skills and milestones; Attempts renamed Past sessions; no discard action by design. Next: Phase C visual identity.
- UX Phase C1: visual identity (palette, display font, rail, next-step panel, topic trail). Fixed Settings horizontal scroll on phones. Added docs/DESIGN.md. Remaining in C: milestone/mastery marks, session-end moment, remaining pages polish, dark contrast measurement, Phase D browser pass.
- UX Phase D first pass: scripted browser verification (43 checks pass), guideline review fixes, friendlier server-down message.
- UX B5 finished: sticky question bar (Previous / Next / Mark for review) so the student does not scroll back up; percent answer options no longer show fractions like "260/7%". Next: Phase C leftovers (milestone marks, Practice/Notebook/Results/Settings polish).
- UX Phase C2: Results page now leads with a plain verdict ("You got 7 of 10" / "Perfect round"), a gentle message and one main next step (mistake notebook if anything was missed). Fixed result words and notebook badges breaking mid-word on phones; Practice mode cards fit one row on desktop. Remaining in C: Settings polish, dark-mode contrast measurement.
- UX Phase C3: measured text contrast on 7 pages in light and dark (every text run meets 4.5:1, or 3:1 for large text); Settings theme buttons now read "Match my device / Light / Dark". Phase C is done except optional polish; next: Phase D leftovers, then resume the paused content work.
- UX Phase D2: keyboard-only session run. Found that answering with Enter dropped focus to the top of the page (locked options were `disabled`); options now use `aria-disabled` so focus stays and the next Tab reaches Next. Timer now says "under 5 min" in words and announces it once for screen readers. Still open in D: real screen reader, Firefox/Safari, long Filipino text.
- D lessons started with D2 (RA 6713): 6 lessons, 38 leaves, 120 lessons in total. Source: statute text on lawphil.net; the Sec. 7 exception for the one-year rule is stated as "generally". Not yet owner-reviewed. Next: D1 Constitution (77 leaves).
- D1 part A lessons: 8 lessons, 35 leaves (Articles I, II, VI, VII, VIII, IX, XI as asked by the leaves). 128 lessons, 327 of 473 leaves. Remaining D1: Bill of Rights (16), other articles (15), government structure (11).
- D1 part B lessons: 11 lessons, 42 leaves. D1 and D2 complete (115 General Information leaves). 139 lessons, 369 of 473 leaves. Caveats: the Constitution still names "Muslim Mindanao" (the region is now BARMM by RA 11054); barangay term rules have changed by law, so the lesson only gives the Constitution's 3-year/3-term rule for local officials and says to check the latest law. Next: D3 (50 leaves), D4 (54 leaves).
- D3 lessons: 14 lessons, 50 leaves. 153 lessons, 419 of 473 leaves. Sources: UN UDHR page; UMN Human Rights Library list of Philippine laws; Wikipedia pages for RA 11054, RA 11479 and RA 8371 (secondary sources; the other statute years and numbers come from my own knowledge and are not yet checked against the texts). Only D4 (54 leaves) remained at that point.

- D4 lessons: 14 lessons, 54 leaves. 167 lessons, 473 of 473 leaves. RA 9003, RA 10121 and RA 9729 facts checked on lawphil.net (summaries); RA 8749, 9275, 6969, 9147, 11038, PD 1586, PAGASA wind signals and rainfall warning thresholds are from my own knowledge and unverified. Owner review still needed.

- Phase 3 (part): corrected-sentence line in A2/A3 feedback (`extra.corrected`, excluded from `content_hash` via `FEEDBACK_ONLY`). Tests: backend 895 passed, frontend 94 passed. Remaining for Phase 3: the same line for the other A2/A3 builders, a rule name, and a second example.

- Phase 3 (part 2): `GrammarGenerator` adds the corrected sentence to every A3 item whose right option is a whole sentence. Backend 896 passed. Remaining for Phase 3: A2 articles/transitions, a rule name, a second example.

- Phase 3 (part 3): A2 transition items show the completed sentence. Backend 897 passed. Left: A2 articles, rule name, second example.

- Phase 2 licence check: wrote `docs/ETYMOLOGY-SOURCE.md`. Wiktionary-derived data is CC BY-SA (share-alike, credit needed); wiktextract software is MIT; kaikki data licence not confirmed; Etymonline not usable. Nothing downloaded.

- Phase 5 audit: `scripts/audit_leaves.py` reproduces `docs/LEAF-INVENTORY.md` with no diff (473 leaves, all seeded, no orphan seed questions, file and database counts match). Main gap recorded as TODO T11 (thin D question pools).

- T11 pilot: `generators/general` (FactGenerator; TermPool and ClassPool tables in `facts_d4.py`). 51 of 54 D4 leaves generate 8 to 298 distinct questions each (was 3 stored). Low-variety D4 leaves: Natural resources (8) and Renewable and nonrenewable resources (16); they need more rows. Tests: `test_general_facts.py` (6). Backend 903 passed. `audit_leaves.py` now registers the general generators; inventory regenerated.

- T11: D2 fact tables (`facts_d2.py`, 5 term pools). Backend 903 passed. Dropped one row whose answer overlapped another option ("Within 30 days after assuming office" next to "30 days"). Not covered by facts: the D2 prohibited-financial-transactions leaf and a few others (curated only). Filing deadline date left out on purpose: the SALN deadline in the statute text and in later CSC and Ombudsman rules differ, so it needs checking first.

- T11: D1 fact tables (`facts_d1.py`, 6 term pools). Constitution figures (terms, ages, vote thresholds, Article III section numbers) are from my own knowledge of the 1987 text and not yet rechecked against it; please verify before relying on them. Some clues still repeat the answer's own words (for example water conservation), which makes a few questions easy.

- T11: D3 fact tables (`facts_d3.py`, 3 pools). Treaty years and Philippine law numbers are from my own knowledge (the lesson sources were secondary for several) and are not rechecked against the texts. Backend 903 passed.

- Etymology Phase 1 on branch `feat/etymology-phase1`: reveal-gating of `extra` (audit: stimulus keys figs, cols, table, chart stay; steps, corrected, ref are feedback-only; `ref` is a curated citation the UI never shows), migration 0005, models, repository, service, tests. Not merged to main pending owner review.

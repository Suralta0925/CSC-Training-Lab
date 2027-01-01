# UX audit and redesign plan

Date: 2026-12-31. Status: Phase A (audit and plan). Nothing in this document has been implemented yet.
Method: the built app was run locally and every route was captured at 1280, 820 and 390 px wide (Chromium), plus the practice session, the concept panel and an empty search. The source of the shell, dashboard, session and CSS was read. The `impeccable` launcher was not executable in this environment, so the audit follows its checklist by hand. There is no PRODUCT.md or DESIGN.md yet; Phase B creates them.

## 1. Who this is for

Students preparing for the Professional exam on 14 March 2027, 73 days from this audit. Many have weak foundations, cannot pay for a review center, study in short sessions, and use cheap laptops or phones. They are not familiar with dashboards. They need to know the next thing to do, and they must never feel punished for a bad day.

Design rule for every decision below: the screen answers "what do I do now, and why will it help me?" before it shows anything else.

## 2. What works and must be kept

- Everything is offline: fonts (Inter, Source Serif 4) are bundled, with no remote calls. Keep this.
- Free choice of any topic, no locked content. This is a strength for weak students; keep it, but add a suggested path so freedom does not become paralysis.
- Concept help has an offline search with a clear "nothing found" message.
- Light and dark themes exist behind tokens; `:focus-visible` and `prefers-reduced-motion` are present.
- Instant per-question explanation with a reason for every wrong option, and a reflection note, already exist.
- Session screen is calm: one question, large option rows, a question grid, "Leave and continue later".
- No horizontal scroll on any page except Settings on a phone (see F9).

## 3. Findings

Severity: P0 blocks a task, P1 major, P2 minor, P3 polish.

### Navigation and orientation
- **F1 (P1) Seven equal links plus "Learn and search".** Dashboard, Subjects, Practice, Notebook, Progress, Attempts and Settings carry the same weight. A new student cannot tell which one starts learning. "Practice" and "Subjects" both start practice. "Attempts" and "Progress" both show past work. "Notebook" does not say it holds mistakes.
- **F2 (P1) On a phone the sidebar becomes a six-row header** that takes about 200 px, a quarter of the screen, on every page, including during an exam question. It pushes the question below the fold.
- **F3 (P2) No breadcrumb or back action** on Subject, Category and Session pages. Students rely on the browser back button.
- **F4 (P2) The active page is shown only by colour** in the sidebar (`.on`); there is no `aria-current` style beyond what NavLink adds, and no location text on the page.

### Workflows and clicks
- **F5 (P1) Concept help is absent where it is needed.** The `?` appears only on Subjects and Category pages. During a question and after a wrong answer there is no way to open the lesson for that concept. This is the biggest missed learning moment.
- **F6 (P1) Practice setup asks too much.** Five modes as pills, then question count, difficulty and timer fields before "Start". A student with weak foundations should start in one tap with sensible defaults; the options should be behind "Adjust".
- **F7 (P2) "Resume" is hard to trust.** It says "Unfinished: Topic" and the Recent attempts list shows five rows all named "Topic" with "In progress". The label is empty or generic for sessions that started from the dashboard or practice page (data `unfinished.label`, `analytics.py`). It is also unclear whether Resume is one session or several. Stale unfinished sessions (some from 26 December) are never cleaned up or offered for discard.
- **F8 (P2) Search is hidden** behind "Learn and search" in the sidebar and opens a full-height panel. The panel is empty until a query is typed; it does not suggest popular or weak concepts.

### Information hierarchy and overwhelm
- **F9 (P1) The dashboard opens with six zero-valued statistics**, then Continue, then Start, then four subject cards. A new student sees a wall of zeros, with "Questions answered 0", "Day study streak 0" and "Topics mastered 0" read as failure. The most important element, the next action, sits fourth.
- **F10 (P2) Streak is shown as a bare number.** Today a zero reads as a broken streak. The brief says not to punish missed days.
- **F11 (P2) Everything is a bordered card.** Subject cards, stats, weakest, recent, attempts, and the question itself all share one white box style, so nothing has priority.
- **F12 (P2) Subject page counts are jargon:** "6 topics · 81 categories", "0 of 81 categories tried". Students think in lessons and skills, not categories.
- **F13 (P3) The motto is shown as small grey text** on the dashboard; it is useful as tone but is not connected to any action.

### Learning progress and motivation
- **F14 (P1) Progress has no meaning yet.** Bars show "answered" and accuracy but not mastery or "what changed since last time". There is no path, no milestones and no plain-language statement such as "you are strong at fractions, weak at syllogisms".
- **F15 (P2) Mastery states are not visible during practice.** The student does not see that a concept is "learning", "getting better" or "mastered" until the Progress page.
- **F16 (P2) No achievements or celebration** on finishing a session beyond the results page.

### Feedback and states
- **F17 (P1) Immediate feedback exists but is hard to use (verified in the browser).** After one pick the options turn "Your answer" / "Correct" and a full explanation opens below them. On a phone that explanation starts below the fold, after the Previous/Next row, so the student has to scroll to learn why. The other options are greyed to low contrast, the "Concept" line has no link to the lesson, and the mistake-type dropdown and reflection box appear at once, which is heavy for someone who just got a question wrong. A computed answer is shown as "260/7%" where a student expects "37.1%".
- **F18 (P2) No saved-state confirmation** during a session besides the sidebar footer "Saved on this computer", which is hidden on mobile pages after scroll.
- **F19 (P2) Loading and error states are plain text** ("Loading…", red box with "Try again"). There is no offline or "server not running" message that tells the student what to do.

### Accessibility
- **F20 (P2) Touch targets under 32 px:** two on Practice, two on Settings, six on Attempts (checked at all three sizes). The question-grid buttons are about 40 px; options are 44 to 66 px.
- **F21 (P2) Settings overflows horizontally at 390 px** (a control or table wider than the viewport).
- **F22 (P2) Navigation links use inline styles** in `Shell.tsx`, which bypass the stylesheet (focus, hover, high-contrast).
- **F23 (P2) Hierarchy of headings and landmarks needs checking:** the shell has a `<nav>` and `<main>` but no skip link; the lesson panel needs a verified focus trap and focus return.
- **F24 (P3) Contrast must be measured**, not assumed. `--muted` on `--bg` and small 12 px labels are the likely weak spots.

### Language
- **F25 (P2) Labels are administrative:** "Attempts", "Topics started", "Topics mastered", "Overall accuracy", "Mistakes due for review". Plain alternatives: "Past sessions", "Skills you've tried", "Skills you've mastered", "Correct so far", "Mistakes to revisit".
- **F26 (P3) "Mock exam (150 items, 3h 10m)"** is accurate but frightening for a beginner. Offer it later in the path, with a short mini-mock first.

Counts: P0 0, P1 7 (F1, F2, F5, F6, F9, F14, F17), P2 16, P3 3. No P0, because every task can currently be completed.

## 4. User journeys and what to change

| Journey | Today | Proposed |
|---|---|---|
| First launch | Dashboard with zeros, no explanation | A short "Start here" screen: what the lab is, a 3-question warm-up, then a suggested first lesson. Dashboard shows one big "Start your first lesson" action until there is data. Skippable, never repeated. |
| Return to unfinished work | Small "Resume" button in 2nd row, label "Topic" | Top of dashboard: "Continue: {real topic name}, question 4 of 10". One tap. Old stale sessions can be discarded from Past sessions. |
| Choose subject and topic | Subjects → Subject → Category, or Practice → mode → subject → topic | One "Learn" area: subject → skill list grouped by topic, each skill row shows state (new / learning / strong) and two actions: **Lesson** and **Practice**. A "Suggested next" row on top. |
| Find a concept | "Learn and search" in the sidebar | A persistent search field in the header (`/` focuses it). Results show skill, subject and state; Enter opens the lesson. Empty field shows "Weak skills" and "Recently studied". |
| Answer practice | Pick option; explanation opens below | Keep instant feedback, but put a short verdict and "Why" first and scroll it into view; add "Open the lesson for this skill"; fold the mistake-type and reflection fields behind "Add a note"; keep delayed answers in timed and mock modes. A progress bar replaces counting text. |
| Explanations after mistakes | Only on the results page | Immediately, in plain words: your answer, the correct answer, why each wrong option fails (already in the data), and a button to the lesson. Wrong answers go to the Notebook automatically, with a message saying so. |
| Review weak concepts | Notebook page and "Review mistakes" pill | "Review" is a primary destination: shows "N mistakes to revisit" and starts a 5-question set of the weakest skills with the lesson one tap away. |
| Track progress and achievements | Progress page with bars | Home shows a learning path with mastery states per subject and a few meaningful milestones (first lesson, first mastered skill, a mistake corrected, 7 study days in any order). XP, if any, is small and secondary and never gates content. |
| Missed days | Streak number resets silently | No broken-streak message. Use "study days this week" (cumulative, never resets) and a welcome-back line. |

## 5. Proposed information architecture

Five destinations instead of seven, named by intent:

1. **Home**: one next action, resume, today's plan, a small path summary.
2. **Learn**: subjects, skills, lessons, search.
3. **Practice**: quick start, review mistakes, mini-mock, full mock.
4. **Progress**: strengths and weaknesses, milestones, past sessions (Attempts moves here).
5. **Settings**: theme, text size, backup and restore, reset.

The Notebook becomes "Review" inside Practice. Desktop uses a slim left rail. Phones use a bottom bar with the same five items; it hides while a timed question set is running, replaced by a minimal "Leave and continue later" and the progress bar. Search lives in the top bar on both.

During a session, the layout is a focused workspace: question, options, a collapsed "Need help?" drawer (lesson snippet, formula), and the check/next bar fixed to the bottom on phones.

## 6. Visual direction (for Phase C, after the UX is approved)

Not a SaaS dashboard. A mature study-game feel, closer to a well-made field notebook than to a console: a learning path drawn as a trail with skills as waypoints, mastery shown as a physical fill (ink filling a shape) rather than a bar, restrained rewards (a short stamp animation when a skill is mastered). No remote assets: Inter and Source Serif 4 remain bundled unless a better offline-licensed pair is added with its licence documented in `LICENSES.md`. Layouts differ by role: the path is a map, the session is a clean page, lessons are a reading column, progress is a table with sparkbars. Cards only where an item is a separate object (a skill, a milestone).

Tone rules: encouraging, specific, never scolding ("3 skills to revisit", not "You failed 3"); every empty state says what to do.

## 7. Delivery plan (small, verifiable steps)

| Step | Change | Verify |
|---|---|---|
| B1 | **Done 2026-12-31:** sessions are named after the category, topic or subject practised (server default; student labels win). Old rows already saved as "Topic" keep that name; the discard action for stale sessions comes with the Past sessions page in B7 | `test_session_labels_name_what_is_practised`, full suite 787 passed |
| B2 | **Done 2026-12-31:** five destinations (Home, Learn, Practice, Progress, Settings), rail on desktop, bottom bar and slim top bar on phones (bottom bar hidden during a session), skip link, always-visible "Search lessons" with `/` shortcut, no inline styles, 44 px minimum targets in the nav. Notebook and Past sessions are reached from Practice and Progress and highlight their parent. | 6 new Shell tests, 80 frontend tests pass, lint and tsc clean, screenshots at 3 widths, keyboard tab order checked |
| B3 | **Done 2026-12-31:** Home shows one "Your next step" (unfinished session, else mistakes to revisit, else a first 10-question practice for a new student, else the weakest skill, else mixed practice). New students see three plain steps instead of zero statistics. Statistics use plain words; "Days in a row" appears only at 2 or more and never as a zero. After 3 or more days away the page says "Welcome back. No need to catch up." Subjects are a list with progress bars, not cards. | 12 Dashboard tests (3 new), 83 frontend tests pass, lint and tsc clean, new and returning screenshots at 1280 and 390 px |
| B4 | **Done 2026-12-31:** Practice shows the five modes as choices with a one-line description, a summary of the settings ("10 questions · any difficulty · no timer (change)") and a large Start button. Question count, difficulty and timer sit behind the summary. On phones only the chosen mode shows its description so Start stays on the first screen. Mock exam explains it is a full-length rehearsal. | 7 existing Practice tests pass unchanged, 83 frontend tests, lint, tsc, build, screenshots at 1280 and 390 px |
| B5 | **Done 2026-12-31 (partly):** after an answer the page leads with "Correct. Well done." or "Not quite. That is how we learn." and "The answer is D: …", then only the correct option and your choice with their reasons; the other options are under "Why the other options do not fit". "Open the lesson for this skill" opens the concept panel. The mistake type and reflection fields are folded under "Add a note about this mistake (optional)". Locked options keep full contrast. The explanation scrolls into view after an answer (smooth only if reduced motion is off). Previous / Next / Mark for review now sit in a sticky bar at the bottom of the page (Next is the main button), so no scrolling back up after reading an explanation; checked at 390 and 1280 px. Percent options such as "260/7%" were wrong distractors shown as fractions; they now read like "37.14%" (`pct` helper; generators in `arithmetic.py` and `word_problems.py`). **Not done:** a full keyboard-only session run. | 86 frontend tests, 788 backend tests (1 new), lint, tsc, ruff, mypy, build, browser check |
| B6 | **Done 2026-01-01:** "Subjects" is now "Learn", a list with topics, skills, lessons available and skills tried. On a subject page the first topic is open, each skill shows its state ("New" or Developing and so on) with **Lesson** and **Practice** buttons (or "Lesson soon"), jargon such as "stored questions" and "generated" is gone, and the filter says "Find a skill" with a clear no-match message. The lesson panel, when nothing is typed, suggests skills that need work and recently practiced ones; its search error now says what to check; the `?` button has a 44 px touch area. Fixed a styling regression from B3 on the Progress, Results and Category stat blocks. | 85 frontend tests (2 new), lint, tsc, build, phone screenshots of Learn, subject, panel and Progress |
| B7 | **Done 2026-01-01 (partly):** Progress opens with one plain sentence (how many answered, how many right, where you are strongest, what to practice next), then plain-language statistics, Strengths and "Worth practicing next", and six Milestones that are computed from real data (first question, 10 and 50 answered, 5 skills tried, 3 study days, first skill mastered). No XP, and "Days in a row" is hidden until 2. A student with no answers sees "Nothing to show yet" with a Start practice button. "Attempts" is now "Past sessions". **Decision:** no "discard session" action. Deleting a session would delete its answers while progress totals keep counting them. Unfinished sessions can be resumed and then finished. | 86 frontend tests (3 new), lint, tsc, build, phone screenshot |
| C1 | **Done 2027-01-01 (first pass):** new palette, Bricolage Grotesque display font (bundled), dark rail with marigold active item, bold spruce next-step panel, topic trail on Home, "Correct" stamp, selection colour, wrapping of long names (fixes the Settings sideways scroll), 40 px small buttons. Documented in [DESIGN.md](DESIGN.md). | 86 tests, lint, tsc, build, contrast measured in light mode, screenshots at 1280 and 390 px, light and dark |
| C2 to C3 | Design tokens, typography, path map, motion with reduced-motion alternatives | contrast measured, screenshots |
| D | **Done 2027-01-01 (first pass):** scripted browser run at 1280, 820 and 390 px over 9 routes: no horizontal scroll, no console errors, controls at least 40 px (the `?` help button is 26 px drawn with a 44 px hit area), skip link moves focus to main, focus ring visible, search opens from the keyboard and with `/`, Escape closes it and returns focus, empty and blank searches handled, API-down shows a recovery message, navigation still works offline (43 checks, 0 failures). `web-design-guidelines` review applied: theme-color, touch-action, overscroll containment, hover states, placeholder ellipses, autocomplete off on search, translate="no" on the brand, content-visibility on long lists. Not covered: real screen reader, Firefox and Safari, long Filipino content, keyboard-only session run, exam timer states. | `/tmp` Playwright script, 86 frontend tests |

Constraints kept: React, TypeScript, Vite, FastAPI, SQLite; offline; no new runtime dependencies; backend changes only where F7 or Check feedback needs data that the API does not already return (to be confirmed in B1 and B5, not assumed).

## 8. Open questions for the owner

These do not block Phase B; defaults are shown.
1. Keep instant feedback in practice and delayed answers in timed and mock modes (default yes).
2. Show XP at all? Default: no XP at first; mastery states and milestones only. XP can be added later if you want it.
3. Keep Notebook as a name? Default: rename to "Review".

## 9. Verification limits of this audit

Contrast ratios, screen-reader behavior, focus trapping in the lesson panel and the exact cause of the Settings overflow were not measured yet; they are first tasks in B2 and Phase D. Findings F20 to F24 are marked from observation and should be confirmed with tests when fixed.

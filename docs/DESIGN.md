# Design system

Status 2027-01-01. Written after the UX work in [UX-AUDIT.md](UX-AUDIT.md); the tokens live at the top of `frontend/src/style.css`.

## Idea

A field notebook crossed with a trail map, for a student who is working toward one date. Calm paper-green surfaces, one deep spruce panel for the single most important thing on a screen, and a marigold that is reserved for "you are here" and "do this next". Progress is drawn as a trail: one segment per topic, filled by the share of its skills tried. There is no XP and no streak pressure; milestones are computed from real answers.

## Tokens

| Role | Light | Dark |
|---|---|---|
| Page `--bg` | #eef2ee | #0c1614 |
| Surface `--card` | #fafcfa | #132421 |
| Ink `--fg` | #14211f | #e3eeea |
| Quiet text `--muted` | #4d5f5b | #9bb0aa |
| Spruce `--accent` (main actions, next-step panel) | #0d5a53 | #72d3c3 |
| Marigold `--reward` (active page, primary action on the panel) | #e3a418 | #f0b93a |
| Rail `--rail` | #0e2926 | #08110f |
| Right `--good` / wrong `--bad` | #1b6a42 / #a3322b | #7fd7a6 / #f2a099 |

Measured contrast in light mode: ink on page 14.7:1, quiet text on page 6.0:1, white on spruce 8.1:1, ink on marigold 8.3:1, rail text 11.9:1, right and wrong colours 5.8 and 6.1:1. Dark mode was checked by eye only.

## Type

- Display: Bricolage Grotesque 600 and 700 for headings, big numbers and the brand.
- Reading: Source Serif 4 for question stems and lessons.
- Interface: Inter 400 and 600.
All three are bundled with the app (`@fontsource`, SIL OFL, see [LICENSES.md](LICENSES.md)); nothing loads from the network.

## Layout rules

- Left rail on desktop; five-item bottom bar on phones, hidden during a session.
- Each page has one dominant block. Home: the next step. Session: the question. Lists are rules between rows, not boxes.
- Boxes (`.card`) only for separate objects: a question, a feedback panel, a settings group.
- Targets are at least 40 px (44 px in navigation); focus is a 3 px spruce outline.

## Motion

One authored moment: the "Correct" verdict stamps in (scale and slight turn, 420 ms). It answers an action and is switched off by `prefers-reduced-motion`. The explanation scrolls into view after an answer, smoothly unless reduced motion is on.

## Not done yet

Illustration or badges for milestones, a mastery mark per skill, session-end celebration, a dark-mode contrast measurement.

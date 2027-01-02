# Etymology source decision (Phase 2)

Date: 2027-01-02. Status: proposal, nothing downloaded or bundled yet.

Design and schema: [ETYMOLOGY-DESIGN.md](ETYMOLOGY-DESIGN.md).

## Need
Short, offline word-origin notes (root, prefix, suffix, language of origin) for vocabulary questions and lessons. The app has no runtime network calls, so the data must ship with the app or be installed locally by the owner.

## Options
| Source | Licence | Verdict |
| --- | --- | --- |
| Wiktionary text, or extracts built from it (wiktextract, kaikki.org) | Wiktionary text is CC BY-SA. The wiktextract software is MIT (confirmed on its GitHub page). The licence of the kaikki.org data files was **not** stated on the pages I read. | Best fit. Usable if we credit Wiktionary and keep the extracted data under CC BY-SA. |
| Etymonline | Proprietary website; no open licence known to me. | Do not copy. |
| WordNet (already installed) | Has no etymology. | Not a source. |
| Hand-written notes by the owner | Owner's own work. | Always allowed; good for the few hundred words the exam really uses. |

## Proposal
1. Keep the data out of the code licence. Store it as one separate file, for example `backend/app/resources/etymology/etymology.jsonl`, with its own `LICENSE-DATA.md` (CC BY-SA, credit to Wiktionary and its editors, link to each source entry).
2. Ship only entries for words that appear in our vocabulary banks and lessons, not the whole dump. Small file, clear provenance.
3. Each record: `word`, `origin_language`, `parts` (prefix, root, suffix), `note` (one or two sentences, our own wording), `source_url`.
4. A test checks that every record has a source URL and that the file stays under a size limit.
5. Show the credit on the word's help panel and in the README.

## Before building
- Confirm the kaikki.org data licence on its own page (I could not read it here).
- The build shell cannot reach kaikki.org (network allowlist), so the owner would download the extract locally, or we write the notes by hand.
- Ask the owner: accept CC BY-SA for the etymology data file, or stay with hand-written notes only?

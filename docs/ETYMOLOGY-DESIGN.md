# Word-origin notes: design (Phase 1)

Status 2027-01-02: schema, models, install and lookup services and tests exist. No content and no user interface yet (Phases 2 and 3). Source options and licences: [ETYMOLOGY-SOURCE.md](ETYMOLOGY-SOURCE.md).

## Decisions
- **SQLite, not a Trie.** Lookup is by exact normalized word, so a unique B-tree index on (`lemma_norm`, `pos`, `sense_key`) is enough. A Trie would only matter for prefix search or autocomplete.
- **Key.** `services.etymology.normalize`: NFKD without accents, lower case, letters, digits, apostrophes and hyphens only. "Naïve" and "naive" share a key. `pos` is empty by default because the WordNet pool's part-of-speech tags are unreliable (for example "ephemeral" is filed as a noun).
- **Several senses, no later migration.** `pos` and `sense_key` default to an empty string. A word with one origin needs neither. A second origin is another row with a `sense_key` (and `sense_gloss`). A lookup that cannot tell which sense is meant returns nothing instead of guessing.
- **Reference is not verification.** `source_id` and `source_ref` say where a claim comes from. `verification_status` says whether a person checked it. A CHECK constraint lets a row be `verified` only if it has a source, a source reference, `verified_by`, `verified_at`, a `verification_method` and a `verification_note` saying what was compared. The installer adds two more rules: the note must be at least 20 characters, and a source of kind `authored` (our own writing) can never verify an entry.
- **Statuses.** `unverified` (written, not checked), `verified` (checked), `disputed` (sources disagree; the note says what is disputed). The interface must show a caution badge for every status except `verified`.
- **Install, never delete.** `install()` validates the whole pack first (nothing is written if it is invalid), adds new rows, updates unverified rows (revision + 1), leaves verified rows alone and deletes nothing. Running it twice changes nothing.
- **Wiktionary later.** A Wiktionary pack is a separate pack with its own source row (`kind` `wiktionary`, licence `CC BY-SA 4.0`, and an `attribution_text` that the validator requires). The interface shows the credit from the source row, so the credit travels with every entry.

## Pack format (version 1)
```json
{"version": 1,
 "sources": [{"key": "...", "name": "...", "kind": "authored|reference|wiktionary|owner", "license": "", "attribution_text": "", "url": ""}],
 "entries": [{"lemma": "...", "pos": "", "sense_key": "", "sense_gloss": "", "origin_language": "Latin",
              "root_word": "", "root_meaning": "", "development": "", "status": "unverified",
              "source": "<source key>", "source_ref": "",
              "verification": {"method": "owner_review|reference_checked|two_references", "by": "", "at": "YYYY-MM-DD", "note": ""}}]}
```

## Not built yet
Phase 2: send the stem word and the answer word with each synonym or antonym question, look them up when the answer is revealed, and show a "Word origin" block with a badge. Phase 3: a small, carefully chosen set of entries, a review checklist, and any upgrade to `verified`.

# Third-party licences

The project's own code and hand-written questions are the author's. The components below keep their own licences.
This is a summary, not legal advice; check each project for the full text.

| Component | Used for | Licence |
|---|---|---|
| Princeton WordNet 3.0 | Word meanings, synonyms, antonyms (installed locally by NLTK) | WordNet 3.0 licence (permissive; keep the Princeton copyright notice) |
| NLTK | Reads the WordNet files | Apache-2.0 |
| wordfreq | Word frequency, used to tier difficulty | Code Apache-2.0; its data is CC BY-SA 4.0 (attribution and share-alike apply to the data) |
| FastAPI, Starlette, Pydantic | API | MIT |
| SQLAlchemy, Alembic | Database | MIT |
| uvicorn | Server | BSD-3-Clause |
| React, React DOM, React Router | Frontend | MIT |
| Vite, Vitest, Testing Library | Build and tests | MIT |
| 1987 Constitution of the Philippines | Facts behind the D1 questions (text not copied; questions are original) | Public document of the Philippine government |
| Inter (via @fontsource) | UI font, bundled so the app works offline | SIL Open Font License 1.1 |
| Bricolage Grotesque (via @fontsource) | Display font for headings and numbers, bundled | SIL Open Font License 1.1 |
| Source Serif 4 (via @fontsource) | Headings font, bundled | SIL Open Font License 1.1 |

WordNet notice: WordNet Copyright 2006 by Princeton University. All rights reserved.
WordNet is a registered trademark of Princeton University and is not endorsed by it.

Nothing is sent anywhere at runtime. The WordNet corpus is downloaded once during setup.

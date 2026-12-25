# CSC Training Lab

A local-first, offline-first reviewer for the Philippine Civil Service Examination (Professional Level).
Practice by subject or topic, take timed 150-item mock exams, review your mistakes, and track progress.
Everything runs on your own computer. There is no login, no cloud and no paid service, and the app makes
no network calls while running.

- **Subjects:** Verbal, Numerical, Analytical, General Information (4 subjects, 19 topics, 473 categories)
- **Practice:** mixed, one subject, one topic, mistake review, optional timer
- **Mock exam:** 150 items, 190 minutes, server-side deadline, answers shown after submit
- **Learning from mistakes:** mistake notebook, error categories, written reflections, spaced review (1, 3, 7, 16, 35 days)
- **Your data:** one SQLite file in `data/`, with backup and restore

## Requirements

Python 3.11 or newer, Node.js 18 or newer with pnpm (setup enables it through Corepack if it is missing), and internet for the one-time setup only.
Developed on Kali Linux; any Linux or macOS shell with these tools works.

## Setup (from a clean clone)

```bash
git clone git@github.com:Suralta0925/CSC-Training-Lab.git
cd CSC-Training-Lab
scripts/setup.sh
```

Setup creates `.venv`, installs the Python packages, downloads the WordNet corpus once, installs and
builds the frontend, and creates the database. If the output says `WordNet corpus: DOWNLOAD FAILED`,
run `.venv/bin/python -m nltk.downloader wordnet` once with internet. The app still works without
WordNet, but the machine-generated vocabulary questions are then skipped and Settings shows the status.

## Run and stop

```bash
scripts/run.sh      # http://127.0.0.1:8000  (set CSC_PORT to change the port)
scripts/stop.sh
```

Open the address in a browser. Logs are in `data/app.log`.

## Back up and restore

```bash
scripts/backup.sh                       # creates data/backups/csc_<date>_manual.db
scripts/stop.sh
scripts/backup.sh restore csc_<date>_manual.db   # takes a safety copy of the current data first
```

Backups can also be made and listed from Settings. A backup is taken automatically before any
database migration that touches existing data.

## Updating

See [docs/UPDATING.md](docs/UPDATING.md). Short version: `git pull`, then `scripts/setup.sh`. Your
database, history, answers and settings are never deleted by an update.

## Development

```bash
. .venv/bin/activate
(cd backend && pytest)                         # backend tests
(cd frontend && pnpm test && pnpm build)     # frontend tests, type check and production build
(cd frontend && pnpm dev)                   # dev server on :5173, proxies /api to :8000
(cd backend && uvicorn app.main:app --reload)  # API on :8000
```

Layout: `backend/app` (api, services, repositories, models, schemas, generators, validators, resources),
`frontend/src` (components, hooks, pages, services), `data/` (your database and backups, not committed),
`scripts/`, `docs/`, `reference/artifact` (the original Artifact source, kept as the parity reference).

## Where questions come from

- **Curated bank** (about 1,000 hand-written and concept-based questions) and **legacy generated pool**
  (about 2,400 questions exported from the original Artifact) are loaded into the database on first start.
- **Python generators** create fresh questions every time for 209 of the 473 categories: all of Verbal (grammar and
  vocabulary from rules and tables, Synonyms, Antonyms and Context clues from WordNet, paragraph and reading items from
  written passages), 79 Numerical categories, and 49 Analytical categories (logic, data interpretation, patterns). Each
  generated question is validated (one correct answer, no duplicate options) and stored as a snapshot inside the session,
  so reviews always show exactly what you saw.
- WordNet questions are machine-generated and can occasionally be loose; the tip on each says so.
- Categories without a generator yet are served from the curated and legacy pools. See
  [docs/STATUS.md](docs/STATUS.md) for the exact list.

## Licences

See [docs/LICENSES.md](docs/LICENSES.md).

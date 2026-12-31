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
Developed on Kali Linux; any Linux or macOS shell with these tools works. For Android see [Android (Termux)](#android-termux).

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
scripts/run.sh            # the app (API and built UI): http://127.0.0.1:8000
scripts/run.sh backend    # the same server, without building the UI first
scripts/run.sh frontend   # Vite dev server: http://127.0.0.1:5173 (needs the backend for /api)
scripts/run.sh all        # backend and dev server
scripts/status.sh         # what is running
scripts/stop.sh           # stop both, or: scripts/stop.sh backend|frontend
```

To use the app you only need `scripts/run.sh`; the dev server is for working on the UI. Running a start
command twice does not create a second copy. `CSC_PORT` and `CSC_WEB_PORT` change the ports, and
`CSC_START_TIMEOUT` (seconds, default 180) the start-up wait. Logs are in `data/app.log` and `data/web.log`.

## Android (Termux)

Meant for Android on ARM64 (`aarch64`) with Termux from F-Droid or GitHub. See "Limits" for what has not been tried on a device.

### Install and run

```bash
pkg update
pkg install git python python-pip python-ensurepip-wheels nodejs-lts npm clang ruff
cd ~
git clone https://github.com/Suralta0925/CSC-Training-Lab.git
cd CSC-Training-Lab
scripts/setup.sh
scripts/run.sh            # then open http://127.0.0.1:8000 in the phone's browser
scripts/stop.sh
```

If you already have the `nodejs` package, keep it and leave `nodejs-lts` out. Keep the project under `$HOME`;
shared storage (`/sdcard`, `~/storage`) does not work. If a script cannot be executed, run it as `bash scripts/setup.sh`.

### What setup does differently

| | Desktop | Termux |
|---|---|---|
| `pydantic_core` | wheel from PyPI | prebuilt wheel from the [Termux User Repository](https://github.com/termux-user-repository/pypi), checked by SHA-256 |
| `pydantic` | 2.14.4 | 2.12.5 on Python 3.13 (no 2.50.5 core wheel for it), 2.14.4 on 3.14 |
| `regex`, `msgpack` | wheels | compiled with `clang` (a few minutes) |
| Ruff | pip | `pkg install ruff` (its version follows Termux, not `constraints.txt`) |
| mypy | pip | not installed (see below) |
| pnpm | your pnpm or Corepack | the version in `frontend/package.json`, installed into `.tools/` |

Nothing is installed or upgraded in Termux's global Python. Setup does not run `pkg` for you.

mypy is only needed for type checking, and CI runs it. To get it on the phone:
`pkg install rust binutils`, then `.venv/bin/pip install mypy==2.5.0 -c backend/constraints.txt`. This compiles for a long time.

### Limits

- Checked on desktop Linux only, including the Android dependency resolution. A full run on a phone is still to be done.
- Android may kill background processes (battery optimisation, and the "phantom process" limit on Android 12+).
  Run `termux-wake-lock` while using the app, set Termux's battery use to unrestricted, and check `scripts/status.sh`.
- Prebuilt `pydantic_core` covers Python 3.13 and 3.14 on `aarch64`. Anything else compiles it: `pkg install rust binutils`.
- The developer scripts in `scripts/rehearsal/` contain fixed `/tmp` paths and do not run on Termux as they are.

### Troubleshooting

- **`.venv is broken or was made with another Python version`**: Termux upgraded Python (for example 3.13 to 3.14).
  `rm -rf .venv && scripts/setup.sh`. Your data in `data/` is not affected.
- **pip starts building `pydantic_core` or `ruff` from source**: you ran pip yourself on an old checkout, or without
  `-c backend/constraints.txt`. Stop it with Ctrl-C and use `scripts/setup.sh`.
- **The `pydantic_core` download fails**: check that github.com is reachable, then run setup again.
- **`regex` or `msgpack` fails to compile**: `pkg install clang python`, then run setup again.
- **`port ... is already in use`**: run `scripts/stop.sh`, or choose another port with `CSC_PORT=8001 scripts/run.sh`.
- **The app stops by itself**: see the background-process limit above; start it again with `scripts/run.sh`.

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

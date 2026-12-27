#!/usr/bin/env bash
# One-time setup. Needs internet only for this step (pip, pnpm packages and the WordNet corpus).
set -euo pipefail
cd "$(dirname "$0")/.."
python3 -m venv .venv
. .venv/bin/activate
# Constraints pin every package to the versions the tests ran against, so a fresh install matches the tested one.
pip install -r backend/requirements.txt -r backend/requirements-dev.txt -c backend/constraints.txt
python - <<'PY'
import nltk
ok = nltk.download("wordnet", quiet=True)
print("WordNet corpus:", "installed" if ok else "DOWNLOAD FAILED (see README: manual WordNet install)")
PY
# pnpm: use it if installed, otherwise enable it through Corepack (ships with Node 16.10+)
if ! command -v pnpm >/dev/null 2>&1; then
  command -v corepack >/dev/null 2>&1 && corepack enable pnpm >/dev/null 2>&1 || true
fi
command -v pnpm >/dev/null 2>&1 || { echo "pnpm not found. Install it: https://pnpm.io/installation (or: npm install -g pnpm)"; exit 1; }
if [ -f frontend/package.json ]; then (cd frontend && pnpm install --frozen-lockfile && pnpm run build); fi
(cd backend && alembic upgrade head)
echo "Setup complete. Start the app with: scripts/run.sh"

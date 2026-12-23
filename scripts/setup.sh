#!/usr/bin/env bash
# One-time setup. Needs internet only for this step (pip, npm and the WordNet corpus).
set -euo pipefail
cd "$(dirname "$0")/.."
python3 -m venv .venv
. .venv/bin/activate
pip install -r backend/requirements.txt
python - <<'PY'
import nltk
ok = nltk.download("wordnet", quiet=True)
print("WordNet corpus:", "installed" if ok else "DOWNLOAD FAILED (see README: manual WordNet install)")
PY
if [ -f frontend/package.json ]; then (cd frontend && npm install && npm run build); fi
(cd backend && alembic upgrade head)
echo "Setup complete. Start the app with: scripts/run.sh"

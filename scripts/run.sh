#!/usr/bin/env bash
# Starts the app (API plus the built frontend) on http://127.0.0.1:8000
set -euo pipefail
cd "$(dirname "$0")/.."
[ -d .venv ] || { echo "Run scripts/setup.sh first"; exit 1; }
. .venv/bin/activate
mkdir -p data
if [ -f data/app.pid ] && kill -0 "$(cat data/app.pid)" 2>/dev/null; then echo "Already running (pid $(cat data/app.pid))"; exit 0; fi
if [ -f frontend/package.json ] && [ ! -d frontend/dist ]; then (cd frontend && npm install && npm run build); fi
cd backend
nohup uvicorn app.main:app --host 127.0.0.1 --port "${CSC_PORT:-8000}" > ../data/app.log 2>&1 &
echo $! > ../data/app.pid
echo "CSC Training Lab running: http://127.0.0.1:${CSC_PORT:-8000}  (stop with scripts/stop.sh)"

#!/usr/bin/env bash
# Starts the app (API plus the built frontend) on http://127.0.0.1:8000
set -euo pipefail
cd "$(dirname "$0")/.."
[ -d .venv ] || { echo "Run scripts/setup.sh first"; exit 1; }
. .venv/bin/activate
mkdir -p data
if [ -f data/app.pid ] && kill -0 "$(cat data/app.pid)" 2>/dev/null; then echo "Already running (pid $(cat data/app.pid))"; exit 0; fi
if [ -f frontend/package.json ] && [ ! -d frontend/dist ]; then
# pnpm: use it if installed, otherwise enable it through Corepack (ships with Node 16.10+)
if ! command -v pnpm >/dev/null 2>&1; then
  command -v corepack >/dev/null 2>&1 && corepack enable pnpm >/dev/null 2>&1 || true
fi
command -v pnpm >/dev/null 2>&1 || { echo "pnpm not found. Install it: https://pnpm.io/installation (or: npm install -g pnpm)"; exit 1; }
  (cd frontend && pnpm install --frozen-lockfile && pnpm run build)
fi
cd backend
nohup uvicorn app.main:app --host 127.0.0.1 --port "${CSC_PORT:-8000}" > ../data/app.log 2>&1 &
echo $! > ../data/app.pid
echo "CSC Training Lab running: http://127.0.0.1:${CSC_PORT:-8000}  (stop with scripts/stop.sh)"

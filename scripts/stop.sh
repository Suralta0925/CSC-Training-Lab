#!/usr/bin/env bash
cd "$(dirname "$0")/.."
if [ -f data/app.pid ] && kill -0 "$(cat data/app.pid)" 2>/dev/null; then kill "$(cat data/app.pid)"; echo "Stopped"; else echo "Not running"; fi
rm -f data/app.pid

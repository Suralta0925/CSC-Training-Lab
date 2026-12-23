#!/usr/bin/env bash
# Usage: scripts/backup.sh            create a backup in data/backups/
#        scripts/backup.sh restore NAME.db   restore (a safety copy is taken first; stop the app first)
set -euo pipefail
cd "$(dirname "$0")/../backend"
. ../.venv/bin/activate
if [ "${1:-}" = "restore" ]; then python -c "from app.services import backup; print('restored; safety copy:', backup.restore_backup('$2'))"
else python -c "from app.services import backup; print(backup.create_backup())"; fi

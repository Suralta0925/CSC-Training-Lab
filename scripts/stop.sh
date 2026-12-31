#!/usr/bin/env bash
# Usage: scripts/stop.sh [all|backend|frontend]   (default: all)
set -euo pipefail
# shellcheck source=scripts/lib.sh
. "$(dirname "$0")/lib.sh"
case "${1:-all}" in
  all) stop_service frontend; stop_service backend ;;
  backend | frontend) stop_service "$1" ;;
  *) die "usage: scripts/stop.sh [all|backend|frontend]" ;;
esac

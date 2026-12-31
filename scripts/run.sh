#!/usr/bin/env bash
# Usage: scripts/run.sh            the app: API plus the built UI on http://127.0.0.1:8000
#        scripts/run.sh backend    same server, without building the UI first
#        scripts/run.sh frontend   Vite dev server on http://127.0.0.1:5173 (proxies /api to the backend)
#        scripts/run.sh all        backend and dev server
# Ports: CSC_PORT (backend), CSC_WEB_PORT (dev server). CSC_START_TIMEOUT: seconds to wait (default 180).
set -euo pipefail
# shellcheck source=scripts/lib.sh
. "$(dirname "$0")/lib.sh"

mode="${1:-app}"
case "$mode" in app | backend | frontend | all) ;; *) die "usage: scripts/run.sh [app|backend|frontend|all]" ;; esac
[ -x "$PY" ] || die "Run scripts/setup.sh first"
mkdir -p "$DATA"

starting="" # service being started, stopped again if this script is interrupted
lock="$DATA/run.lock"
cleanup() {
  if [ -n "$starting" ]; then echo; stop_service "$starting"; fi
  rm -rf "$lock"
}
# Only one run.sh at a time, so two quick starts cannot create two instances.
if ! mkdir "$lock" 2>/dev/null; then
  other="$(cat "$lock/pid" 2>/dev/null || true)"
  if [ -n "$other" ] && kill -0 "$other" 2>/dev/null; then die "another scripts/run.sh (pid $other) is starting the app"; fi
  rm -rf "$lock" && mkdir "$lock" || die "cannot create $lock"
fi
echo $$ > "$lock/pid"
trap cleanup EXIT
trap 'exit 130' INT TERM HUP

# start <service> <port> <command...>   (run from the service's directory)
start() {
  local svc="$1" port="$2" pid log i
  shift 2
  if pid="$(running_pid "$svc")"; then
    echo "$svc: already running (pid $pid, port $(service_port "$svc"))"
    return 0
  fi
  port_free "$port" || die "port $port is already in use or invalid. Stop the other program or choose another port."
  log="$(log_file "$svc")"
  cd "$ROOT/$svc"
  nohup "$@" > "$log" 2>&1 < /dev/null &
  pid=$!
  cd "$ROOT"
  starting="$svc"
  echo "$pid" > "$(pid_file "$svc")"
  echo "$port" > "$(pid_file "$svc").port"
  echo "$svc: starting (the first start loads the question bank and can take a while) ..."
  for ((i = 0; i < ${CSC_START_TIMEOUT:-180}; i++)); do
    if ! kill -0 "$pid" 2>/dev/null; then
      tail -n 20 "$log" >&2
      starting=""
      rm -f "$(pid_file "$svc")" "$(pid_file "$svc").port"
      die "$svc exited during start-up. Full log: $log"
    fi
    if http_ok "$(service_url "$svc")"; then
      starting=""
      echo "$svc: running (pid $pid) http://127.0.0.1:$port"
      return 0
    fi
    sleep 1
  done
  tail -n 20 "$log" >&2
  die "$svc did not answer in time. Full log: $log"
}

start_backend() { start backend "$API_PORT" "$PY" -m uvicorn app.main:app --host 127.0.0.1 --port "$API_PORT"; }

start_frontend() {
  have node || die "node not found"
  [ -f "$ROOT/frontend/node_modules/vite/bin/vite.js" ] || die "frontend packages are missing. Run scripts/setup.sh"
  # node is started directly (not through pnpm) so the recorded PID is the server itself and stops cleanly.
  CSC_PORT="$(service_port backend)" start frontend "$WEB_PORT" node node_modules/vite/bin/vite.js --host 127.0.0.1 --port "$WEB_PORT" --strictPort
}

case "$mode" in
  app)
    if [ -f "$ROOT/frontend/package.json" ] && [ ! -d "$ROOT/frontend/dist" ]; then build_frontend; fi
    start_backend
    ;;
  backend) start_backend ;;
  frontend)
    running_pid backend >/dev/null || echo "Note: the backend is not running, so API calls will fail. Start it with: scripts/run.sh backend"
    start_frontend
    ;;
  all)
    start_backend
    start_frontend
    ;;
esac
echo "Stop with scripts/stop.sh, check with scripts/status.sh"

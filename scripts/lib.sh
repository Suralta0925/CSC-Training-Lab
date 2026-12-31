# shellcheck shell=bash
# Shared helpers for setup.sh, run.sh, stop.sh and status.sh. Source this file; do not run it.
# Works with bash 3.2+ (macOS), GNU userland and Termux. Needs no curl, lsof, ss or pgrep.

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PY="$ROOT/.venv/bin/python"
DATA="$ROOT/data"
API_PORT="${CSC_PORT:-8000}"
WEB_PORT="${CSC_WEB_PORT:-5173}"

die() { echo "ERROR: $*" >&2; exit 1; }
have() { command -v "$1" >/dev/null 2>&1; }

# True only inside a native Termux shell. A Linux distribution under proot on Android reports GNU/Linux.
is_termux() {
  [ -n "${TERMUX_VERSION:-}" ] || case "${PREFIX:-}" in */com.termux/files/usr) ;; *) return 1 ;; esac
  [ "$(uname -o 2>/dev/null)" = "Android" ]
}

# --- frontend package manager ---------------------------------------------------------------------
# Desktop: pnpm from PATH, or enabled through Corepack.
# Termux: pnpm's automatic switch to the version pinned in package.json downloads a native binary that does not
# exist for Android, so that exact version is installed as plain JavaScript into .tools/ (nothing global).
pnpm_run() {
  if is_termux; then
    local ver dir
    ver="$(node -p "require('$ROOT/frontend/package.json').packageManager.split('@')[1]")" || die "cannot read the pnpm version from frontend/package.json"
    dir="$ROOT/.tools/pnpm-$ver"
    if [ ! -f "$dir/node_modules/pnpm/bin/pnpm.cjs" ]; then
      have npm || die "npm not found. Run: pkg install npm"
      echo "Installing pnpm $ver into .tools/ ..."
      npm install --prefix "$dir" --no-audit --no-fund "pnpm@$ver" || die "could not install pnpm $ver (check your internet connection)"
    fi
    # Android app storage does not allow hard links, so copy packages out of the pnpm store.
    npm_config_package_import_method=copy node "$dir/node_modules/pnpm/bin/pnpm.cjs" "$@"
  else
    if ! have pnpm && have corepack; then corepack enable pnpm >/dev/null 2>&1 || true; fi
    have pnpm || die "pnpm not found. Install it: https://pnpm.io/installation (or: npm install -g pnpm)"
    pnpm "$@"
  fi
}

build_frontend() { (cd "$ROOT/frontend" && pnpm_run install --frozen-lockfile && pnpm_run run build); }

# --- processes ------------------------------------------------------------------------------------
# A service is "backend" (API plus the built UI) or "frontend" (Vite dev server).
pid_file() { case "$1" in backend) echo "$DATA/app.pid" ;; frontend) echo "$DATA/web.pid" ;; esac; }
log_file() { case "$1" in backend) echo "$DATA/app.log" ;; frontend) echo "$DATA/web.log" ;; esac; }

# Is this PID really our service? Android kills background processes and reuses PIDs, so `kill -0` is not enough.
is_ours() {
  local svc="$1" pid="$2" cmd pattern
  case "$svc" in backend) pattern="uvicorn app.main:app" ;; frontend) pattern="vite/bin/vite.js" ;; esac
  if [ -r "/proc/$pid/cmdline" ]; then
    cmd="$(tr '\0' ' ' < "/proc/$pid/cmdline" 2>/dev/null)"
    [ "/proc/$pid/cwd" -ef "$ROOT/$svc" ] || return 1
  else
    cmd="$(ps -p "$pid" -o command= 2>/dev/null)" # macOS has no /proc
  fi
  case "$cmd" in *"$pattern"*) return 0 ;; *) return 1 ;; esac
}

# Prints the PID and succeeds if the service is running; removes a stale PID file otherwise.
running_pid() {
  local f pid
  f="$(pid_file "$1")"
  [ -f "$f" ] || return 1
  pid="$(cat "$f" 2>/dev/null)"
  case "$pid" in '' | *[!0-9]*) rm -f "$f"; return 1 ;; esac
  if is_ours "$1" "$pid"; then echo "$pid"; return 0; fi
  rm -f "$f"
  return 1
}

# The port a running service was started with (falls back to the current setting).
service_port() {
  local f
  f="$(pid_file "$1").port"
  if [ -f "$f" ]; then cat "$f"; elif [ "$1" = backend ]; then echo "$API_PORT"; else echo "$WEB_PORT"; fi
}

port_free() {
  "$PY" - "$1" <<'PY'
import socket, sys
s = socket.socket()
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
try:
    s.bind(("127.0.0.1", int(sys.argv[1])))
except (OSError, ValueError, OverflowError):
    sys.exit(1)
PY
}

http_ok() {
  "$PY" - "$1" <<'PY' 2>/dev/null
import sys, urllib.request
urllib.request.build_opener(urllib.request.ProxyHandler({})).open(sys.argv[1], timeout=3)
PY
}

service_url() {
  case "$1" in
    backend) echo "http://127.0.0.1:$(service_port backend)/api/health" ;;
    frontend) echo "http://127.0.0.1:$(service_port frontend)/" ;;
  esac
}

stop_service() {
  local svc="$1" pid i
  if ! pid="$(running_pid "$svc")"; then
    echo "$svc: not running"
  else
    kill "$pid" 2>/dev/null || true
    for ((i = 0; i < 30; i++)); do is_ours "$svc" "$pid" || break; sleep 0.5; done
    if is_ours "$svc" "$pid"; then
      echo "$svc: did not exit after 15 s, forcing"
      kill -9 "$pid" 2>/dev/null || true
    fi
    echo "$svc: stopped"
  fi
  rm -f "$(pid_file "$svc")" "$(pid_file "$svc").port"
}

#!/usr/bin/env bash
# One-time setup, safe to run again. Needs internet (pip, pnpm packages and the WordNet corpus).
# Supports desktop Linux, macOS and Android Termux (see README "Android (Termux)").
set -euo pipefail
# shellcheck source=scripts/lib.sh
. "$(dirname "$0")/lib.sh"
cd "$ROOT"
trap 'echo "Setup failed (see the messages above). Fix the problem and run scripts/setup.sh again." >&2' ERR

step() { printf '\n==> %s\n' "$*"; }

step "Checking system requirements"
if is_termux; then
  echo "Platform: Android Termux ($(uname -m))"
  case "$ROOT" in
    /sdcard/* | /storage/* | "$HOME"/storage/*) die "Android shared storage cannot run this project. Clone it under \$HOME (for example ~/CSC-Training-Lab)." ;;
  esac
  missing=()
  have python3 || missing+=(python)
  have node || missing+=(nodejs-lts)
  have npm || missing+=(npm)
  have clang || missing+=(clang) # compiles regex and msgpack, which publish no Android wheels
  [ ${#missing[@]} -eq 0 ] || die "missing packages. Run: pkg install ${missing[*]}"
else
  echo "Platform: $(uname -s) ($(uname -m))"
  have python3 || die "python3 not found. Install Python 3.11 or newer."
  have node || die "node not found. Install Node.js 18 or newer."
fi
python3 -c 'import sys; sys.exit(sys.version_info < (3, 11))' || die "Python 3.11 or newer is required ($(python3 --version) found)."
node -e 'process.exit(Number(process.versions.node.split(".")[0]) >= 18 ? 0 : 1)' || die "Node.js 18 or newer is required ($(node --version) found)."
echo "$(python3 --version), Node $(node --version)"

step "Python virtual environment"
if [ ! -d .venv ]; then
  python3 -m venv .venv || die "could not create .venv. Termux: pkg install python-pip python-ensurepip-wheels, then delete .venv. Debian: apt install python3-venv."
fi
version_of() { "$1" -c 'import sys; print("%d.%d" % sys.version_info[:2])'; }
if ! "$PY" -m pip --version >/dev/null 2>&1 || [ "$(version_of "$PY")" != "$(version_of python3)" ]; then
  die ".venv is broken or was made with another Python version (this happens after a Python upgrade). Run: rm -rf .venv && scripts/setup.sh"
fi

step "Python packages"
if is_termux; then
  "$PY" -c 'import sys; sys.exit(sys.platform != "android")' || die "expected Termux Python 3.13 or newer (sys.platform 'android'). Run: pkg upgrade, then rm -rf .venv"
  # pydantic_core is written in Rust and PyPI has no Android wheel for it. Use the prebuilt wheel from the
  # Termux User Repository, checked against a fixed SHA-256. Versions must match backend/constraints.txt.
  tur="https://github.com/tur-pypi-dists"
  case "$(version_of "$PY")-$(uname -m)" in
    3.13-aarch64) core=2.41.5 tag=cp313 sha=1c6ad3f171f8078102e7f345b5d53c3d79a5a5cfb953a4789f9f7e7f8149ff8c ;;
    3.14-aarch64) core=2.50.5 tag=cp314 sha=ff59e62eacd5d72e176e437499879af707c6fe75ce433291560d97b8ede05a06 ;;
    *) core= ;;
  esac
  if [ -n "$core" ]; then
    if ! "$PY" -c "import sys, pydantic_core; sys.exit(pydantic_core.__version__ != '$core')" 2>/dev/null; then
      "$PY" -m pip install --no-deps "$tur/python$(version_of "$PY")-pydantic_core/releases/download/v$core/pydantic_core-$core-$tag-$tag-android_24_arm64_v8a.whl#sha256=$sha" ||
        die "could not install the prebuilt pydantic_core wheel (check your internet connection; see README troubleshooting)."
    fi
  elif ! "$PY" -c 'import pydantic_core' 2>/dev/null; then
    have cargo || die "no prebuilt pydantic_core for this Python/CPU, so it must be compiled. Run: pkg install rust binutils"
    echo "pydantic_core will be compiled with Rust. This can take 10 minutes or more on a phone."
  fi
  echo "regex and msgpack are compiled on this device. This can take a few minutes; keep Termux open."
fi
# Constraints pin every package to the versions the tests ran against, so a fresh install matches the tested one.
"$PY" -m pip install -r backend/requirements.txt -r backend/requirements-dev.txt -c backend/constraints.txt
"$PY" -m pip check

step "Verifying imports"
(cd backend && "$PY" - <<'PY'
import importlib, sys

failed = []
for name in ("fastapi", "uvicorn", "sqlalchemy", "alembic", "pydantic", "pydantic_core", "regex", "msgpack", "nltk", "wordfreq", "app.main"):
    try:
        importlib.import_module(name)
    except Exception as e:
        failed.append(f"{name}: {e}")
if failed:
    sys.exit("These modules cannot be imported:\n  " + "\n  ".join(failed))
print("All runtime modules import.")
PY
)

step "WordNet corpus"
"$PY" - <<'PY'
import nltk

ok = nltk.download("wordnet", quiet=True)
print("WordNet corpus:", "installed" if ok else "DOWNLOAD FAILED (see README: manual WordNet install)")
PY

step "Frontend"
build_frontend

step "Database"
# Same code path as app start-up, so existing data is backed up before a migration.
(cd backend && "$PY" - <<'PY'
from app.core import config
from app.database.session import get_engine
from app.services import migrate

engine = get_engine()
changed = migrate.upgrade(engine, config.db_path() if str(engine.url).startswith("sqlite:///") else None)
print("Database migrated." if changed else "Database already up to date.")
PY
)

if is_termux && ! have ruff; then
  echo
  echo "Note: ruff (lint tool, only needed for development) is not installed. Run: pkg install ruff"
fi
echo
echo "Setup complete. Start the app with: scripts/run.sh"

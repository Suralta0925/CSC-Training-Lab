#!/usr/bin/env bash
# Shows what is running. Exit code 0 if the backend (the app) is up and answering, 1 otherwise.
set -uo pipefail
# shellcheck source=scripts/lib.sh
. "$(dirname "$0")/lib.sh"
result=1
for svc in backend frontend; do
  if pid="$(running_pid "$svc")"; then
    if http_ok "$(service_url "$svc")"; then
      echo "$svc: running (pid $pid) http://127.0.0.1:$(service_port "$svc")"
      [ "$svc" = backend ] && result=0
    else
      echo "$svc: process $pid is up but not answering (still starting? see $(log_file "$svc"))"
    fi
  else
    echo "$svc: not running"
  fi
done
exit $result

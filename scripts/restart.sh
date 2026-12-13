#!/usr/bin/env bash

set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PYTHON="${PYTHON:-"$ROOT_DIR/venv-dnd-server/bin/python"}"
FRONTEND_DIR="$ROOT_DIR/frontend"

if [[ ! -x "$PYTHON" ]]; then
  echo "Backend Python environment not found at $PYTHON" >&2
  exit 1
fi

if [[ ! -d "$FRONTEND_DIR/node_modules" ]]; then
  echo "Frontend dependencies are missing. Run: npm --prefix frontend ci" >&2
  exit 1
fi

backend_pid=
frontend_pid=

cleanup() {
  local status=$?
  trap - EXIT INT TERM

  if [[ -n "$frontend_pid" ]] && kill -0 "$frontend_pid" 2>/dev/null; then
    kill "$frontend_pid" 2>/dev/null || true
  fi
  if [[ -n "$backend_pid" ]] && kill -0 "$backend_pid" 2>/dev/null; then
    kill "$backend_pid" 2>/dev/null || true
  fi

  wait "$frontend_pid" 2>/dev/null || true
  wait "$backend_pid" 2>/dev/null || true
  exit "$status"
}

trap cleanup EXIT INT TERM

echo "Starting backend on http://127.0.0.1:5000..."
(
  cd "$ROOT_DIR"
  exec "$PYTHON" -m app.main --debug "$@"
) &
backend_pid=$!

echo "Starting frontend on http://127.0.0.1:5173..."
(
  cd "$FRONTEND_DIR"
  exec npm run dev
) &
frontend_pid=$!

echo "Both servers are running. Press Ctrl+C to stop them."

while true; do
  if ! kill -0 "$backend_pid" 2>/dev/null; then
    wait "$backend_pid"
    exit $?
  fi
  if ! kill -0 "$frontend_pid" 2>/dev/null; then
    wait "$frontend_pid"
    exit $?
  fi
  sleep 1
done

#!/usr/bin/env bash

set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PYTHON="${PYTHON:-"$ROOT_DIR/venv-dnd-server/bin/python"}"
FRONTEND_DIR="$ROOT_DIR/frontend"
BACKEND_PORT="${BACKEND_PORT:-5000}"
FRONTEND_PORT="${FRONTEND_PORT:-5173}"

if [[ ! -x "$PYTHON" ]]; then
  echo "Backend Python environment not found at $PYTHON" >&2
  exit 1
fi

if [[ ! -d "$FRONTEND_DIR/node_modules" ]]; then
  echo "Frontend dependencies are missing. Run: npm --prefix frontend ci" >&2
  exit 1
fi

kill_port() {
  local port=$1
  local pids=""

  if command -v lsof >/dev/null 2>&1; then
    pids="$(lsof -tiTCP:"$port" -sTCP:LISTEN 2>/dev/null || true)"
  elif command -v fuser >/dev/null 2>&1; then
    fuser -k -TERM "${port}/tcp" >/dev/null 2>&1 || true
    sleep 0.5
    fuser -k -KILL "${port}/tcp" >/dev/null 2>&1 || true
    return
  fi

  if [[ -n "$pids" ]]; then
    echo "Stopping existing process(es) on port $port (PID: $pids)..."
    kill -TERM $pids 2>/dev/null || true
    sleep 1
    # Force-kill if anything survived SIGTERM
    for pid in $pids; do
      if kill -0 "$pid" 2>/dev/null; then
        kill -KILL "$pid" 2>/dev/null || true
      fi
    done
  fi
}

backend_pid=
frontend_pid=

cleanup() {
  local status=$?
  trap - EXIT INT TERM

  # Kill the entire process group (-PID) so Flask reloader & Vite child processes also exit
  if [[ -n "$frontend_pid" ]]; then
    kill -TERM -- "-$frontend_pid" 2>/dev/null || kill -TERM "$frontend_pid" 2>/dev/null || true
  fi
  if [[ -n "$backend_pid" ]]; then
    kill -TERM -- "-$backend_pid" 2>/dev/null || kill -TERM "$backend_pid" 2>/dev/null || true
  fi

  wait "$frontend_pid" 2>/dev/null || true
  wait "$backend_pid" 2>/dev/null || true

  # Final sweep in case a detached child survived
  kill_port "$FRONTEND_PORT"
  kill_port "$BACKEND_PORT"
  exit "$status"
}

trap cleanup EXIT INT TERM

# Clear any previously running instances before starting
kill_port "$BACKEND_PORT"
kill_port "$FRONTEND_PORT"

echo "Starting backend on http://127.0.0.1:${BACKEND_PORT}..."
(
  cd "$ROOT_DIR"
  exec setsid "$PYTHON" -m app.main --debug "$@"
) &
backend_pid=$!

echo "Starting frontend on http://127.0.0.1:${FRONTEND_PORT}..."
(
  cd "$FRONTEND_DIR"
  exec setsid npm run dev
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

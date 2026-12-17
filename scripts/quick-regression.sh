#!/usr/bin/env bash
# Fast cross-cutting regression suite. Pass --frontend for frontend regression tests.
set -eu
cd "$(dirname "$0")/.."
BIN=./venv-dnd-server/bin
[ -x "$BIN/pytest" ] || BIN=$(dirname "$(command -v pytest)")

frontend=false
pytest_args=()
for arg in "$@"; do
  if [ "$arg" = "--frontend" ]; then
    frontend=true
  else
    pytest_args+=("$arg")
  fi
done

"$BIN/pytest" -q -p no:warnings --no-cov -m regression "${pytest_args[@]}"

if [ "$frontend" = true ]; then
  npm --prefix frontend test -- \
    src/App.turnLifecycle.test.tsx \
    src/shared/lib/api.test.ts \
    src/styles/style-audit.test.ts
fi

#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'EOF'
Usage: pack_corpus.sh [OPTIONS] [TARGET_DIR]

Recursively pack tracked files from TARGET_DIR (defaults to '.').

Options:
  -t, --tests-only     Pack only test files and test support files:
                         - anything under tests/, test/, __tests__/
                         - test_*.py, *_test.py, conftest.py
                         - *.test.* and *.spec.* (ts, tsx, js, jsx)
                         - setupTests.*, vitest.setup.*, test-utils.*, test_utils.*
                       Writes corpus.tests.txt unless OUT is set.
  -i, --include EXTS   Comma-separated extensions to ONLY include (e.g. "py,md" or ".py,.ts").
                       Replaces the default extension list.
  -e, --exclude EXTS   Comma-separated extensions to EXCLUDE (e.g. "css,html" or ".js").
                       Applies on top of the default extensions (or all tracked files if combined with --all).
  -a, --all            When using --exclude, search ALL tracked file extensions instead of just the default code list.
  -h, --help           Show this help.

Environment:
  OUT                  Override the output file name.

Examples:
  ./pack_corpus.sh src/backend --include py,sql
  ./pack_corpus.sh frontend -e css,html
  ./pack_corpus.sh --tests-only tests/unit
EOF
}

TESTS_ONLY=0
INCLUDE_EXTS=""
EXCLUDE_EXTS=""
ALL_EXTS=0
TARGET_DIR="."

while [ $# -gt 0 ]; do
  case "$1" in
    -t|--tests-only)
      TESTS_ONLY=1
      shift
      ;;
    -i|--include)
      [ $# -lt 2 ] && { printf 'Error: %s requires an argument\n' "$1" >&2; exit 2; }
      INCLUDE_EXTS="$2"
      shift 2
      ;;
    -e|--exclude)
      [ $# -lt 2 ] && { printf 'Error: %s requires an argument\n' "$1" >&2; exit 2; }
      EXCLUDE_EXTS="$2"
      shift 2
      ;;
    -a|--all)
      ALL_EXTS=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    -*)
      printf 'Unknown option: %s\n' "$1" >&2
      usage >&2
      exit 2
      ;;
    *)
      if [ "$TARGET_DIR" != "." ]; then
        printf 'Error: Multiple target directories specified (%s and %s)\n' "$TARGET_DIR" "$1" >&2
        exit 2
      fi
      TARGET_DIR="$1"
      shift
      ;;
  esac
done

if [ -n "$INCLUDE_EXTS" ] && [ -n "$EXCLUDE_EXTS" ]; then
  printf 'Error: Use either --include OR --exclude, not both.\n' >&2
  exit 2
fi

if [ ! -d "$TARGET_DIR" ]; then
  printf 'Error: Target directory "%s" does not exist.\n' "$TARGET_DIR" >&2
  exit 2
fi

if [ -z "${OUT:-}" ]; then
  if [ "$TESTS_ONLY" -eq 1 ]; then
    OUT=corpus.tests.txt
  else
    OUT=corpus.txt
  fi
fi

# Returns 0 if the path is a test or test-support file.
is_test_path() {
  case "$1" in
    mutants/*|venv*/*|*/venv*/*|node_modules/*|*/node_modules/*) return 1 ;;
    tests/*|*/tests/*|test/*|*/test/*|__tests__/*|*/__tests__/*) return 0 ;;
    test_*.py|*/test_*.py|*_test.py|*/*_test.py|conftest.py|*/conftest.py) return 0 ;;
    *.test.ts|*.test.tsx|*.test.js|*.test.jsx) return 0 ;;
    *.spec.ts|*.spec.tsx|*.spec.js|*.spec.jsx) return 0 ;;
    setupTests.*|*/setupTests.*|vitest.setup.*|*/vitest.setup.*) return 0 ;;
    test-utils.*|*/test-utils.*|test_utils.*|*/test_utils.*) return 0 ;;
  esac
  return 1
}

# Normalize comma-separated extensions into git pathspecs
# Usage: parse_exts "py,.ts, md" PREFIX -> populates PATHSPECS array
PATHSPECS=()
DEFAULT_EXTS=(py tsx ts jsx js css html)

append_ext_specs() {
  local raw="$1"
  local prefix="$2" # "" for include, ":!" for exclude
  local -a items
  IFS=',' read -ra items <<< "$raw"
  for ext in "${items[@]}"; do
    ext="${ext//[[:space:]]/}"
    ext="${ext#.}"
    [ -z "$ext" ] && continue
    PATHSPECS+=( "${prefix}*.${ext}" )
  done
}

# Build the final git pathspec list scoped to TARGET_DIR
# Note: When scoping git pathspecs with exclusions, passing TARGET_DIR first
# limits traversal to that subtree, while :(exclude)*.ext filters anywhere inside it.
GIT_ARGS=( ls-files -z -- "$TARGET_DIR" )

if [ -n "$INCLUDE_EXTS" ]; then
  append_ext_specs "$INCLUDE_EXTS" ""
  # Scope each included extension explicitly under TARGET_DIR so git doesn't match outside TARGET_DIR
  GIT_ARGS=( ls-files -z -- )
  for spec in "${PATHSPECS[@]}"; do
    GIT_ARGS+=( "${TARGET_DIR%/}/${spec}" )
  done
elif [ -n "$EXCLUDE_EXTS" ]; then
  append_ext_specs "$EXCLUDE_EXTS" ":!"
  if [ "$ALL_EXTS" -eq 1 ]; then
    GIT_ARGS=( ls-files -z -- "$TARGET_DIR" "${PATHSPECS[@]}" )
  else
    GIT_ARGS=( ls-files -z -- )
    for ext in "${DEFAULT_EXTS[@]}"; do
      GIT_ARGS+=( "${TARGET_DIR%/}/*.${ext}" )
    done
    GIT_ARGS+=( "${PATHSPECS[@]}" )
  fi
else
  # Original default behavior, scoped to TARGET_DIR
  GIT_ARGS=( ls-files -z -- )
  for ext in "${DEFAULT_EXTS[@]}"; do
    GIT_ARGS+=( "${TARGET_DIR%/}/*.${ext}" )
  done
fi

# Detect available SHA-256 tool once before the loop (much faster than checking per file)
if command -v sha256sum >/dev/null 2>&1; then
  SHA_MODE="sha256sum"
elif command -v shasum >/dev/null 2>&1; then
  SHA_MODE="shasum"
elif command -v python3 >/dev/null 2>&1; then
  SHA_MODE="python3"
else
  SHA_MODE="none"
fi

compute_sha256() {
  case "$SHA_MODE" in
    sha256sum) sha256sum -- "$1" | awk '{print $1}' ;;
    shasum)    shasum -a256 -- "$1" | awk '{print $1}' ;;
    python3)   python3 -c 'import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$1" ;;
    *)         printf 'unknown' ;;
  esac
}

rm -f "$OUT"
TMP="$(mktemp "${OUT}.tmp.XXXX")"
trap 'rm -f "$TMP"' EXIT

: > "$TMP"
printf '%s\n\n' "# CORPUS-V1" >> "$TMP"

count=0

while IFS= read -r -d '' f; do
  rel="${f#./}"

  if [ "$TESTS_ONLY" -eq 1 ] && ! is_test_path "$rel"; then
    continue
  fi

  size=$(wc -c < "$f" 2>/dev/null || echo 0)
  sha=$(compute_sha256 "$f")

  esc=$(printf '%s' "$rel" | sed 's/\\/\\\\/g; s/"/\\"/g')
  {
    printf '%s\n' "===FILE_START==="
    printf '%s\n' "{\"path\":\"$esc\",\"size\":$size,\"sha256\":\"$sha\"}"
    printf '%s\n' "===CONTENT==="
    cat -- "$f"
    printf '\n%s\n\n' "===FILE_END==="
  } >> "$TMP" || { printf 'Error writing %s\n' "$f" >&2; continue; }

  printf '.' >&2
  count=$((count+1))
done < <(git "${GIT_ARGS[@]}")

if [ "$TESTS_ONLY" -eq 1 ]; then
  printf '\nPacked %d files into %s (tests only)\n' "$count" "$OUT" >> "$TMP"
  [ "$count" -eq 0 ] && printf '\nWarning: no test files matched\n' >&2
else
  printf '\nPacked %d files into %s\n' "$count" "$OUT" >> "$TMP"
fi

mv "$TMP" "$OUT"
trap - EXIT
printf '\nDone: %d files -> %s\n' "$count" "$OUT" >&2

#!/usr/bin/env bash
set -uo pipefail

usage() {
  cat <<'EOF'
Usage: pack_corpus.sh [--tests-only]

  -t, --tests-only   Pack only test files and test support files:
                       - anything under tests/, test/, __tests__/
                       - test_*.py, *_test.py, conftest.py
                       - *.test.* and *.spec.* (ts, tsx, js, jsx)
                       - setupTests.*, vitest.setup.*, test-utils.*, test_utils.*
                     Skips mutants/, venv*/ and node_modules/.
                     Writes corpus.tests.txt so corpus.txt is not overwritten.
  -h, --help         Show this help.

Environment:
  OUT                Override the output file name.
EOF
}

TESTS_ONLY=0
while [ $# -gt 0 ]; do
  case "$1" in
    -t|--tests-only) TESTS_ONLY=1 ;;
    -h|--help) usage; exit 0 ;;
    *) printf 'Unknown option: %s\n' "$1" >&2; usage >&2; exit 2 ;;
  esac
  shift
done

if [ -z "${OUT:-}" ]; then
  if [ "$TESTS_ONLY" -eq 1 ]; then OUT=corpus.tests.txt; else OUT=corpus.txt; fi
fi

# Returns 0 if the path is a test or test-support file.
# In case patterns, * also matches "/", so these apply at any depth.
is_test_path() {
  case "$1" in
    mutants/*|venv*/*|*/venv*/*|node_modules/*|*/node_modules/*) return 1 ;;
    tests/*|*/tests/*|test/*|*/test/*|__tests__/*|*/__tests__/*) return 0 ;;
    test_*.py|*/test_*.py|*_test.py|conftest.py|*/conftest.py) return 0 ;;
    *.test.ts|*.test.tsx|*.test.js|*.test.jsx) return 0 ;;
    *.spec.ts|*.spec.tsx|*.spec.js|*.spec.jsx) return 0 ;;
    setupTests.*|*/setupTests.*|vitest.setup.*|*/vitest.setup.*) return 0 ;;
    test-utils.*|*/test-utils.*|test_utils.*|*/test_utils.*) return 0 ;;
  esac
  return 1
}

rm -f "$OUT"
TMP="$(mktemp "${OUT}.tmp.XXXX")"
: > "$TMP"
printf '%s\n\n' "# CORPUS-V1" >> "$TMP"

count=0

while IFS= read -r -d '' f; do
  rel="${f#./}"

  if [ "$TESTS_ONLY" -eq 1 ] && ! is_test_path "$rel"; then
    continue
  fi

  size=$(wc -c < "$f" 2>/dev/null || echo 0)

  if command -v sha256sum >/dev/null 2>&1; then
    sha=$(sha256sum -- "$f" | awk '{print $1}')
  elif command -v shasum >/dev/null 2>&1; then
    sha=$(shasum -a256 "$f" | awk '{print $1}')
  elif command -v python3 >/dev/null 2>&1; then
    sha=$(python3 - <<'PY' "$f"
import hashlib,sys
h=hashlib.sha256()
with open(sys.argv[1],"rb") as fh:
    for b in iter(lambda: fh.read(8192), b""):
        h.update(b)
print(h.hexdigest())
PY
)
  else
    sha="unknown"
  fi

  esc=$(printf '%s' "$rel" | sed 's/"/\\"/g')
  {
    printf '%s\n' "===FILE_START==="
    printf '%s\n' "{\"path\":\"$esc\",\"size\":$size,\"sha256\":\"$sha\"}"
    printf '%s\n' "===CONTENT==="
    cat -- "$f"
    printf '\n%s\n\n' "===FILE_END==="
  } >> "$TMP" || { printf 'Error writing %s\n' "$f" >&2; continue; }

  printf '.' >&2
  count=$((count+1))
done < <(
  git ls-files -z -- \
    '*.py' \
    '*.tsx' '*.ts' '*.jsx' '*.js' '*.css' '*.html' \
)

if [ "$TESTS_ONLY" -eq 1 ]; then
  printf '\nPacked %d files into %s (tests only)\n' "$count" "$OUT" >> "$TMP"
  [ "$count" -eq 0 ] && printf '\nWarning: no test files matched\n' >&2
else
  printf '\nPacked %d files into %s\n' "$count" "$OUT" >> "$TMP"
fi
mv "$TMP" "$OUT"

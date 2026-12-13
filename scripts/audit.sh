#!/usr/bin/env bash
set -uo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
AUDIT_ROOT="${AUDIT_ROOT:-$ROOT_DIR}"
SCOPE_FILE="${AUDIT_SCOPE_FILE:-$ROOT_DIR/docs/audit/audit-scope.json}"
REPORT_FILE="${AUDIT_REPORT_FILE:-$AUDIT_ROOT/codebase_audit_report.md}"
TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

collect_scope() {
  AUDIT_ROOT="$AUDIT_ROOT" SCOPE_FILE="$SCOPE_FILE" python3 - <<'PY'
import json
import os
from fnmatch import fnmatch
from pathlib import Path

root = Path(os.environ["AUDIT_ROOT"]).resolve()
scope = json.loads(Path(os.environ["SCOPE_FILE"]).read_text(encoding="utf-8"))
extensions = tuple(scope["extensions"])

def excluded(path: Path, relative: str) -> bool:
    parts = relative.split("/")
    for pattern in scope["excludes"]["directories"]:
        if any(part == pattern or (pattern.endswith("*") and fnmatch(part, pattern)) for part in parts[:-1]):
            return True
    return any(fnmatch(relative, pattern) for pattern in scope["excludes"]["files"])

for owned_root in scope["includes"]:
    base = root / owned_root
    if not base.exists():
        continue
    paths = base.rglob("*") if base.is_dir() else [base]
    for path in paths:
        if not path.is_file() or not path.name.endswith(extensions):
            continue
        relative = path.relative_to(root).as_posix()
        if not excluded(path, relative):
            print(relative)
PY
}

scope_metrics() {
  AUDIT_ROOT="$AUDIT_ROOT" SCOPE_FILE="$SCOPE_FILE" python3 - <<'PY'
import json
import os
import subprocess
from pathlib import Path

root = Path(os.environ["AUDIT_ROOT"]).resolve()
scope = json.loads(Path(os.environ["SCOPE_FILE"]).read_text(encoding="utf-8"))
env = os.environ.copy()
collector = subprocess.run(
    ["bash", os.path.join(os.environ.get("AUDIT_SCRIPT_DIR", os.getcwd()), "audit.sh"), "--list-scope"],
    cwd=root,
    env=env,
    text=True,
    capture_output=True,
    check=True,
)
paths = [line for line in collector.stdout.splitlines() if line]
by_extension = {}
lines = {}
for relative in paths:
    extension = Path(relative).suffix
    by_extension[extension] = by_extension.get(extension, 0) + 1
    line_count = sum(1 for _ in (root / relative).open(encoding="utf-8", errors="ignore"))
    lines[extension] = lines.get(extension, 0) + line_count
print(json.dumps({
    "total_files": len(paths),
    "total_lines": sum(lines.values()),
    "files_by_extension": by_extension,
    "lines_by_extension": lines,
    "owned_roots": scope["includes"],
}, indent=2, sort_keys=True))
PY
}

check_analyzer() {
  local label="$1"
  local input_count="$2"
  shift 2
  if [[ "${1:-}" == "--" ]]; then
    shift
  fi

  if ! [[ "$input_count" =~ ^[0-9]+$ ]] || [[ "$input_count" -eq 0 ]]; then
    echo "TOOL-ERROR: $label scanned 0 owned inputs; refusing to interpret its output."
    return 2
  fi

  local output_file="$TMP_DIR/${label//[^A-Za-z0-9_.-]/_}.out"
  local status
  "$@" >"$output_file" 2>&1
  status=$?

  if [[ "$status" -ne 0 && "$status" -ne 1 ]] \
    && ! [[ "$label" == "Vulture dead code" && "$status" -eq 3 ]]; then
    echo "TOOL-ERROR: $label exited with unexpected status $status."
    cat "$output_file"
    return 2
  fi
  if grep -Eiq \
    'configuration(error|.*(error|failed))|failed to parse|not a valid configuration|0 modules|Checked 0 files|No files matching|no files found|no input files|broken pipe' \
    "$output_file"; then
    echo "TOOL-ERROR: $label did not perform a valid scan."
    cat "$output_file"
    return 2
  fi

  cat "$output_file"
  return 0
}

report_command() {
  local label="$1"
  local count="$2"
  shift 2
  local classification="analyzer-complete"
  local status=0
  local output_file="$TMP_DIR/${label//[^A-Za-z0-9_.-]/_}.report"
  if check_analyzer "$label" "$count" -- "$@" >"$output_file" 2>&1; then
    :
  else
    classification="tool-error"
    status=2
  fi
  {
    echo ""
    echo "## $label"
    echo ""
    echo '```text'
    cat "$output_file"
    echo "Classification: $classification"
    echo '```'
  } >>"$REPORT_FILE"
  return "$status"
}

run_audit() {
  mapfile -t OWNED_PATHS < <(collect_scope)
  local total_count="${#OWNED_PATHS[@]}"
  local py_count=0
  local js_count=0
  local css_count=0
  local tool_errors=0
  local path
  local -a py_paths=()
  local -a js_paths=()
  local -a css_paths=()
  for path in "${OWNED_PATHS[@]}"; do
    if [[ "$path" == *.py ]]; then
      py_paths+=("$AUDIT_ROOT/$path")
      py_count=$((py_count + 1))
    fi
    if [[ "$path" == *.js || "$path" == *.jsx || "$path" == *.ts || "$path" == *.tsx ]]; then
      js_paths+=("$AUDIT_ROOT/$path")
      js_count=$((js_count + 1))
    fi
    if [[ "$path" == *.css || "$path" == *.scss ]]; then
      css_paths+=("$AUDIT_ROOT/$path")
      css_count=$((css_count + 1))
    fi
  done

  if [[ "$total_count" -eq 0 ]]; then
    echo "TOOL-ERROR: scope collector found 0 owned inputs."
    return 2
  fi

  cat >"$REPORT_FILE" <<EOF
# Deterministic Codebase Audit Report
- **Generated:** $(date -u +"%Y-%m-%d %H:%M:%S UTC")
- **Root:** $(basename "$AUDIT_ROOT")
- **Owned files:** $total_count
- **Scope contract:** docs/audit/audit-scope.json

Only analyzer-complete sections may be treated as findings. TOOL-ERROR sections are inventory evidence, not code defects.
EOF

  if [[ "$py_count" -gt 0 ]]; then
    local pyvenv="$TMP_DIR/pyvenv"
    python3 -m venv "$pyvenv"
    "$pyvenv/bin/pip" install -q ruff==0.9.10 radon==6.0.1 vulture==2.14
    report_command "Ruff structural diagnostics" "$py_count" \
      "$pyvenv/bin/ruff" check "${py_paths[@]}" \
      --select C901,PLR,B,F401,F841 --output-format concise || tool_errors=$((tool_errors + 1))
    report_command "Radon complexity" "$py_count" \
      "$pyvenv/bin/radon" cc "${py_paths[@]}" -s -a -n C || tool_errors=$((tool_errors + 1))
    report_command "Vulture dead code" "$py_count" \
      "$pyvenv/bin/vulture" "${py_paths[@]}" --min-confidence 80 \
      || tool_errors=$((tool_errors + 1))
  fi

  if [[ "$js_count" -gt 0 ]]; then
    cat >"$TMP_DIR/biome.json" <<'EOF'
{
  "$schema": "https://biomejs.dev/schemas/1.9.4/schema.json",
  "files": {
    "ignore": ["node_modules/**", "dist/**", "build/**", "output/**"]
  },
  "linter": {
    "enabled": true,
    "rules": {
      "recommended": false,
      "complexity": {"noExcessiveCognitiveComplexity": "warn"},
      "correctness": {
        "useExhaustiveDependencies": "warn",
        "noUnusedVariables": "warn"
      }
    }
  }
}
EOF
    cat >"$TMP_DIR/dependency-cruiser.cjs" <<'EOF'
module.exports = {
  forbidden: [
    {name: "no-circular", severity: "error", from: {}, to: {circular: true}},
    {name: "no-orphans", severity: "warn", from: {orphan: true}, to: {}}
  ],
  options: {
    doNotFollow: {path: "node_modules"},
    tsPreCompilationDeps: true
  }
};
EOF
    report_command "Biome frontend diagnostics" "$js_count" \
      bash -c "cd \"$AUDIT_ROOT/frontend\" && npx --yes @biomejs/biome@1.9.4 lint --config-path=\"$TMP_DIR\" --max-diagnostics=80 src" \
      || tool_errors=$((tool_errors + 1))
    report_command "Dependency-cruiser frontend graph" "$js_count" \
      npx --yes dependency-cruiser@16.10.0 "${js_paths[@]}" \
      --config "$TMP_DIR/dependency-cruiser.cjs" --output-type err-long \
      || tool_errors=$((tool_errors + 1))
  fi

  if [[ "$css_count" -gt 0 ]]; then
    cat >"$TMP_DIR/stylelint.config.cjs" <<'EOF'
module.exports = {
  rules: {
    "declaration-no-important": true,
    "selector-max-specificity": "0,3,0",
    "max-nesting-depth": 3,
    "no-descending-specificity": true,
    "declaration-block-no-duplicate-properties": true,
    "color-no-invalid-hex": true
  }
};
EOF
    report_command "Wallace stylesheet metrics" "$css_count" \
      bash -c 'cd "$1" && shift && npx --yes wallace-cli@3.0.0 "$@"' \
      bash "$AUDIT_ROOT" "${css_paths[@]#$AUDIT_ROOT/}" \
      || tool_errors=$((tool_errors + 1))
    report_command "Stylelint stylesheet diagnostics" "$css_count" \
      npx --yes stylelint@16.20.0 "${css_paths[@]}" \
      --config "$TMP_DIR/stylelint.config.cjs" || tool_errors=$((tool_errors + 1))
  fi

  report_command "JSCPD duplication" "$total_count" \
    npx --yes jscpd@4.0.5 "${OWNED_PATHS[@]}" --min-lines 10 --min-tokens 50 \
    --reporters console || tool_errors=$((tool_errors + 1))

  if [[ "$tool_errors" -ne 0 ]]; then
    echo "AUDIT FAILED: $tool_errors analyzer sections are tool-error; see $REPORT_FILE." >&2
    return 2
  fi
  echo "Audit complete: $REPORT_FILE"
}

if [[ "${BASH_SOURCE[0]}" == "$0" ]]; then
  case "${1:-}" in
    --list-scope)
      collect_scope | sort
      ;;
    --metrics)
      AUDIT_SCRIPT_DIR="$SCRIPT_DIR" scope_metrics
      ;;
    --check-analyzer)
      shift
      check_analyzer "$@"
      ;;
    "")
      run_audit
      ;;
    *)
      echo "usage: $0 [--list-scope | --metrics | --check-analyzer LABEL COUNT -- COMMAND ...]" >&2
      exit 2
      ;;
  esac
fi

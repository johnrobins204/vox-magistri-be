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

def excluded(relative: str) -> bool:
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
        if not excluded(relative):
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
script_path = os.environ.get(
    "AUDIT_SCRIPT_PATH",
    os.path.join(os.environ.get("AUDIT_SCRIPT_DIR", os.getcwd()), "audit.sh"),
)
collector = subprocess.run(
    ["bash", script_path, "--list-scope"],
    cwd=root,
    env=os.environ.copy(),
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

write_inventory_summary() {
  AUDIT_ROOT="$AUDIT_ROOT" python3 - "$@" >>"$REPORT_FILE" <<'PY'
import os
import sys
from pathlib import Path

root = Path(os.environ["AUDIT_ROOT"]).resolve()
rel_paths = sys.argv[1:]

by_ext_files: dict[str, int] = {}
by_ext_lines: dict[str, int] = {}
file_sizes: list[tuple[int, str]] = []

for rel in rel_paths:
    p = root / rel
    ext = p.suffix or "<none>"
    count = sum(1 for _ in p.open(encoding="utf-8", errors="ignore"))
    by_ext_files[ext] = by_ext_files.get(ext, 0) + 1
    by_ext_lines[ext] = by_ext_lines.get(ext, 0) + count
    file_sizes.append((count, rel))

file_sizes.sort(reverse=True)

print("\n## Scope inventory & largest files\n")
print("| Extension | Files | Lines |")
print("| :--- | ---: | ---: |")
for ext in sorted(by_ext_files):
    print(f"| `{ext}` | {by_ext_files[ext]} | {by_ext_lines[ext]:,} |")
print(f"| **Total** | **{len(rel_paths)}** | **{sum(by_ext_lines.values()):,}** |")

print("\n### Top 15 largest owned files\n")
print("| Lines | File |")
print("| ---: | :--- |")
for count, rel in file_sizes[:15]:
    print(f"| {count:,} | `{rel}` |")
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
    && ! [[ "$label" == "Vulture dead code"* && "$status" -eq 3 ]] \
    && ! [[ "$label" == "Stylelint stylesheet diagnostics" && "$status" -eq 2 ]] \
    && ! [[ "$label" == "Dependency-cruiser frontend graph" && "$status" -gt 0 && "$status" -lt 126 ]]; then
    echo "TOOL-ERROR: $label exited with unexpected status$status."
    cat "$output_file"
    return 2
  fi
  if grep -Eiq \
    'configuration(error|.*(error|failed))|failed to parse|not a valid configuration|0 modules|Checked 0 files|No files matching|no files found|no input files|broken pipe|ENOENT|no such file or directory|cannot find module' \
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

audit_css_wallace() {
  local -a files=("$@")
  local output_dir="$TMP_DIR/wallace"
  local file output index=0
  local failed=0

  mkdir -p "$output_dir"

  for file in "${files[@]}"; do
    output="$output_dir/$index.json"

    if ! npx --yes wallace-cli@3.0.0 \
      "$file" --json \
      < /dev/null > "$output"; then

      echo "FAILED: $file"
      failed=$((failed + 1))
      rm -f "$output"
    elif ! python3 -m json.tool \
      "$output" > /dev/null; then

      echo "INVALID JSON: $file"
      failed=$((failed + 1))
      rm -f "$output"
    fi

    index=$((index + 1))
  done

  python3 - "$output_dir" "${files[@]}" <<'PY'
import json
import sys
from pathlib import Path

output_dir = Path(sys.argv[1])
files = sys.argv[2:]

totals = {
    "rules": 0,
    "selectors": 0,
    "declarations": 0,
    "important": 0,
    "id_selectors": 0,
    "empty_rules": 0,
    "media_queries": 0,
    "bytes": 0,
}

results = []
errors = []

def metric(data, *keys):
    value = data
    for key in keys:
        if not isinstance(value, dict) or key not in value:
            raise KeyError(".".join(keys))
        value = value[key]
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        raise TypeError(".".join(keys))
    return value

for index, filename in enumerate(files):
    path = output_dir / f"{index}.json"

    if not path.exists():
        errors.append(filename)
        continue

    try:
        data = json.loads(path.read_text())

        row = {
            "file": filename,
            "rules": metric(data, "rules", "total"),
            "selectors": metric(data, "selectors", "total"),
            "declarations": metric(data, "declarations", "total"),
            "important": metric(
                data, "declarations", "importants", "total"
            ),
            "id_selectors": metric(
                data, "selectors", "id", "total"
            ),
            "empty_rules": metric(
                data, "rules", "empty", "total"
            ),
            "media_queries": metric(
                data, "atrules", "media", "total"
            ),
            "bytes": metric(data, "stylesheet", "size"),
            "max_complexity": metric(
                data, "selectors", "complexity", "max"
            ),
            "max_specificity": data[
                "selectors"
            ]["specificity"]["max"],
        }

        if (
            not isinstance(row["max_specificity"], list)
            or len(row["max_specificity"]) != 3
            or not all(
                isinstance(x, int) and x >= 0
                for x in row["max_specificity"]
            )
        ):
            raise ValueError("Invalid specificity tuple")

        results.append(row)

        for key in totals:
            totals[key] += row[key]

    except (KeyError, TypeError, ValueError) as exc:
        errors.append(f"{filename}: {exc}")

expected = len(files)
successful = len(results)

print("CSS ANALYZER COVERAGE")
print(f"Expected files: {expected}")
print(f"Analyzed files: {successful}")
print(f"Failed files: {len(errors)}")

if expected:
    print(f"Coverage: {successful / expected * 100:.1f}%")

print()
print("AGGREGATE CSS METRICS")

for key, value in totals.items():
    print(f"{key}: {value}")

print()
print("TOP 10 SELECTOR COMPLEXITY HOTSPOTS")

for row in sorted(
    results,
    key=lambda x: x["max_complexity"],
    reverse=True,
)[:10]:
    print(
        f'{row["max_complexity"]:>4} '
        f'{row["file"]}'
    )

print()
print("TOP 10 LARGEST STYLESHEETS")

for row in sorted(
    results,
    key=lambda x: x["bytes"],
    reverse=True,
)[:10]:
    print(
        f'{row["bytes"]:>8} bytes '
        f'{row["file"]}'
    )

print()
print("SPECIFICITY HOTSPOTS")

for row in sorted(
    results,
    key=lambda x: tuple(x["max_specificity"]),
    reverse=True,
)[:10]:
    specificity = ",".join(
        map(str, row["max_specificity"])
    )
    print(f'{specificity:>10} {row["file"]}')

if errors:
    print()
    print("ANALYSIS FAILURES")
    for error in errors:
        print(error)

if expected == 0 or errors:
    sys.exit(2)
PY
}

run_audit() {
  mapfile -t OWNED_PATHS < <(collect_scope)
  local total_count="${#OWNED_PATHS[@]}"
  local py_app_count=0
  local py_test_count=0
  local js_count=0
  local css_count=0
  local tool_errors=0
  local path
  local -a py_app_paths=()
  local -a py_test_paths=()
  local -a js_paths=()
  local -a css_paths=()

  for path in "${OWNED_PATHS[@]}"; do
    if [[ "$path" == *.py ]]; then
      if [[ "$path" == tests/* || "$path" == */tests/* || "$(basename "$path")" == test_*.py || "$(basename "$path")" == conftest.py ]]; then
        py_test_paths+=("$AUDIT_ROOT/$path")
        py_test_count=$((py_test_count + 1))
      else
        py_app_paths+=("$AUDIT_ROOT/$path")
        py_app_count=$((py_app_count + 1))
      fi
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

  write_inventory_summary "${OWNED_PATHS[@]}"

  local pyvenv="${AUDIT_VENV:-$ROOT_DIR/venv-dnd-server}"
  if [[ ! -x "$pyvenv/bin/ruff" ]]; then
    pyvenv="$(dirname "$(command -v ruff)")/.."
  fi

  if [[ "$py_app_count" -gt 0 ]]; then
    report_command "Ruff structural diagnostics (app)" "$py_app_count" \
      "$pyvenv/bin/ruff" check "${py_app_paths[@]}" \
      --select C901,PLR,B,F401,F841 --output-format concise || tool_errors=$((tool_errors + 1))

    report_command "Radon cyclomatic complexity (app)" "$py_app_count" \
      "$pyvenv/bin/radon" cc "${py_app_paths[@]}" -s -a -n C || tool_errors=$((tool_errors + 1))

    report_command "Radon maintainability index (app)" "$py_app_count" \
      "$pyvenv/bin/radon" mi "${py_app_paths[@]}" -s -n B || tool_errors=$((tool_errors + 1))

    report_command "Vulture dead code (app)" "$py_app_count" \
      "$pyvenv/bin/vulture" "${py_app_paths[@]}" --min-confidence 80 \
      --ignore-names "traceback,exc_type,exc_val,exc_tb,kw,kwargs,args,low,high,collaborator,_*" \
      || tool_errors=$((tool_errors + 1))

    cat >"$TMP_DIR/check_py_arch.py" <<'PY'
import ast
import os
import sys
from collections import defaultdict
from pathlib import Path

root = Path(os.environ["AUDIT_ROOT"]).resolve()
files = [Path(p).resolve() for p in sys.argv[1:]]

LAYER_FORBIDDEN: dict[str, tuple[str, ...]] = {
    "app.models": ("app.repos", "app.services", "app.intelligence", "app.api"),
    "app.type_defs": ("app.repos", "app.services", "app.intelligence", "app.api"),
    "app.repos": ("app.services", "app.intelligence", "app.api"),
    "app.services": ("app.api",),
    "app.intelligence": ("app.api",),
}

def file_to_module(path: Path) -> str | None:
    try:
        rel = path.relative_to(root).with_suffix("")
    except ValueError:
        return None
    parts = list(rel.parts)
    if parts[-1] == "__init__":
        parts = parts[:-1]
    return ".".join(parts) if parts else None

modules: dict[str, Path] = {}
for f in files:
    mod = file_to_module(f)
    if mod and (mod == "app" or mod.startswith("app.")):
        modules[mod] = f

graph: dict[str, set[str]] = defaultdict(set)
layer_violations: list[str] = []

for mod, path in sorted(modules.items()):
    is_pkg = path.name == "__init__.py"
    pkg_parts = mod.split(".") if is_pkg else mod.split(".")[:-1]
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    except SyntaxError as exc:
        layer_violations.append(f"{path.relative_to(root)}:{exc.lineno}: syntax error: {exc.msg}")
        continue

    def iter_runtime_ast(node: ast.AST):
        if isinstance(node, ast.If) and (
            (isinstance(node.test, ast.Name) and node.test.id == "TYPE_CHECKING")
            or (isinstance(node.test, ast.Attribute) and node.test.attr == "TYPE_CHECKING")
        ):
            for stmt in node.orelse:
                yield from iter_runtime_ast(stmt)
            return
        yield node
        for child in ast.iter_child_nodes(node):
            yield from iter_runtime_ast(child)

    imported: list[tuple[int, str]] = []
    for node in iter_runtime_ast(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imported.append((node.lineno, alias.name))
        elif isinstance(node, ast.ImportFrom):
            if node.level > 0:
                base = pkg_parts[: max(0, len(pkg_parts) - (node.level - 1))]
                prefix = ".".join(base)
                target_base = f"{prefix}.{node.module}" if (prefix and node.module) else (prefix or node.module or "")
            else:
                target_base = node.module or ""
            if target_base:
                imported.append((node.lineno, target_base))
            for alias in node.names:
                cand = f"{target_base}.{alias.name}" if target_base else alias.name
                imported.append((node.lineno, cand))

    for lineno, target in imported:
        resolved = target
        while resolved and resolved not in modules:
            if "." not in resolved:
                resolved = ""
                break
            resolved = resolved.rsplit(".", 1)[0]
        if resolved and resolved != mod:
            graph[mod].add(resolved)

        for src_prefix, forbidden_targets in LAYER_FORBIDDEN.items():
            if mod == src_prefix or mod.startswith(f"{src_prefix}."):
                for bad in forbidden_targets:
                    if (target == bad or target.startswith(f"{bad}.")) and not (
                        target == "app.services.logger"
                        or target.startswith("app.services.logger.")
                    ):
                        layer_violations.append(
                            f"{path.relative_to(root)}:{lineno}: layer violation `{mod}` imports `{target}`"
                        )

# Find canonical cycles in app.*
cycles: set[tuple[str, ...]] = set()
visiting: list[str] = []
on_stack: dict[str, int] = {}
visited: set[str] = set()

def dfs(node: str) -> None:
    on_stack[node] = len(visiting)
    visiting.append(node)
    for nxt in sorted(graph.get(node, ())):
        if nxt in on_stack:
            cyc = visiting[on_stack[nxt]:]
            min_idx = min(range(len(cyc)), key=lambda i: cyc[i])
            canon = tuple(cyc[min_idx:] + cyc[:min_idx])
            cycles.add(canon)
        elif nxt not in visited:
            dfs(nxt)
    visiting.pop()
    del on_stack[node]
    visited.add(node)

for m in sorted(modules):
    if m not in visited:
        dfs(m)

for cyc in sorted(cycles):
    print("circular dependency: " + " -> ".join((*cyc, cyc[0])))
for v in sorted(set(layer_violations)):
    print(v)

if cycles or layer_violations:
    sys.exit(1)
print(f"Checked {len(modules)} app modules: 0 circular dependencies, 0 layer boundary violations.")
PY

    report_command "Python architecture boundaries (app)" "$py_app_count" \
      env AUDIT_ROOT="$AUDIT_ROOT" python3 "$TMP_DIR/check_py_arch.py" "${py_app_paths[@]}" \
      || tool_errors=$((tool_errors + 1))
  fi

  if [[ "$py_test_count" -gt 0 ]]; then
    report_command "Ruff test hygiene" "$py_test_count" \
      "$pyvenv/bin/ruff" check "${py_test_paths[@]}" \
      --select B,F401,F841,PT --output-format concise || tool_errors=$((tool_errors + 1))
  fi

  if [[ "$py_app_count" -gt 0 ]]; then
    local coverage_file="${AUDIT_COVERAGE_FILE:-$AUDIT_ROOT/coverage.json}"
    local mutmut_file="${AUDIT_MUTMUT_FILE:-$AUDIT_ROOT/mutmut.txt}"
    local mutmut_stats="${AUDIT_MUTMUT_STATS:-$AUDIT_ROOT/mutmut-stats.json}"

    report_command "Python test protection evidence" "$py_app_count" \
      env \
        AUDIT_ROOT="$AUDIT_ROOT" \
        AUDIT_COVERAGE_FILE="$coverage_file" \
        AUDIT_MUTMUT_FILE="$mutmut_file" \
        AUDIT_MUTMUT_STATS="$mutmut_stats" \
        python3 "$SCRIPT_DIR/audit_test_evidence.py" \
        "${py_app_paths[@]}" \
      || tool_errors=$((tool_errors + 1))
  fi


  if [[ "$js_count" -gt 0 ]]; then
    cat >"$TMP_DIR/biome.json" <<'EOF'
{
  "$schema": "https://biomejs.dev/schemas/1.9.4/schema.json",
  "files": {
    "ignore": ["node_modules/**", "dist/**", "build/**", "output/**"]
  },
  "css": {
    "linter": { "enabled": false }
  },
  "linter": {
    "enabled": true,
    "rules": {
      "recommended": false,
      "complexity": { "noExcessiveCognitiveComplexity": "warn" },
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
    { name: "no-circular", severity: "error", from: {}, to: { circular: true } },
    {
      name: "no-orphans",
      severity: "warn",
      from: {
        orphan: true,
        pathNot: [
          "(^|/)main\\.(t|j)sx?$",
          "(^|/)test-setup\\.(t|j)sx?$",
          "(^|/)vite\\.config\\.(t|j)sx?$",
          "\\.d\\.ts$",
          "\\.(test|spec)\\.(t|j)sx?$"
        ]
      },
      to: {}
    },
    {
      name: "shared-no-feature-imports",
      severity: "error",
      from: { path: "(^|/)src/shared/" },
      to: { path: "(^|/)src/(features/|App\\.tsx$)" }
    }
  ],
  options: {
    doNotFollow: { path: "node_modules" },
    tsPreCompilationDeps: true,
    enhancedResolveOptions: {
      extensions: [".ts", ".tsx", ".mts", ".cts", ".js", ".jsx", ".mjs", ".cjs", ".json"]
    }
  }
};
EOF
    report_command "Biome frontend diagnostics" "$js_count" \
      bash -c 'cd "$1" && shift && npx --yes @biomejs/biome@1.9.4 lint --config-path="$1" --max-diagnostics=500 "${@:2}"' \
      bash "$AUDIT_ROOT/frontend" "$TMP_DIR" "${js_paths[@]}" \
      || tool_errors=$((tool_errors + 1))

    report_command "Dependency-cruiser frontend graph" "$js_count" \
      bash -c 'cd "$1" && shift && npx --yes dependency-cruiser@16.10.0 "${@:2}" --config "$1" --ts-config tsconfig.app.json --output-type err-long' \
      bash "$AUDIT_ROOT/frontend" "$TMP_DIR/dependency-cruiser.cjs" "${js_paths[@]}" \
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
  audit_css_wallace "${css_paths[@]}" \
  || tool_errors=$((tool_errors + 1))

    report_command "Stylelint stylesheet diagnostics" "$css_count" \
      bash -c 'cd "$1" && shift && npx --yes stylelint@16.20.0 "${@:2}" --config "$1"' \
      bash "$AUDIT_ROOT/frontend" "$TMP_DIR/stylelint.config.cjs" "${css_paths[@]}" \
      || tool_errors=$((tool_errors + 1))
  fi

  report_command "JSCPD duplication" "$total_count" \
    bash -c 'cd "$1" && shift && npx --yes jscpd@4.0.5 "$@" --min-lines 10 --min-tokens 50 --reporters console' \
    bash "$AUDIT_ROOT" "${OWNED_PATHS[@]}" || tool_errors=$((tool_errors + 1))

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
      AUDIT_SCRIPT_PATH="${BASH_SOURCE[0]}" AUDIT_SCRIPT_DIR="$SCRIPT_DIR" scope_metrics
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

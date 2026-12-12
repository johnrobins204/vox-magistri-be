#!/usr/bin/env bash
set -uo pipefail

REPORT_FILE="codebase_audit_report.md"
TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

echo "Running deterministic architecture & implementation audit..."
echo "Temporary tools directory: $TMP_DIR"

section() {
  {
    echo ""
    echo "## $1"
    echo ""
  } >> "$REPORT_FILE"
}

run_block() {
  local lang="${1:-text}"
  echo '```'"$lang" >> "$REPORT_FILE"
  cat >> "$REPORT_FILE"
  echo '```' >> "$REPORT_FILE"
  echo "" >> "$REPORT_FILE"
}

# Initialize Report
cat <<EOF > "$REPORT_FILE"
# Deterministic Codebase Audit Report
- **Generated:** $(date -u +"%Y-%m-%d %H:%M:%S UTC")
- **Root:** $(basename "$(pwd)")
EOF

# ==============================================================================
# 0. REPOSITORY TOPOLOGY & STACK INVENTORY
# ==============================================================================
echo "[1/5] Scanning repository structure and file counts..."
section "0. Repository Topology & Stack Inventory"

{
  echo "=== File Counts & Line Counts by Extension ==="
  find . -type f \
    -not -path '*/.git/*' \
    -not -path '*/node_modules/*' \
    -not -path '*/.venv/*' \
    -not -path '*/venv/*' \
    -not -path '*/env/*' \
    -not -path '*/__pycache__/*' \
    -not -path '*/htmlcov/*' \
    -not -path '*/dist/*' \
    -not -path '*/build/*' \
    -not -path '*/.next/*' \
    \( -name "*.py" -o -name "*.js" -o -name "*.jsx" -o -name "*.ts" -o -name "*.tsx" -o -name "*.css" -o -name "*.scss" \) \
    -exec wc -l {} + 2>/dev/null | awk '
      !/ total$/ {
        n = split($2, a, ".");
        ext = "." a[n];
        files[ext]++;
        lines[ext] += $1;
        total_f++;
        total_l += $1;
      }
      END {
        printf "%-10s %10s %12s\n", "Extension", "Files", "Lines";
        for (e in files) printf "%-10s %10d %12d\n", e, files[e], lines[e];
        printf "%-10s %10d %12d\n", "TOTAL", total_f, total_l;
      }'

  echo ""
  echo "=== Directory Structure (Depth 3) ==="
  find . -maxdepth 3 -type d \
    -not -path '*/.git*' \
    -not -path '*/node_modules*' \
    -not -path '*/.venv*' \
    -not -path '*/venv*' \
    -not -path '*/env*' \
    -not -path '*/__pycache__*' \
    -not -path '*/dist*' \
    -not -path '*/build*' \
    -not -path '*/.next*' | sort

  echo ""
  echo "=== Detected Config & Manifest Files ==="
  find . -maxdepth 3 -type f \
    -not -path '*/node_modules/*' \
    -not -path '*/.venv/*' \
    -not -path '*/venv/*' \
    \( -name "pyproject.toml" -o -name "requirements*.txt" -o -name "setup.py" \
       -o -name "package.json" -o -name "tsconfig*.json" -o -name "vite.config.*" \
       -o -name "next.config.*" -o -name "tach.toml" -o -name ".importlinter" \
       -o -name ".dependency-cruiser.*" -o -name "Dockerfile*" -o -name "docker-compose*" \) | sort
} 2>&1 | run_block "text"

# ==============================================================================
# 1. PYTHON ARCHITECTURE & IMPLEMENTATION HEALTH
# ==============================================================================
PY_COUNT=$(find . -type f -name "*.py" \
  -not -path '*/node_modules/*' -not -path '*/.venv/*' -not -path '*/venv/*' -not -path '*/env/*' | wc -l | tr -d ' ')

if [ "$PY_COUNT" -gt 0 ]; then
  echo "[2/5] Analyzing Python ($PY_COUNT files)..."
  section "1. Python Architecture & Implementation"

  if command -v uv >/dev/null 2>&1; then
    uv venv "$TMP_DIR/pyvenv" -q
    uv pip install --python "$TMP_DIR/pyvenv/bin/python" -q ruff radon vulture
  else
    python3 -m venv "$TMP_DIR/pyvenv"
    "$TMP_DIR/pyvenv/bin/pip" install -q ruff radon vulture
  fi
  PYBIN="$TMP_DIR/pyvenv/bin"

  # 1A. Python AST Internal Dependency & Cycle Analyzer
  cat <<'PYEOF' > "$TMP_DIR/py_arch.py"
import ast
import os
from collections import defaultdict

IGNORE_DIRS = {".git", "node_modules", ".venv", "venv", "env", "__pycache__", "dist", "build", ".next"}

py_files = {}
for root, dirs, files in os.walk("."):
    dirs[:] = [d for d in dirs if d not in IGNORE_DIRS]
    for f in files:
        if f.endswith(".py"):
            rel = os.path.relpath(os.path.join(root, f), ".")
            mod = rel[:-3].replace(os.sep, ".")
            if mod.endswith(".__init__"):
                mod = mod[:-9]
            py_files[mod] = rel

edges = defaultdict(set)
in_degree = defaultdict(int)

for mod, rel in py_files.items():
    try:
        with open(rel, "r", encoding="utf-8", errors="ignore") as fh:
            tree = ast.parse(fh.read(), filename=rel)
    except Exception:
        continue

    pkg_parts = mod.split(".")[:-1] if not rel.endswith("__init__.py") else mod.split(".")
    for node in ast.walk(tree):
        targets = []
        if isinstance(node, ast.Import):
            targets = [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            if node.level > 0:
                base = pkg_parts[:max(0, len(pkg_parts) - (node.level - 1))]
                if node.module:
                    base.append(node.module)
                targets = [".".join(base)]
            elif node.module:
                targets = [node.module]

        for t in targets:
            for candidate in py_files:
                if candidate != mod and (t == candidate or t.startswith(candidate + ".")):
                    if candidate not in edges[mod]:
                        edges[mod].add(candidate)
                        in_degree[candidate] += 1

print("=== Python Internal Module Coupling (Top 20 by Total Degree) ===")
all_mods = sorted(py_files.keys(), key=lambda m: (in_degree[m] + len(edges[m])), reverse=True)
print(f"{'Module':<50} {'Fan-In':>7} {'Fan-Out':>8}")
for m in all_mods[:20]:
    if in_degree[m] > 0 or len(edges[m]) > 0:
        print(f"{m:<50} {in_degree[m]:>7} {len(edges[m]):>8}")

visited, stack, cycles = set(), [], []
def dfs(node):
    visited.add(node)
    stack.append(node)
    for nbr in sorted(edges.get(node, [])):
        if nbr not in visited:
            dfs(nbr)
        elif nbr in stack:
            idx = stack.index(nbr)
            cycle = " -> ".join(stack[idx:] + [nbr])
            if cycle not in cycles:
                cycles.append(cycle)
    stack.pop()

for m in sorted(py_files.keys()):
    if m not in visited:
        dfs(m)

print(f"\n=== Python Circular Import Cycles ({len(cycles)} detected) ===")
for c in cycles[:25]:
    print("CYCLE:", c)
PYEOF

  "$PYBIN/python" "$TMP_DIR/py_arch.py" 2>&1 | run_block "text"

  # 1B. Radon Cyclomatic Complexity & Maintainability Index
  {
    echo "=== Radon Cyclomatic Complexity (Grade C or worse + Average) ==="
    "$PYBIN/radon" cc . -s -a -n C --exclude "node_modules/*,.venv/*,venv/*,env/*,dist/*,build/*" | head -n 100
    echo ""
    echo "=== Radon Maintainability Index (Grade B/C: Score < 20) ==="
    "$PYBIN/radon" mi . -s -n B --exclude "node_modules/*,.venv/*,venv/*,env/*,dist/*,build/*" | head -n 80
  } 2>&1 | run_block "text"

  # 1C. Ruff Structural, Complexity & Unused Code Checks
  {
    echo "=== Ruff Structural & Complexity Diagnostics (C901, PLR, B, F401, F841) ==="
    "$PYBIN/ruff" check . --select C901,PLR,B,F401,F841 --output-format concise \
      --exclude ".git,.venv,venv,env,node_modules,dist,build,__pycache__" | head -n 120
  } 2>&1 | run_block "text"

  # 1D. Vulture Dead Code
  {
    echo "=== Vulture Dead Code (>= 80% confidence) ==="
    "$PYBIN/vulture" . --min-confidence 80 \
      --exclude ".git,node_modules,.venv,venv,env,dist,build,__pycache__" | head -n 80
  } 2>&1 | run_block "text"
else
  echo "[2/5] No Python files found, skipping Python section."
fi

# ==============================================================================
# 2. REACT / TYPESCRIPT / JAVASCRIPT ARCHITECTURE & HEALTH
# ==============================================================================
JS_COUNT=$(find . -type f \( -name "*.js" -o -name "*.jsx" -o -name "*.ts" -o -name "*.tsx" \) \
  -not -path '*/node_modules/*' -not -path '*/.venv/*' -not -path '*/venv/*' -not -path '*/env/*' \
  -not -path '*/htmlcov/*' -not -path '*/dist/*' -not -path '*/build/*' -not -path '*/.next/*' | wc -l | tr -d ' ')

if [ "$JS_COUNT" -gt 0 ]; then
  echo "[3/5] Analyzing React / JS / TS ($JS_COUNT files)..."
  section "2. React / TypeScript / JavaScript Architecture & Health"

  FE_DIR="."
  for candidate in "frontend/src" "client/src" "web/src" "src" "app" "frontend" "client"; do
    if [ -d "$candidate" ]; then
      FE_DIR="$candidate"
      break
    fi
  done

  if [ -f "tsconfig.json" ]; then
    {
      echo "=== TypeScript Compiler Check (tsc --noEmit) ==="
      npx --yes tsc --noEmit --pretty false 2>&1 | head -n 80
    } | run_block "text"
  fi

  if [ -f "package.json" ]; then
    {
      echo "=== Knip (Unused Files, Exports & Dependencies) ==="
      npx --yes knip --no-progress 2>&1 | head -n 120
    } | run_block "text"
  fi

  {
    echo "=== Madge Circular Dependencies ($FE_DIR) ==="
    npx --yes madge --circular --extensions ts,tsx,js,jsx --exclude '(\.venv|venv|env|node_modules|dist|build|\.next)' "$FE_DIR" 2>&1 | head -n 80
    echo ""
    echo "=== Madge Orphan Modules ($FE_DIR) ==="
    npx --yes madge --orphans --extensions ts,tsx,js,jsx --exclude '(\.venv|venv|env|node_modules|dist|build|\.next)' "$FE_DIR" 2>&1 | head -n 80
  } | run_block "text"

  cat <<'DCEOF' > "$TMP_DIR/depcruise.cjs"
module.exports = {
  forbidden: [
    {
      name: "no-circular",
      severity: "error",
      from: {},
      to: { circular: true }
    },
    {
      name: "no-orphans",
      severity: "warn",
      from: {
        orphan: true,
        pathNot: ["(^|/)\\.[^/]+", "\\.(d\\.ts|test\\.|spec\\.|stories\\.)"]
      },
      to: {}
    }
  ],
  options: {
    doNotFollow: { path: "node_modules" },
    tsPreCompilationDeps: true
  }
};
DCEOF

  {
    echo "=== Dependency-Cruiser Boundary & Graph Check ($FE_DIR) ==="
    npx --yes dependency-cruiser "$FE_DIR" \
      --config "$TMP_DIR/depcruise.cjs" \
      --exclude "(node_modules|\.venv|venv|env|dist|build|\.next)" \
      --output-type err-long 2>&1 | head -n 100
  } | run_block "text"

  cat <<'BIOMEEOF' > "$TMP_DIR/biome.json"
{
  "$schema": "https://biomejs.dev/schemas/1.9.4/schema.json",
  "files": {
    "ignore": ["node_modules/**", "dist/**", "build/**", ".next/**", ".venv/**", "venv/**", "env/**", "htmlcov/**"]
  },
  "linter": {
    "enabled": true,
    "rules": {
      "recommended": false,
      "complexity": {
        "noExcessiveCognitiveComplexity": "warn"
      },
      "correctness": {
        "useExhaustiveDependencies": "warn",
        "noUnusedVariables": "warn"
      }
    }
  }
}
BIOMEEOF

  {
    echo "=== Biome Cognitive Complexity & React Hooks Audit ($FE_DIR) ==="
    npx --yes @biomejs/biome lint --config-path="$TMP_DIR" --max-diagnostics=80 "$FE_DIR" 2>&1 | head -n 120
  } | run_block "text"
else
  echo "[3/5] No project JS/TS/React files found, skipping frontend section."
fi

# ==============================================================================
# 3. CSS & STYLING ARCHITECTURE
# ==============================================================================
CSS_COUNT=$(find . -type f -name "*.css" \
  -not -path '*/node_modules/*' -not -path '*/.venv/*' -not -path '*/venv/*' -not -path '*/env/*' \
  -not -path '*/htmlcov/*' -not -path '*/dist/*' -not -path '*/build/*' -not -path '*/.next/*' | wc -l | tr -d ' ')

if [ "$CSS_COUNT" -gt 0 ]; then
  echo "[4/5] Analyzing CSS ($CSS_COUNT files)..."
  section "3. CSS & Styling Architecture"

  find . -type f -name "*.css" \
    -not -path '*/node_modules/*' -not -path '*/.venv/*' -not -path '*/venv/*' -not -path '*/env/*' \
    -not -path '*/htmlcov/*' -not -path '*/dist/*' -not -path '*/build/*' -not -path '*/.next/*' \
    -exec cat {} + > "$TMP_DIR/combined.css"

  {
    echo "=== Project Wallace Stylesheet Complexity & Design Token Metrics ==="
    npx --yes wallace-cli "$TMP_DIR/combined.css" 2>&1 | head -n 100
  } | run_block "text"

  cat <<'SLEOF' > "$TMP_DIR/stylelint.config.cjs"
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
SLEOF

  {
    echo "=== Stylelint Specificity, Nesting & !important Violations ==="
    npx --yes stylelint "**/*.css" \
      --config "$TMP_DIR/stylelint.config.cjs" \
      --ignore-pattern "**/node_modules/**" \
      --ignore-pattern "**/.venv/**" \
      --ignore-pattern "**/venv/**" \
      --ignore-pattern "**/env/**" \
      --ignore-pattern "**/htmlcov/**" \
      --ignore-pattern "**/dist/**" \
      --ignore-pattern "**/build/**" \
      --ignore-pattern "**/.next/**" \
      --formatter compact 2>&1 | head -n 100
  } | run_block "text"
else
  echo "[4/5] No project CSS files found, skipping CSS section."
fi

# ==============================================================================
# 4. CROSS-LANGUAGE DUPLICATION & GIT TEMPORAL COUPLING
# ==============================================================================
echo "[5/5] Running cross-repo duplication and git history diagnostics..."
section "4. Cross-Language Duplication & Git Architecture Signals"

{
  echo "=== JSCPD Cross-Language Copy-Paste Duplication ==="
  npx --yes jscpd . \
    --ignore "**/node_modules/**,**/.venv/**,**/venv/**,**/env/**,**/htmlcov/**,**/dist/**,**/build/**,**/.next/**,**/.git/**,**/__pycache__/**" \
    --min-lines 10 \
    --min-tokens 50 \
    --reporters console 2>&1 | tail -n 100
} | run_block "text"

if [ -d ".git" ]; then
  {
    echo "=== Git Churn Hotspots (Top 25 Most Modified Files, Last 200 Commits) ==="
    git log -n 200 --pretty=format: --name-only | grep -v '^$' | sort | uniq -c | sort -rn | head -n 25

    echo ""
    echo "=== Git Temporal Coupling (Top 20 Co-Changing File Pairs, Last 200 Commits) ==="
    git log -n 200 --pretty=format:"---COMMIT---" --name-only | awk '
      /^---COMMIT---$/ {
        if (n > 1 && n <= 15) {
          for (i = 1; i < n; i++) {
            for (j = i + 1; j <= n; j++) {
              a = files[i]; b = files[j];
              if (a > b) { tmp = a; a = b; b = tmp; }
              pair[a "  <-->  " b]++;
            }
          }
        }
        delete files; n = 0; next;
      }
      NF > 0 { files[++n] = $0; }
      END {
        for (p in pair) if (pair[p] >= 3) printf "%4d commits: %s\n", pair[p], p;
      }' | sort -rn | head -n 20
  } 2>&1 | run_block "text"
fi

echo ""
echo "Audit complete! Report saved to: $REPORT_FILE ($(du -h "$REPORT_FILE" | cut -f1))"

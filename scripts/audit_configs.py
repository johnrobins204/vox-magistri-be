"""Embedded tool configurations for scripts/audit.py."""

BIOME_CONFIG = {
    "$schema": "https://biomejs.dev/schemas/1.9.4/schema.json",
    "files": {"ignore": ["node_modules/**", "dist/**", "build/**", "output/**"]},
    "css": {"linter": {"enabled": False}},
    "linter": {
        "enabled": True,
        "rules": {
            "recommended": False,
            "complexity": {"noExcessiveCognitiveComplexity": "warn"},
            "correctness": {"useExhaustiveDependencies": "warn", "noUnusedVariables": "warn"},
        },
    },
}

DEPCRUISER_CONFIG = """module.exports = {
  forbidden: [
    { name: "no-circular", severity: "error", from: {}, to: { circular: true } },
    {
      name: "no-orphans", severity: "warn",
      from: { orphan: true, pathNot: ["(^|/)main\\\\.(t|j)sx?$", "(^|/)test-setup\\\\.(t|j)sx?$", "(^|/)vite\\\\.config\\\\.(t|j)sx?$", "\\\\.d\\\\.ts$", "\\\\.(test|spec)\\\\.(t|j)sx?$"] },
      to: {}
    },
    { name: "shared-no-feature-imports", severity: "error", from: { path: "(^|/)src/shared/" }, to: { path: "(^|/)src/(features/|App\\\\.tsx$)" } }
  ],
  options: {
    doNotFollow: { path: "node_modules" },
    tsPreCompilationDeps: true,
    enhancedResolveOptions: { extensions: [".ts", ".tsx", ".mts", ".cts", ".js", ".jsx", ".mjs", ".cjs", ".json"] }
  }
};
"""

STYLELINT_CONFIG = """module.exports = {
  rules: {
    "declaration-no-important": true,
    "selector-max-specificity": "0,3,0",
    "max-nesting-depth": 3,
    "no-descending-specificity": true,
    "declaration-block-no-duplicate-properties": true,
    "color-no-invalid-hex": true
  }
};
"""

"""Python architecture boundary and cycle checks."""

from __future__ import annotations

import ast
from collections import defaultdict
from pathlib import Path

LAYER_FORBIDDEN: dict[str, tuple[str, ...]] = {
    "app.models": ("app.repos", "app.services", "app.intelligence", "app.api"),
    "app.type_defs": ("app.repos", "app.services", "app.intelligence", "app.api"),
    "app.repos": ("app.services", "app.intelligence", "app.api"),
    "app.services": ("app.api",),
    "app.intelligence": ("app.api",),
}


def _is_type_checking_if(node: ast.AST) -> bool:
    if not isinstance(node, ast.If):
        return False
    return (
        (isinstance(node.test, ast.Name) and node.test.id == "TYPE_CHECKING")
        or (isinstance(node.test, ast.Attribute) and node.test.attr == "TYPE_CHECKING")
    )


def _iter_runtime_nodes(node: ast.AST):
    if _is_type_checking_if(node):
        for stmt in node.orelse:
            yield from _iter_runtime_nodes(stmt)
        return
    yield node
    for child in ast.iter_child_nodes(node):
        yield from _iter_runtime_nodes(child)


def _collect_app_modules(py_files: list[str], audit_root: Path) -> dict[str, Path]:
    modules: dict[str, Path] = {}
    for p_str in py_files:
        p = Path(p_str).resolve()
        try:
            rel = p.relative_to(audit_root).with_suffix("")
        except ValueError:
            continue
        parts = list(rel.parts[:-1] if rel.name == "__init__" else rel.parts)
        mod = ".".join(parts)
        if mod == "app" or mod.startswith("app."):
            modules[mod] = p
    return modules


def _import_from_targets(node: ast.ImportFrom, pkg_parts: list[str]) -> list[tuple[int, str]]:
    prefix = ".".join(pkg_parts[: max(0, len(pkg_parts) - (node.level - 1))]) if node.level > 0 else ""
    parts = [p for p in (prefix, node.module or "") if p]
    base = ".".join(parts)
    targets = [(node.lineno, base)] if base else []
    targets.extend((node.lineno, f"{base}.{a.name}" if base else a.name) for a in node.names)
    return targets


def _extract_imports(tree: ast.AST, pkg_parts: list[str]) -> list[tuple[int, str]]:
    found: list[tuple[int, str]] = []
    for node in _iter_runtime_nodes(tree):
        if isinstance(node, ast.Import):
            found.extend((node.lineno, a.name) for a in node.names)
        elif isinstance(node, ast.ImportFrom):
            found.extend(_import_from_targets(node, pkg_parts))
    return found


def _layer_violations(mod: str, rel_path: Path, imports: list[tuple[int, str]]) -> list[str]:
    bad_targets = [
        bad for src_prefix, targets in LAYER_FORBIDDEN.items()
        if mod == src_prefix or mod.startswith(f"{src_prefix}.")
        for bad in targets
    ]
    return [
        f"{rel_path}:{lineno}: layer violation `{mod}` imports `{target}`"
        for lineno, target in imports
        if not target.startswith("app.services.logger")
        and any(target == bad or target.startswith(f"{bad}.") for bad in bad_targets)
    ]


def _find_cycles(graph: dict[str, set[str]], nodes: list[str]) -> list[str]:
    cycles: set[tuple[str, ...]] = set()
    stack: list[str] = []
    on_stack: dict[str, int] = {}
    visited: set[str] = set()

    def dfs(node: str) -> None:
        on_stack[node] = len(stack)
        stack.append(node)
        for nxt in sorted(graph.get(node, ())):
            if nxt in on_stack:
                cyc = stack[on_stack[nxt]:]
                idx = min(range(len(cyc)), key=lambda i: cyc[i])
                cycles.add(tuple(cyc[idx:] + cyc[:idx]))
            elif nxt not in visited:
                dfs(nxt)
        stack.pop()
        del on_stack[node]
        visited.add(node)

    for m in nodes:
        if m not in visited:
            dfs(m)
    return ["circular dependency: " + " -> ".join((*c, c[0])) for c in sorted(cycles)]


def _resolve_module(target: str, modules: dict[str, Path]) -> str:
    resolved = target
    while resolved and resolved not in modules:
        resolved = resolved.rsplit(".", 1)[0] if "." in resolved else ""
    return resolved


def check_py_arch(py_files: list[str], audit_root: Path) -> tuple[bool, str]:
    modules = _collect_app_modules(py_files, audit_root)
    graph: dict[str, set[str]] = defaultdict(set)
    violations: list[str] = []

    for mod, path in sorted(modules.items()):
        rel = path.relative_to(audit_root)
        try:
            tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        except SyntaxError as exc:
            violations.append(f"{rel}:{exc.lineno}: syntax error: {exc.msg}")
            continue
        pkg_parts = mod.split(".") if path.name == "__init__.py" else mod.split(".")[:-1]
        imports = _extract_imports(tree, pkg_parts)
        for _, target in imports:
            resolved = _resolve_module(target, modules)
            if resolved and resolved != mod:
                graph[mod].add(resolved)
        violations.extend(_layer_violations(mod, rel, imports))

    out = _find_cycles(graph, sorted(modules)) + sorted(set(violations))
    if out:
        return True, "\n".join(out)
    return True, f"Checked {len(modules)} app modules: 0 circular dependencies, 0 layer boundary violations."

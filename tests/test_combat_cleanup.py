import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_duplicate_combat_modules_are_removed():
    character_dir = ROOT / "app" / "models" / "character"

    assert not (character_dir / "combat.py").exists()
    assert not (character_dir / "effects.py").exists()


def test_no_code_imports_removed_combat_modules():
    for root in (ROOT / "app", ROOT / "tests", ROOT / "scripts"):
        for path in root.rglob("*.py"):
            for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"), filename=str(path))):
                if isinstance(node, ast.ImportFrom):
                    assert node.module not in {
                        "app.models.character.combat",
                        "app.models.character.effects",
                    }

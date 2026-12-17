from pathlib import Path
from subprocess import run

ROOT = Path(__file__).resolve().parents[2]


def test_playboard_persistent_zone_contract():
    app = (ROOT / "frontend/src/App.tsx").read_text()
    character = (
        ROOT / "frontend/src/features/character-builder/CharacterPanel.tsx"
    ).read_text()
    css = "\n".join(path.read_text() for path in (ROOT / "frontend/src").rglob("*.css"))

    assert 'id="game-table"' in app
    assert 'aria-label="Game Table"' in app
    assert 'className="zone-heading">Game Table</h2>' in app
    assert 'id="hero-party"' in character
    assert 'aria-label="Hero & Party"' in character
    assert ">Hero & Party</h2>" in character
    assert 'id="game-tools"' in app
    assert 'aria-label="Game Tools"' in app
    assert "<h2>Game Tools</h2>" in app
    assert 'className="panel right-rail"' in app
    assert ".right-rail {" in css
    assert ".board-grid" in css
    assert 'grid-template-areas: "hero table tools"' in css
    assert '"table"' in css
    assert '"hero"' in css
    assert '"tools"' in css


def test_playboard_source_and_desktop_responsive_order():
    app = (ROOT / "frontend/src/App.tsx").read_text()
    css = "\n".join(path.read_text() for path in (ROOT / "frontend/src").rglob("*.css"))

    table_at = app.index('id="game-table"')
    hero_at = app.index("<CharacterPanel")
    tools_at = app.index('id="game-tools"')
    assert table_at < hero_at < tools_at

    assert "@media (max-width: 1080px)" in css
    assert '"table"' in css
    assert '"hero"' in css
    assert '"tools"' in css
    assert "Game Table" in app


def test_playboard_frontend_build():
    result = run(
        ["npm", "run", "build"],
        cwd=ROOT / "frontend",
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_game_tools_duplicate_tray_is_fully_removed():
    app = (ROOT / "frontend/src/App.tsx").read_text()
    tray = ROOT / "frontend/src/features/combat/DiceTray.tsx"
    css = "\n".join(path.read_text() for path in (ROOT / "frontend/src").rglob("*.css"))

    assert not tray.exists()
    assert "DiceTray" not in app
    assert "dice-tray" not in css
    assert "dice-grid" not in css
    assert "attack-roll" not in css
    assert "attack-row" not in css


def test_game_tools_duplicate_wiring_is_removed():
    app = (ROOT / "frontend/src/App.tsx").read_text()

    assert "getWeapons" not in app
    assert "setWeapons" not in app
    assert "Weapon[]" not in app
    assert "rollDice" not in app
    assert "const attack" not in app
    assert "/roll " not in app
    assert "/attack " not in app
    assert "<DiceTray" not in app


def test_game_tools_rejects_moved_or_redecorated_tray_equivalent():
    app = (ROOT / "frontend/src/App.tsx").read_text()
    css = "\n".join(path.read_text() for path in (ROOT / "frontend/src").rglob("*.css"))

    for duplicate_name in (
        "DiceTray",
        "dice-tray",
        "dice-grid",
        "tray-steppers",
        "fate-buttons",
        "custom-roll",
        "attack-roll",
        "attack-row",
    ):
        assert duplicate_name not in app
        assert duplicate_name not in css


def test_slash_discovery_and_selection_flow_reaches_roll_and_attack():
    composer = (ROOT / "frontend/src/features/session/Composer.tsx").read_text() + "\n" + (ROOT / "frontend/src/features/session/useComposer.ts").read_text()
    picker = (ROOT / "frontend/src/features/session/components/SlashPicker.tsx").read_text()
    slash = (ROOT / "frontend/src/features/session/slash.ts").read_text()
    roll_tool = (ROOT / "app/intelligence/tools/roll.py").read_text()
    attack_tool = (ROOT / "app/intelligence/tools/attack.py").read_text()

    assert "getTools" in composer
    assert "SlashPicker" in composer
    assert "applyToolSelection" in composer
    assert "onMouseDown" in picker
    assert "onSelect(tool)" in picker
    assert "return `/${tool.name} `" in slash
    assert "filterTools" in slash
    assert 'NAME = "roll"' in roll_tool
    assert 'NAME = "attack"' in attack_tool


def test_game_tools_retains_unique_combat_tracker_behavior():
    app = (ROOT / "frontend/src/App.tsx").read_text()
    tracker = "\n".join(p.read_text() for p in (ROOT / "frontend/src/features/combat").rglob("*.tsx"))
    encounter_tool = (ROOT / "app/intelligence/tools/encounter.py").read_text()

    assert "CombatTracker" in app
    assert 'id="game-tools"' in app
    assert "Start encounter" in tracker
    assert "Add active hero" in tracker
    assert "Participant name" in tracker
    assert "Initiative" in tracker or "initiative" in tracker
    assert "HP" in tracker
    assert "conditions" in tracker
    assert "Next turn" in tracker
    assert "End" in tracker
    assert "onCharacterUpdate" in tracker

    assert 'NAME = "encounter"' in encounter_tool
    assert "session_id" not in encounter_tool
    assert "app.services" not in encounter_tool
    assert "get_character" not in encounter_tool
    assert "startEncounter" not in encounter_tool


def test_contextual_combat_fills_flexible_game_tools_workspace():
    css = "\n".join(path.read_text() for path in (ROOT / "frontend/src").rglob("*.css"))
    app = (ROOT / "frontend/src/App.tsx").read_text()

    assert "48vh" not in css
    assert ".combat-tracker" in css
    assert ".game-tools-workspace" in css
    assert "grid-template-rows: auto minmax(0, 1fr)" in css
    assert 'id="game-tools"' in app
    assert 'aria-label="Game Tools"' in app


def test_wp4_independent_rail_overflow_and_short_viewports():
    css = "\n".join(path.read_text() for path in (ROOT / "frontend/src").rglob("*.css"))
    app = (ROOT / "frontend/src/App.tsx").read_text()

    assert ".campaign-explorer-controller" in css
    assert ".campaign-explorer" in css
    assert ".campaign-note-editor" in css
    assert ".reference-browser" in css
    assert ".combat-tracker" in css
    assert "overflow: auto" in css
    assert "overflow-x: hidden" in css
    assert "@media (max-height:" in css
    assert "@media (max-width: 1080px)" in css

    table_at = app.index('id="game-table"')
    hero_at = app.index("<CharacterPanel")
    tools_at = app.index('id="game-tools"')
    assert table_at < hero_at < tools_at

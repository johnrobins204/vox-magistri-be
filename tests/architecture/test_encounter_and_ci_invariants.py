from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_wp1_copilot_instruction_replacement_and_ci():
    instructions = (ROOT / ".github" / "copilot-instructions.md").read_text()
    assert "React client is in `frontend/` within this repository" in instructions
    assert not (ROOT / ".github" / "instructions" / "copilot-instructions.instructions.md").exists()

    workflow = (ROOT / ".github" / "workflows" / "ci.yml").read_text()
    assert "actions/setup-node@" in workflow
    assert "cache: npm" in workflow
    assert "cache-dependency-path: frontend/package-lock.json" in workflow
    assert "working-directory: frontend" in workflow
    assert workflow.count("npm ci") == 1
    assert workflow.count("npm run build") == 1


def test_wp2_encounter_load_state():
    api = (ROOT / "frontend" / "src" / "shared" / "lib" / "api.ts").read_text()
    assert "Promise<Encounter | null>" in api
    assert "response.status === 404" in api

    tracker_hook = (ROOT / "frontend" / "src" / "features" / "combat" / "useCombat.ts").read_text()
    tracker_view = (ROOT / "frontend" / "src" / "features" / "combat" / "CombatTracker.tsx").read_text()
    assert "loadState" in tracker_hook
    assert "Retry" in tracker_view
    assert 'setLoadState("pending")' in tracker_hook
    assert 'setLoadState("error")' in tracker_hook

    css = "\n".join(path.read_text() for path in (ROOT / "frontend/src").rglob("*.css"))
    assert ".combat-load-error" in css


def test_wp3_optional_active_hero_exact_id():
    roster = (ROOT / "frontend" / "src" / "shared" / "lib" / "roster.ts").read_text()
    assert "roster.find((c) => c.id === activeId)" in roster
    assert "return found ?? PLACEHOLDER_CHARACTER" in roster
    assert "return roster.find((c) => c.id === activeId) ?? null" in roster

    roster_hook = (
        ROOT / "frontend" / "src" / "features" / "campaign-browser" / "useCampaignRoster.ts"
    ).read_text()
    assert "sendableHero(roster, activeCharacterId)" in roster_hook
    assert "const nextRoster = removeCharacter(roster, id)" in roster_hook
    assert "Start a new tale without a hero?" in roster_hook

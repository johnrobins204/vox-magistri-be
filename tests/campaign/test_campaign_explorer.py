from pathlib import Path
from subprocess import run

ROOT = Path(__file__).resolve().parents[2]


def test_campaign_explorer_controller_is_mounted_once_under_game_tools():
    app = (ROOT / "frontend/src/App.tsx").read_text()

    assert app.count("<CampaignExplorer") == 1
    assert 'id="game-tools"' in app
    assert 'aria-label="Game Tools"' in app
    assert "<h2>Game Tools</h2>" in app
    assert "campaign-explorer" in app


def test_campaign_explorer_builder_has_typed_dynamic_grouping():
    source = (ROOT / "frontend/src/features/campaign-browser/types.ts").read_text() + "\n" + (ROOT / "frontend/src/features/campaign-browser/campaignBrowserLogic.ts").read_text()

    assert "type ExplorerNode" in source
    assert ('kind: "section"' in source or "kind: 'section'" in source)
    assert ('kind: "entity"' in source or "kind: 'entity'" in source)
    assert "`entity:${entity.id}`" in source
    assert "status" in source
    assert "includeRejected" in source
    assert ('entity.status === "rejected"' in source or "entity.status === 'rejected'" in source)
    assert "buildCampaignExplorerNodes" in source
    assert "searchCampaignExplorerNodes" in source


def test_campaign_explorer_tree_navigation_contract():
    source = "\n".join(p.read_text() for p in (ROOT / "frontend/src/features/campaign-browser").rglob("*.ts*"))
    wb_hook = (ROOT / "frontend/src/features/world-builder/useWorldBuilder.ts").read_text()
    shell = (ROOT / "frontend/src/shared/shell/useWorkspaceShell.ts").read_text()

    assert 'role="tree"' in source
    assert "aria-expanded" in source
    assert "entity.key" in source
    assert "selectedEntityId" in source
    assert "searchQuery" in source
    assert "onEntitySelect" in source

    assert "focusEntityId" in wb_hook
    assert "onEntitySelect" in source
    assert "setWorldBuilderOpen(true)" in shell


def test_campaign_explorer_focus_contract_has_stale_id_fallback():
    shell = (ROOT / "frontend/src/shared/shell/useWorkspaceShell.ts").read_text()
    wb_hook = (ROOT / "frontend/src/features/world-builder/useWorldBuilder.ts").read_text()

    assert "focusEntityId" in shell
    assert "setFocusEntityId" in shell
    assert "focusEntityId" in wb_hook
    assert "matchingEntity" in wb_hook
    assert "openEditForm" in wb_hook


def test_campaign_explorer_notes_and_reference_contract():
    source = "\n".join(p.read_text() for p in (ROOT / "frontend/src/features/campaign-browser").rglob("*.ts*"))
    note_editor = (ROOT / "frontend/src/features/campaign-browser/components/CampaignNoteEditor.tsx").read_text()
    reference = (ROOT / "frontend/src/features/compendium-browser/useCompendiumBrowser.ts").read_text()
    assert "Notes" in source
    assert "compendium" in source.lower() or "reference" in source.lower()
    assert "getCampaignNotes" in source
    assert "createCampaignNote" in note_editor or "onSaved" in note_editor
    assert "updateCampaignNote" in note_editor
    assert "deleteCampaignNote" in note_editor
    assert "getRules" in reference
    assert "getCreatures" in reference
    assert "/rules" not in source + note_editor + reference
    assert "/monster" not in source + note_editor + reference


def test_campaign_explorer_reconciles_selection_across_asset_types():
    source = "\n".join(p.read_text() for p in (ROOT / "frontend/src/features/campaign-browser").rglob("*.ts*"))

    assert "onEntitySelect: (entityId: string | null)" in source
    assert "onEntitySelect(null)" in source
    assert "setSelectedNoteId(null)" in source
    assert "onEntitySelect(null)" in source
    assert "loaded.some((note) => note.id === current)" in source
    assert "notesRequestId" in source


def test_campaign_explorer_frontend_build():
    result = run(
        ["npm", "run", "build"],
        cwd=ROOT / "frontend",
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_combat_tracker_reports_active_encounter():
    tracker = (ROOT / "frontend/src/features/combat/useCombat.ts").read_text()

    assert "onActiveChange" in tracker
    assert "onActiveChange(encounter !== null)" in tracker
    assert "onActiveChange(false)" in tracker
    assert "setEncounter(null)" in tracker


def test_combat_context_transition_and_manual_back_contract():
    shell = (ROOT / "frontend/src/shared/shell/useWorkspaceShell.ts").read_text()
    explorer = "\n".join(p.read_text() for p in (ROOT / "frontend/src/features/campaign-browser").rglob("*.tsx"))
    app = (ROOT / "frontend/src/App.tsx").read_text()

    assert "combatRequested" in shell
    assert "combatActive" in shell
    assert "setCombatRequested(true)" in shell
    assert "shell.combatRequested && !shell.combatActive" in app
    assert "Back to Campaign Explorer" in app
    assert "onCombatOpen" in explorer
    assert ">Combat<" in explorer


def test_explorer_and_combat_remain_mounted_across_mode_switches():
    app = (ROOT / "frontend/src/App.tsx").read_text()

    assert app.count("<CampaignExplorer") == 1
    assert app.count("<CombatTracker") == 1
    assert "hidden={shell.combatVisible}" in app
    assert "hidden={!shell.combatVisible}" in app


def test_compact_density_contract():
    css = "\n".join(path.read_text() for path in (ROOT / "frontend/src").rglob("*.css"))
    explorer = "\n".join(p.read_text() for p in (ROOT / "frontend/src/features/campaign-browser").rglob("*.tsx"))

    assert "min-height: 1.75rem" in css
    assert "padding: var(--gap-tight) var(--gap-control)" in css
    assert "text-overflow: ellipsis" in css
    assert "campaign-explorer-name" in css
    assert "campaign-explorer-status" in css
    assert "onFocus={() =>" not in explorer
    assert "Quick" not in explorer


def test_accessibility_and_status_contract():
    css = "\n".join(path.read_text() for path in (ROOT / "frontend/src").rglob("*.css"))
    explorer = "\n".join(p.read_text() for p in (ROOT / "frontend/src/features/campaign-browser").rglob("*.tsx"))
    note = (ROOT / "frontend/src/features/campaign-browser/components/CampaignNoteEditor.tsx").read_text()
    reference = "\n".join(p.read_text() for p in (ROOT / "frontend/src/features/compendium-browser").rglob("*.tsx"))
    combat = "\n".join(p.read_text() for p in (ROOT / "frontend/src/features/combat").rglob("*.tsx"))
    app = (ROOT / "frontend/src/App.tsx").read_text()

    assert ":focus-visible" in css
    assert 'role="tree"' in explorer
    assert "aria-expanded" in explorer
    assert "aria-selected" in explorer
    assert "aria-label=" in explorer
    assert 'role="status"' in explorer
    assert 'role="alert"' in explorer
    assert "Saving…" in note
    assert 'aria-live="polite"' in note
    assert "Loading reference" in reference
    assert "No " in reference
    assert 'aria-label="Participant name"' in combat
    assert "aria-label={`Remove" in combat
    assert "Back to Campaign Explorer" in app

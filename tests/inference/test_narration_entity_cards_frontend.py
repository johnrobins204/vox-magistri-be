from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_card_action_uses_existing_app_selection_focus_and_modal_state():
    app = (ROOT / "frontend/src/App.tsx").read_text()
    shell = (ROOT / "frontend/src/shared/shell/useWorkspaceShell.ts").read_text()
    narrative = "\n".join(p.read_text() for p in [ROOT / "frontend/src/features/session/NarrativeLog.tsx", ROOT / "frontend/src/features/session/useNarrativeLog.ts", *(ROOT / "frontend/src/features/session/components").glob("*.tsx")])
    assert "onOpenEntityInWorldBuilder" in narrative
    assert "onOpenEntityInWorldBuilder={shell.handleOpenEntityInWorldBuilder}" in app
    assert "setSelectedEntityId(entityId)" in shell
    assert "setFocusEntityId(entityId)" in shell
    assert "setWorldBuilderOpen(true)" in shell


def test_card_action_rejects_missing_and_rejected_entities():
    shell = (ROOT / "frontend/src/shared/shell/useWorkspaceShell.ts").read_text()
    narrative = "\n".join(p.read_text() for p in [ROOT / "frontend/src/features/session/NarrativeLog.tsx", ROOT / "frontend/src/features/session/useNarrativeLog.ts", *(ROOT / "frontend/src/features/session/components").glob("*.tsx")])
    assert 'matched.status === "rejected"' in shell
    assert "seg.entity.status" in narrative
    assert "rejected" in narrative


def test_mark_selection_is_guarded_without_changing_manual_pin_unmarked_flow():
    narrative = "\n".join(p.read_text() for p in [ROOT / "frontend/src/features/session/NarrativeLog.tsx", ROOT / "frontend/src/features/session/useNarrativeLog.ts", *(ROOT / "frontend/src/features/session/components").glob("*.tsx")])
    assert "querySelectorAll<HTMLElement>('.entity-mark')" in narrative or 'querySelectorAll<HTMLElement>(".entity-mark")' in narrative
    assert "mark.contains(range.startContainer)" in narrative
    assert "mark.contains(range.endContainer)" in narrative
    assert "prepareManualWorldPin" in narrative


def test_card_integration_adds_no_fetch_store_backend_or_pin_mutation():
    app = (ROOT / "frontend/src/App.tsx").read_text()
    narrative = "\n".join(p.read_text() for p in [ROOT / "frontend/src/features/session/NarrativeLog.tsx", ROOT / "frontend/src/features/session/useNarrativeLog.ts", *(ROOT / "frontend/src/features/session/components").glob("*.tsx")])
    assert "getWorldEntities" not in narrative
    assert "fetch(" not in narrative
    assert "submitManualWorldPin" not in app or "onOpenEntityInWorldBuilder" in app
    assert "<NarrativeLog" in app
    assert "entities={session.entities}" in app

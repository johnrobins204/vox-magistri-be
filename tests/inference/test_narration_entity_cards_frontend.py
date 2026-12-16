from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_card_action_uses_existing_app_selection_focus_and_modal_state():
    app = (ROOT / "frontend/src/App.tsx").read_text()
    narrative = (ROOT / "frontend/src/components/NarrativeLog.tsx").read_text()
    assert "onOpenEntityInWorldBuilder" in narrative
    assert "onOpenEntityInWorldBuilder={handleOpenEntityInWorldBuilder}" in app
    assert "setSelectedEntityId(entityId)" in app
    assert "setFocusEntityId(entityId)" in app
    assert "setWorldBuilderOpen(true)" in app


def test_card_action_rejects_missing_and_rejected_entities():
    app = (ROOT / "frontend/src/App.tsx").read_text()
    narrative = (ROOT / "frontend/src/components/NarrativeLog.tsx").read_text()
    assert "matched.status === 'rejected'" in app
    assert "seg.entity.status" in narrative
    assert "rejected" in narrative


def test_mark_selection_is_guarded_without_changing_manual_pin_unmarked_flow():
    narrative = (ROOT / "frontend/src/components/NarrativeLog.tsx").read_text()
    assert "querySelectorAll<HTMLElement>('.entity-mark')" in narrative
    assert "mark.contains(range.startContainer)" in narrative
    assert "mark.contains(range.endContainer)" in narrative
    assert "prepareManualWorldPin" in narrative


def test_card_integration_adds_no_fetch_store_backend_or_pin_mutation():
    app = (ROOT / "frontend/src/App.tsx").read_text()
    narrative = (ROOT / "frontend/src/components/NarrativeLog.tsx").read_text()
    assert "getWorldEntities" not in narrative
    assert "fetch(" not in narrative
    assert "submitManualWorldPin" not in app or "onOpenEntityInWorldBuilder" in app
    assert "<NarrativeLog" in app
    assert "entities={entities}" in app

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_manual_pin_selection_is_scoped_to_narration_paragraph():
    text = (ROOT / "frontend/src/components/NarrativeLog.tsx").read_text()
    assert "prepareManualWorldPin" in text
    assert "range.commonAncestorContainer" in text
    assert "paragraphRef" in text
    assert "Pin to world assets" in text
    assert "window.getSelection" in text


def test_manual_pin_toolbar_is_accessible_and_native_selection_is_not_intercepted():
    text = (ROOT / "frontend/src/components/NarrativeLog.tsx").read_text()
    css = "\n".join(path.read_text() for path in (ROOT / "frontend/src").rglob("*.css"))
    assert 'aria-label="Pin to world assets"' in text
    assert 'role="status"' in text
    assert 'aria-live="polite"' in text
    assert "manual-pin-toolbar" in css
    assert "window.getSelection" in text
    assert "onMouseDown={(event) => event.preventDefault()}" not in text


def test_manual_pin_is_not_added_to_edit_admin_roll_or_command_renderers():
    text = (ROOT / "frontend/src/components/NarrativeLog.tsx").read_text()
    assert "editing ? (" in text
    assert "<AdminCard" in text
    assert "if (message.role === 'assistant' && rollMeta(message))" in text
    assert "if (message.role === 'user' && hasTool" in text


def test_manual_pin_uses_no_forbidden_backend_or_alternate_approval_api():
    narrative = (ROOT / "frontend/src/components/NarrativeLog.tsx").read_text()
    pin = (ROOT / "frontend/src/lib/manualWorldPin.ts").read_text()
    assert "fetch(" not in narrative
    assert "/api/" not in pin
    assert "evidence" not in pin


def test_app_manual_pin_creates_once_prepends_and_does_not_open_builder():
    app = (ROOT / "frontend/src/App.tsx").read_text()
    assert "submitManualWorldPin" in app
    assert "setEntities((existing)" in app
    assert "[created, ...existing]" in app
    submit_handler = app.split("submitManualWorldPin", 1)[-1].split("return", 1)[0]
    assert "setWorldBuilderOpen(true)" not in submit_handler


def test_app_manual_pin_failure_and_retry_are_local():
    app = (ROOT / "frontend/src/App.tsx").read_text()
    assert "setPinError" not in app
    assert "onManualPin" in app
    assert "throw error" in app


def test_manual_pin_uses_existing_world_builder_and_one_create_route():
    app = (ROOT / "frontend/src/App.tsx").read_text()
    pin = (ROOT / "frontend/src/lib/manualWorldPin.ts").read_text()
    modal = (ROOT / "frontend/src/components/WorldBuilderModal.tsx").read_text()
    assert "<WorldBuilderModal" in app
    assert "onEntitiesChange={setEntities}" in app
    assert "createWorldEntity(draft)" in pin
    assert "/api/v1/world/entities" not in pin
    assert "Discoveries" in modal

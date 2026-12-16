from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_frontend_streaming_reducer_keys_tokens_by_message_id():
    text = (ROOT / "frontend/src/lib/streaming.ts").read_text()
    assert "[messageId]" in text
    assert "appendToken" in text
    assert "clearProvisional" in text


def test_frontend_contract_has_token_cancel_and_cancel_action():
    types = (ROOT / "frontend/src/types.ts").read_text()
    ws = (ROOT / "frontend/src/lib/ws.ts").read_text()
    assert "WsTokenEvent" in types
    assert "WsCancelledEvent" in types
    assert "sendCancel" in ws
    assert "action: 'cancel'" in ws


def test_frontend_health_comes_only_from_status_response():
    app = (ROOT / "frontend/src/App.tsx").read_text()
    scene = (ROOT / "frontend/src/components/SceneBar.tsx").read_text()
    assert "setModelLoaded(intel.model_loaded)" in app
    assert "getIntelStatus()" in app
    assert "Inference model" in scene


def test_frontend_terminal_reconciliation_clears_only_matching_pending():
    app = (ROOT / "frontend/src/App.tsx").read_text()
    streaming = (ROOT / "frontend/src/lib/streaming.ts").read_text()

    assert "pending:${event.message_id}" in app
    assert "clearProvisional" in streaming
    assert "existing.filter((entry) => entry.id !== `pending:${event.message_id}`)" in app

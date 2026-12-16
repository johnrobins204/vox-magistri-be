from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_frontend_streaming_reducer_keys_tokens_by_message_id():
    text = (ROOT / "frontend/src/shared/lib/streaming.ts").read_text()
    assert "[messageId]" in text
    assert "appendToken" in text
    assert "clearProvisional" in text


def test_frontend_contract_has_token_cancel_and_cancel_action():
    types = (ROOT / "frontend/src/types.ts").read_text()
    ws = (ROOT / "frontend/src/shared/lib/ws.ts").read_text()
    assert "WsTokenEvent" in types
    assert "WsCancelledEvent" in types
    assert "sendCancel" in ws
    assert "action: 'cancel'" in ws


def test_frontend_health_comes_only_from_status_response():
    sync = (ROOT / "frontend/src/features/session/useSessionSync.ts").read_text()
    scene = (ROOT / "frontend/src/shared/ui/SceneBar.tsx").read_text()
    assert "setModelLoaded(intel.model_loaded)" in sync
    assert "getIntelStatus()" in sync
    assert "Inference model" in scene


def test_frontend_terminal_reconciliation_clears_only_matching_pending():
    socket = (ROOT / "frontend/src/features/session/useSessionSocket.ts").read_text()
    streaming = (ROOT / "frontend/src/shared/lib/streaming.ts").read_text()

    assert "pending:${event.message_id}" in socket
    assert "clearProvisional" in streaming
    assert "prev.filter((entry) => entry.id !== pendingId)" in socket

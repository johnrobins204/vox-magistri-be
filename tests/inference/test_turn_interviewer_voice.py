"""Characterization tests for the player-facing turn interviewer voice."""

from app.intelligence.voice_configs.voice_config import VoiceService
from app.intelligence.voice_configs.voice_types import (
    VoiceFormat,
    VoicePreset,
    VoiceRole,
    VoiceStyle,
)


def test_turn_interviewer_preset_is_registered():
    service = VoiceService()

    assert VoicePreset.TURN_INTERVIEWER.value in service.options()["presets"]
    assert VoiceRole.DM_INTERVIEWER.value in service.options()["roles"]


def test_turn_interviewer_composes_approved_voice():
    service = VoiceService()

    result = service.compose(VoicePreset.TURN_INTERVIEWER)

    assert result["role"] == VoiceRole.DM_INTERVIEWER
    assert result["style"] == VoiceStyle.GROUNDED
    assert result["fmt"] == VoiceFormat.TABLE_REPLY

    prompt = result["voice_prompt"]

    assert "speaking directly to the player" in prompt
    assert "Ask one useful clarification at a time" in prompt
    assert "The player controls the ordered plan" in prompt
    assert "server validates all mechanics" in prompt


def test_interviewer_allows_mechanical_terminology():
    service = VoiceService()

    result = service.compose(VoicePreset.TURN_INTERVIEWER)

    # Mechanics restrictions must not be added for this role.
    forbidden = result["forbidden"]

    assert not any("saving throws" in pattern for pattern in forbidden)
    assert not any("spell slots" in pattern for pattern in forbidden)
    assert not any("attack rolls" in pattern for pattern in forbidden)


def test_interviewer_preserves_house_factual_grounding():
    service = VoiceService()

    result = service.compose(VoicePreset.TURN_INTERVIEWER)

    assert "Use only the supplied facts" in result["voice_prompt"]
    assert "Do not invent history" in result["voice_prompt"]


def test_existing_dm_narration_still_restricts_mechanics():
    service = VoiceService()

    result = service.compose(VoicePreset.DM_VOICE)

    assert result["role"] == VoiceRole.DM_NARRATION
    assert any("saving throws" in pattern for pattern in result["forbidden"])


def test_interviewer_is_available_through_public_voice_service():
    from app.intelligence.voice_configs.voice_config import get_voice_params

    params = get_voice_params(VoicePreset.TURN_INTERVIEWER)

    assert params.role == VoiceRole.DM_INTERVIEWER
    assert params.style == VoiceStyle.GROUNDED
    assert params.fmt == VoiceFormat.TABLE_REPLY
    assert params.voice_prompt

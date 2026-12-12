from app.intelligence.prompts import (
    NarratorVoiceParams,
)
from app.intelligence.prompts import (
    build_opening_narration_prompt as build_canonical_opening_prompt,
)
from app.services.opening_narration import build_opening_narration_prompt


def test_build_opening_prompt_includes_matching_canon_entity():
    entities = [
        {
            "id": "e1",
            "name": "Aria",
            "aliases": ["Moon Elf"],
            "notes": "Guardian of the silver road",
            "status": "canon",
            "updated_at": "2026-01-01T00:00:00+00:00",
        }
    ]
    prompt = build_opening_narration_prompt(
        {
            "identity": {
                "name": "Aria",
                "species_slug": "moon-elf",
                "subspecies_slug": "silver",
            }
        },
        entities,
    )
    assert "WORLD NOTES" in prompt
    assert "Aria" in prompt


def test_build_opening_prompt_without_matches_is_still_usable():
    prompt = build_opening_narration_prompt(
        {
            "identity": {
                "name": "Kerr",
                "species_slug": "dwarf",
                "subspecies_slug": "hill",
            }
        },
        [
            {
                "id": "e1",
                "name": "Sea Dragon",
                "aliases": [],
                "notes": "Lives offshore",
                "status": "canon",
                "updated_at": "2026-01-01T00:00:00+00:00",
            }
        ],
    )
    assert "The adventure begins for Kerr" in prompt
    assert "WORLD NOTES" not in prompt


def test_build_opening_prompt_includes_campaign_context_and_exact_entity_order():
    prompt = build_opening_narration_prompt(
        {"identity": {"name": "Aria"}},
        [
            {
                "id": "e2",
                "name": "Second",
                "aliases": [],
                "notes": "fresh second notes",
                "status": "canon",
                "updated_at": "2026-02-01T00:00:00+00:00",
            },
            {
                "id": "e1",
                "name": "First",
                "aliases": [],
                "notes": "fresh first notes",
                "status": "canon",
                "updated_at": "2026-01-01T00:00:00+00:00",
            },
        ],
        campaign_prompt="Storm over Greyhaven",
    )
    assert "SCENARIO CONTEXT" in prompt
    assert "Storm over Greyhaven" in prompt
    assert prompt.index("Second") < prompt.index("First")


def test_opening_prompt_format_is_pinned():
    assert build_opening_narration_prompt(
        {"identity": {"name": "Kerr"}},
        [],
        campaign_prompt=None,
    ) == (
        "SYS: You are an expert Dungeon Master. Translate mechanical outcomes into immediate "
        "D&D narration.\n\n"
        "VOICE:TONE:neutral|PERSONA:classic_dm|VERBOSITY:normal|SENSE:balanced|CONSEQ:moderate\n\n"
        "MECHANICAL_OUTCOME:The adventure begins for Kerr.\n\n"
        "PLAYER_INTENT:None\n\n"
        "EXAMPLE_IN: intent='I want to look around' | mechanical='You detect a hidden door to "
        "the north.'\n"
        "EXAMPLE_OUT: You notice a faint draft from the north wall; the stone there is slightly "
        "cooler, and a hairline seam runs vertical—someone has hidden a door here.\n\n"
        "DIRECTIVES:\n"
        "- Output a single narrative paragraph in second person; begin immediately.\n"
        "- Do not mention dice, mechanics, or preambles.\n"
        "- Use the voice parameters and match verbosity."
    )


def test_canonical_opening_builder_uses_explicit_voice_and_preserves_bytes():
    voice = NarratorVoiceParams(
        tone="grim",
        dm_persona="classic_dm",
        verbosity="short",
        sensory_focus="balanced",
        consequence_level="moderate",
    )

    assert build_canonical_opening_prompt(
        {"identity": {"name": "Kerr"}},
        [],
        voice,
        campaign_prompt=None,
    ) == (
        "SYS: You are an expert Dungeon Master. Translate mechanical outcomes into immediate "
        "D&D narration.\n\n"
        "VOICE:TONE:grim|PERSONA:classic_dm|VERBOSITY:short|SENSE:balanced|CONSEQ:moderate\n\n"
        "MECHANICAL_OUTCOME:The adventure begins for Kerr.\n\n"
        "PLAYER_INTENT:None\n\n"
        "EXAMPLE_IN: intent='I want to look around' | mechanical='You detect a hidden door to "
        "the north.'\n"
        "EXAMPLE_OUT: You notice a faint draft from the north wall; the stone there is slightly "
        "cooler, and a hairline seam runs vertical—someone has hidden a door here.\n\n"
        "DIRECTIVES:\n"
        "- Output a single narrative paragraph in second person; begin immediately.\n"
        "- Do not mention dice, mechanics, or preambles.\n"
        "- Use the voice parameters and match verbosity."
    )


def test_canonical_opening_builder_pins_matching_budget_and_scenario_order():
    voice = NarratorVoiceParams("neutral", "classic_dm", "normal", "balanced", "moderate")
    entities = [
        {
            "name": "Second",
            "aliases": [],
            "notes": "fresh second notes",
            "status": "canon",
        },
        {
            "name": "First",
            "aliases": [],
            "notes": "fresh first notes",
            "status": "canon",
        },
    ]
    scenario = build_canonical_opening_prompt(
        {"identity": {"name": "Aria"}},
        entities,
        voice,
        campaign_prompt="Storm over Greyhaven",
    )
    assert scenario.index("Second") < scenario.index("First")

    matching = build_canonical_opening_prompt(
        {
            "identity": {
                "name": "Aria",
                "species_slug": "moon-elf",
            }
        },
        [
            {
                "id": "aria",
                "name": "Aria",
                "aliases": ["Moon Elf"],
                "notes": "Guardian",
                "status": "canon",
                "updated_at": "2026-01-01T00:00:00+00:00",
            }
        ],
        voice,
        budget_chars=800,
    )
    assert "WORLD NOTES" in matching

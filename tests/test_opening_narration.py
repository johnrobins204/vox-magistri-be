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
        {"name": "Aria", "species": "Moon Elf", "lineage": "Silver"},
        entities,
    )
    assert "WORLD NOTES" in prompt
    assert "Aria" in prompt


def test_build_opening_prompt_without_matches_is_still_usable():
    prompt = build_opening_narration_prompt(
        {"name": "Kerr", "species": "Dwarf", "lineage": "Hill"},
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
        {"name": "Aria"},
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

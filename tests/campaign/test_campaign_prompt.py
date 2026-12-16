from app.intelligence.prompts import build_campaign_prompt_suggestion_prompt


def test_campaign_prompt_includes_brief_character_and_exact_entities():
    character = {
        "identity": {
            "name": "Mira",
            "species_slug": "human",
        },
        "progression": {"classes": [{"class_slug": "Ranger", "level": 4}]},
    }
    entities = [
        {
            "id": "e-1",
            "kind": "place",
            "name": "Greyhaven",
            "aliases": ["The Ash Port"],
            "notes": "A city under siege",
            "status": "canon",
        },
        {
            "id": "e-2",
            "kind": "faction",
            "name": "Lanterns",
            "aliases": [],
            "notes": "Secret harbor guides",
            "status": "canon",
        },
    ]

    prompt = build_campaign_prompt_suggestion_prompt(
        "The party is trapped by winter", character, entities
    )

    assert "The party is trapped by winter" in prompt
    assert "Mira" in prompt
    assert "Ranger" in prompt
    assert "Greyhaven" in prompt
    assert "The Ash Port" in prompt
    assert "A city under siege" in prompt
    assert "Lanterns" in prompt
    assert "Secret harbor guides" in prompt
    assert "only a reusable campaign premise" in prompt

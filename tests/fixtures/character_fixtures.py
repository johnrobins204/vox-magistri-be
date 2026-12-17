def aria_document(*, character_id="hero-1"):
    return {
        "id": character_id,
        "identity": {"name": "Aria", "species_slug": "elf"},
        "progression": {"classes": [{"class_slug": "ranger", "level": 3}]},
        "hit_points": {"current": 24, "maximum": 28, "temporary": 0},
        "ac": 14,
        "abilities": {
            "strength": 12,
            "dexterity": 16,
            "constitution": 13,
            "intelligence": 11,
            "wisdom": 15,
            "charisma": 10,
        },
        "conditions": ["Blessed"],
    }

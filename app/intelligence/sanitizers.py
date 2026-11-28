REGION_ALIASES = {
    "woods": "forest",
    "woodland": "forest",
    "jungle": "forest",
    "sewer": "underground",
    "cave": "underground",
    "city": "urban",
    "town": "urban",
}

VALID_DIFFICULTY = {
    "easy",
    "normal",
    "hard",
    "deadly",
}


def normalize_region(region):

    if not region:
        return None

    region = region.lower().strip()

    return REGION_ALIASES.get(
        region,
        region,
    )


def normalize_level(level):

    if level is None:
        return None

    level = int(level)

    return max(
        1,
        min(level, 20),
    )


def normalize_difficulty(value):

    if not value:
        return None

    value = value.lower()

    if value in VALID_DIFFICULTY:
        return value

    return None

from __future__ import annotations

import re
from types import SimpleNamespace

import pytest

from app.intelligence.encounter_mapper import build_search
from app.intelligence.encounter_schema import TOOL_SCHEMA, EncounterSpec
from app.intelligence.intent_models import IntentResult
from app.intelligence.tools import ToolError, encounter
from app.services.tool_service import ToolService


class RecordingRng:
    def __init__(self, selection: object) -> None:
        self.selection = selection
        self.candidates: list[object] | None = None

    def choice(self, candidates: list[object]) -> object:
        self.candidates = candidates
        return self.selection


def test_tool_exports_canonical_schema_for_discovery() -> None:
    assert encounter.TOOL_SCHEMA is TOOL_SCHEMA
    assert ToolService(discover_on_init=True).get_tool_schema("encounter") is TOOL_SCHEMA


def test_cr_bounds_are_inclusive_and_render_selected_creature() -> None:
    below = {"id": "below", "name": "Below", "cr": "1/4"}
    lower = {"id": "lower", "name": "Lower Boundary", "cr": "1/2"}
    upper = {"id": "upper", "name": "Upper Boundary", "cr": 1}
    above = {"id": "above", "name": "Above", "cr": 1.25}
    rng = RecordingRng(upper)

    result = encounter.run(
        "cr_min=1/2 cr_max=1",
        {"reference": {"creatures": [below, lower, upper, above]}, "rng": rng},
    )

    assert rng.candidates == [lower, upper]
    assert result == {
        "text": "Random Encounter\n\nMonster: Upper Boundary\nCR: 1.0",
        "meta": {
            "tool": "encounter",
            "monster_id": "upper",
            "monster_name": "Upper Boundary",
            "cr": 1.0,
            "region": None,
            "edition": None,
            "candidate_count": 2,
            "selection_method": "random_filtered",
        },
    }


def test_level_defaults_combine_with_normalized_region_and_edition_filters() -> None:
    first = {
        "id": "forest-scout",
        "name": "Forest Scout",
        "cr": 2,
        "regions": ["forest"],
        "edition": "5e",
    }
    second = {
        "id": "forest-guardian",
        "name": "Forest Guardian",
        "cr": 4,
        "regions": ["forest"],
        "edition": "2014",
    }
    outside_level = {
        "id": "too-weak",
        "name": "Too Weak",
        "cr": 1,
        "regions": ["forest"],
        "edition": "2014",
    }
    outside_region = {
        "id": "desert",
        "name": "Desert Creature",
        "cr": 3,
        "regions": ["desert"],
        "edition": "2014",
    }
    outside_edition = {
        "id": "new-edition",
        "name": "New Edition Creature",
        "cr": 3,
        "regions": ["forest"],
        "edition": "2024",
    }
    rng = RecordingRng(first)

    result = encounter.run(
        "level=5 region=FOREST edition=2014",
        {
            "reference": {
                "creatures": [
                    first,
                    second,
                    outside_level,
                    outside_region,
                    outside_edition,
                ]
            },
            "rng": rng,
        },
    )

    assert rng.candidates == [first, second]
    assert result == {
        "text": (
            "Random Encounter\n\n"
            "Monster: Forest Scout\n"
            "CR: 2.0\n"
            "Region Filter: forest\n"
            "Edition Filter: 2014"
        ),
        "meta": {
            "tool": "encounter",
            "monster_id": "forest-scout",
            "monster_name": "Forest Scout",
            "cr": 2.0,
            "region": "forest",
            "edition": "2014",
            "candidate_count": 2,
            "selection_method": "random_filtered",
        },
    }


@pytest.mark.parametrize(
    ("args", "message"),
    [
        ("level=0", "Level must be between 1 and 20."),
        ("region=Atlantis", "Unknown region 'atlantis'."),
        ("edition=2025", "Edition must be 2014 or 2024."),
        ("cr_min=3 cr_max=2", "cr_min cannot be greater than cr_max."),
    ],
)
def test_invalid_input_raises_without_calling_rng(args: str, message: str) -> None:
    rng = RecordingRng({"id": "unused", "name": "Unused", "cr": 1})
    context = {
        "reference": {"creatures": [{"id": "valid", "name": "Valid", "cr": 1}]},
        "rng": rng,
    }

    with pytest.raises(ToolError, match=f"^{message}$"):
        encounter.run(args, context)

    assert rng.candidates is None


def test_help_returns_exact_payload_without_calling_rng() -> None:
    rng = RecordingRng({"id": "unused", "name": "Unused", "cr": 1})

    result = encounter.run("help", {"rng": rng})

    assert result == {"text": encounter.HELP, "meta": {"tool": "encounter", "help": True}}
    assert rng.candidates is None


@pytest.mark.parametrize("creatures", [None, []])
def test_missing_or_empty_catalog_raises_without_calling_rng(creatures: list[dict] | None) -> None:
    rng = RecordingRng({"id": "unused", "name": "Unused", "cr": 1})
    context = {"reference": {"creatures": creatures}, "rng": rng}

    with pytest.raises(ToolError, match=r"^The creature catalog is empty or unavailable\.$"):
        encounter.run("", context)

    assert rng.candidates is None


def test_nonempty_catalog_with_no_matches_raises_without_calling_rng() -> None:
    rng = RecordingRng({"id": "unused", "name": "Unused", "cr": 1})
    context = {
        "reference": {"creatures": [{"id": "desert", "name": "Desert Creature", "cr": 1}]},
        "rng": rng,
    }

    with pytest.raises(ToolError, match=r"^No creatures match the requested filters\.$"):
        encounter.run("region=forest", context)

    assert rng.candidates is None


@pytest.mark.parametrize(
    ("args", "message"),
    [
        ("level=abc", "Level must be numeric."),
        ("level=21", "Level must be between 1 and 20."),
        ("cr_min=-1", "cr_min must be a non-negative number."),
        ("cr_max=abc", "cr_max must be a non-negative number."),
        ("unknown=value", "Unknown parameter 'unknown'."),
        ("level=", encounter.HELP),
        ("forest desert", encounter.HELP),
        ("1 2", encounter.HELP),
        ("bogus", encounter.HELP),
    ],
)
def test_invalid_arguments_reject_before_selection(args: str, message: str) -> None:
    rng = RecordingRng({"id": "unused", "cr": 1})
    with pytest.raises(ToolError, match=f"^{re.escape(message)}$"):
        encounter.run(args, {"reference": {"creatures": [{"id": "valid", "cr": 1}]}, "rng": rng})
    assert rng.candidates is None


def test_bare_arguments_and_explicit_cr_overrides_level_defaults() -> None:
    weak = {"id": "weak", "name": "Weak", "cr": "1/8", "regions": ["forest"]}
    strong = {"id": "strong", "name": "Strong", "cr": 3, "regions": ["forest"]}
    rng = RecordingRng(weak)

    result = encounter.run(
        "forest 5 cr_min=0 cr_max=1",
        {"reference": {"creatures": [weak, strong]}, "rng": rng},
    )

    assert rng.candidates == [weak]
    assert result["meta"]["monster_id"] == "weak"
    assert result["meta"]["region"] == "forest"
    assert result["meta"]["cr"] == 0.125


def test_mapped_intent_overrides_text_and_applies_difficulty() -> None:
    lower = {"id": "lower", "name": "Lower", "cr": 2, "regions": ["forest"]}
    upper = {"id": "upper", "name": "Upper", "cr": 7, "regions": ["forest"]}
    below = {"id": "below", "name": "Below", "cr": 1, "regions": ["forest"]}
    above = {"id": "above", "name": "Above", "cr": 8, "regions": ["forest"]}
    rng = RecordingRng(upper)

    result = encounter.run(
        "invalid text is ignored",
        {
            "intent": {"level": 4, "difficulty": "hard", "region": "FOREST"},
            "reference": {"creatures": [below, lower, upper, above]},
            "rng": rng,
        },
    )

    assert rng.candidates == [lower, upper]
    assert result["meta"]["monster_id"] == "upper"
    assert result["meta"]["region"] == "forest"


def test_canonical_spec_intent_filters_candidates() -> None:
    weak = {"id": "weak", "name": "Weak", "cr": 0.25, "regions": ["forest"], "edition": "5e"}
    strong = {"id": "strong", "name": "Strong", "cr": 2, "regions": ["forest"], "edition": "5e"}
    rng = RecordingRng(weak)
    context = {"reference": {"creatures": [weak, strong]}, "rng": rng}

    intent = EncounterSpec(region="forest", edition="2014", cr_min=0.25, cr_max=1)

    result = encounter.run("", {**context, "intent": intent})

    assert rng.candidates == [weak]
    assert result["meta"]["monster_id"] == "weak"


def test_invalid_intent_and_inverted_search_bounds_raise_before_selection() -> None:
    rng = RecordingRng({"id": "unused", "cr": 1})
    context = {"reference": {"creatures": [{"id": "valid", "cr": 1}]}, "rng": rng}
    with pytest.raises(ToolError, match=f"^{re.escape(encounter.HELP)}$"):
        encounter.run("", {**context, "intent": object()})
    with pytest.raises(ToolError, match=r"^cr_min cannot be greater than cr_max\.$"):
        encounter.run("", {**context, "intent": EncounterSpec(cr_min=2, cr_max=1)})
    assert rng.candidates is None


def test_mapper_returns_canonical_spec_with_mapped_difficulty_and_explicit_bounds() -> None:
    intent = IntentResult(
        tool="encounter",
        level=4,
        region="FOREST",
        difficulty="hard",
        family="beast",
        theme="hunting",
        role="skirmisher",
    )

    mapped = build_search(intent)

    assert mapped == EncounterSpec(
        level=4,
        region="forest",
        difficulty="hard",
        family="beast",
        theme="hunting",
        role="skirmisher",
        cr_min=2,
        cr_max=7,
    )
    assert mapped.__class__.__module__ == "app.intelligence.encounter_schema"
    assert TOOL_SCHEMA.name == "encounter"
    assert build_search(
        {
            "level": 10,
            "region": "FOREST",
            "edition": "2014",
            "difficulty": "deadly",
            "family": "dragon",
            "theme": "siege",
            "role": "leader",
            "cr_min": "1/2",
            "cr_max": 12,
        }
    ) == EncounterSpec(
        level=10,
        region="forest",
        edition="2014",
        difficulty="deadly",
        family="dragon",
        theme="siege",
        role="leader",
        cr_min=0.5,
        cr_max=12,
    )


@pytest.mark.parametrize(
    ("difficulty", "cr_max"),
    [
        (None, 5),
        ("easy", 3),
        ("hard", 7),
        ("deadly", 9),
    ],
)
def test_mapper_applies_all_difficulty_cr_bounds(difficulty: str | None, cr_max: float) -> None:
    mapped = build_search({"level": 4, "difficulty": difficulty})

    assert mapped.cr_min == 2
    assert mapped.cr_max == cr_max


@pytest.mark.parametrize("level", [0, 21, "zero"])
def test_mapped_level_rejects_direct_boundary_violations(level: object) -> None:
    message = "Level must be numeric." if level == "zero" else "Level must be between 1 and 20."

    with pytest.raises(ToolError, match=f"^{re.escape(message)}$"):
        encounter.run(
            "",
            {
                "intent": {"level": level},
                "reference": {"creatures": [{"id": "valid", "cr": 1}]},
            },
        )


def test_direct_spec_parser_preserves_declared_encounter_fields() -> None:
    spec = encounter._parse_args(
        "level=5 region=FOREST edition=2014 difficulty=hard "
        "family=beast theme=hunting role=skirmisher cr_max=6"
    )

    assert spec == EncounterSpec(
        level=5,
        region="forest",
        edition="2014",
        difficulty="hard",
        family="beast",
        theme="hunting",
        role="skirmisher",
        cr_min=2,
        cr_max=6,
    )
    assert not hasattr(encounter, "_spec_from_mapped")


@pytest.mark.parametrize(
    ("intent", "message"),
    [
        ({"region": "Atlantis"}, "Unknown region 'atlantis'."),
        ({"edition": "2025"}, "Edition must be 2014 or 2024."),
        ({"level": "many"}, "Level must be numeric."),
        ({"cr_min": -1}, "cr_min must be a non-negative number."),
    ],
)
def test_mapped_spec_preserves_validation_errors(intent: dict[str, object], message: str) -> None:
    rng = RecordingRng({"id": "unused", "cr": 1})

    with pytest.raises(ToolError, match=f"^{re.escape(message)}$"):
        encounter.run(
            "",
            {
                "intent": intent,
                "reference": {"creatures": [{"id": "valid", "cr": 1}]},
                "rng": rng,
            },
        )

    assert rng.candidates is None


def test_object_catalog_and_nested_region_fallback_render_details() -> None:
    selected = SimpleNamespace(
        id="owlbear",
        name="Owlbear",
        challenge_rating="1/2",
        habitat="Temperate Forest",
        document_edition="5.5e",
        size="Large",
        type="Monstrosity",
        alignment="Unaligned",
    )
    wrong_edition = {
        "id": "old",
        "name": "Forest Old",
        "cr": 0.5,
        "edition": "2014",
        "notes": "2024",
    }
    rng = RecordingRng(selected)

    result = encounter.run(
        "region=forest edition=2024",
        {"reference": {"creatures": [wrong_edition, selected]}, "rng": rng},
    )

    assert rng.candidates == [selected]
    assert result["text"] == (
        "Random Encounter\n\nMonster: Owlbear\nCR: 0.5\nSize: Large\n"
        "Type: Monstrosity\nAlignment: Unaligned\nRegion Filter: forest\nEdition Filter: 2024"
    )
    assert result["meta"]["monster_id"] == "owlbear"
    assert result["meta"]["edition"] == "2024"


def test_nested_metadata_fallback_and_invalid_cr_do_not_select_wrong_creatures() -> None:
    selected = {"id": "valid", "name": "Valid", "challenge": "1/4", "details": ["forest", "5e"]}
    wrong_region = {"id": "wrong", "name": "Wrong", "cr": 0.25, "details": ["forested", "5e"]}
    invalid_cr = {"id": "invalid", "name": "Invalid", "cr": "unknown", "details": ["forest", "5e"]}
    rng = RecordingRng(selected)

    result = encounter.run(
        "region=forest edition=2014",
        {"reference": {"creatures": [wrong_region, invalid_cr, selected]}, "rng": rng},
    )

    assert rng.candidates == [selected]
    assert result["meta"]["cr"] == 0.25
    assert result["meta"]["candidate_count"] == 1

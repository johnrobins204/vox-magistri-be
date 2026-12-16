from __future__ import annotations

import ast
import dataclasses
import re
from pathlib import Path

import pytest

from app.intelligence.encounter_mapper import build_search
from app.intelligence.encounter_schema import (
    ENCOUNTER_FIELDS,
    TOOL_SCHEMA,
    EncounterSpec,
)
from app.intelligence.intent_models import IntentResult
from app.intelligence.intent_normalizer import normalize_intent
from app.intelligence.tools import ToolError, encounter
from app.reference.creatures import Creature
from app.services.tool_service import ToolService
from tests.fixtures.creature_fixtures import make_creature

EXPECTED_ENCOUNTER_FIELDS = frozenset(
    {
        "level",
        "region",
        "edition",
        "difficulty",
        "family",
        "theme",
        "role",
        "cr_min",
        "cr_max",
    }
)


class RecordingRng:
    def __init__(self, selection: Creature) -> None:
        self.selection = selection
        self.candidates: list[Creature] | None = None

    def choice(self, candidates: list[Creature]) -> Creature:
        self.candidates = candidates
        return self.selection


def _creatures_with_crs(*values: float) -> list[Creature]:
    return [make_creature(f"Creature {index}", cr=value) for index, value in enumerate(values)]


def test_tool_exports_canonical_schema_for_discovery() -> None:
    service = ToolService(discover_on_init=True)

    assert encounter.TOOL_SCHEMA is TOOL_SCHEMA
    assert service.get_tool_schema("encounter") is TOOL_SCHEMA


@pytest.mark.parametrize("level", range(1, 21))
@pytest.mark.parametrize(
    ("difficulty", "adjustment"),
    [(None, 0), ("easy", -2), ("normal", 0), ("hard", 2), ("deadly", 4)],
)
def test_direct_and_mapped_paths_share_level_difficulty_projection(
    level: int, difficulty: str | None, adjustment: int
) -> None:
    table_min, table_max = encounter.LEVEL_CR_TABLE[level]
    expected = (
        table_min,
        max(table_min, table_max + adjustment),
    )
    args = f"level={level}"
    if difficulty is not None:
        args += f" difficulty={difficulty}"

    direct = encounter._parse_args(args)
    mapped = build_search({"level": level, "difficulty": difficulty})

    assert direct == mapped
    assert (direct.cr_min, direct.cr_max) == expected


def test_explicit_bounds_override_generated_values_independently_and_absent_level_generates_none() -> (
    None
):
    assert encounter._parse_args("level=10 cr_min=3") == build_search({"level": 10, "cr_min": 3})
    assert encounter._parse_args("level=10 cr_max=6") == build_search({"level": 10, "cr_max": 6})
    assert encounter._parse_args("cr_min=2") == EncounterSpec(cr_min=2)
    assert encounter._parse_args("cr_max=3") == EncounterSpec(cr_max=3)
    assert encounter._parse_args("") == EncounterSpec()
    assert build_search({}) == EncounterSpec()


@pytest.mark.parametrize(
    ("level", "difficulty", "expected_indexes"),
    [
        (1, None, [0, 1]),
        (10, "easy", [3]),
        (18, "deadly", [4, 5]),
    ],
)
def test_projected_direct_and_mapped_inputs_select_identical_candidates(
    level: int, difficulty: str | None, expected_indexes: list[int]
) -> None:
    creatures = _creatures_with_crs(0, 1, 3, 8, 18, 24, 30, 40)
    spec = encounter._parse_args(
        f"level={level}" + (f" difficulty={difficulty}" if difficulty else "")
    )
    mapped = build_search({"level": level, "difficulty": difficulty})

    assert encounter._filter_creatures(creatures, spec) == encounter._filter_creatures(
        creatures, mapped
    )
    assert [
        creatures.index(creature) for creature in encounter._filter_creatures(creatures, spec)
    ] == expected_indexes


def test_encounter_declaration_has_exact_nine_field_structural_parity() -> None:
    schema_fields = {parameter.name for parameter in TOOL_SCHEMA.parameters}
    model_fields = {field.name for field in dataclasses.fields(EncounterSpec)}
    intent_fields = {
        field.name
        for field in dataclasses.fields(IntentResult)
        if field.name not in {"tool", "tags", "confidence"}
    }

    assert encounter.ENCOUNTER_FIELDS is ENCOUNTER_FIELDS
    assert schema_fields == model_fields == intent_fields == ENCOUNTER_FIELDS
    assert ENCOUNTER_FIELDS == EXPECTED_ENCOUNTER_FIELDS
    normalized = normalize_intent(
        "encounter",
        {
            "level": 5,
            "region": "woods",
            "edition": "2024",
            "difficulty": "hard",
            "family": "beast",
            "theme": "hunting",
            "role": "skirmisher",
            "cr_min": "1/2",
            "cr_max": 6,
            "confidence": 0.9,
        },
    )
    normalized_fields = {
        field.name: getattr(normalized, field.name)
        for field in dataclasses.fields(normalized)
        if field.name not in {"tool", "tags", "confidence"}
    }

    assert set(normalized_fields) == ENCOUNTER_FIELDS
    assert normalized_fields == {
        "level": 5,
        "region": "forest",
        "edition": "2024",
        "difficulty": "hard",
        "family": "beast",
        "theme": "hunting",
        "role": "skirmisher",
        "cr_min": 0.5,
        "cr_max": 6.0,
    }

    spec = encounter._parse_args(
        "level=5 region=FOREST edition=2014 difficulty=hard "
        "family=beast theme=hunting role=skirmisher cr_min=1/2 cr_max=6"
    )
    assert {field.name for field in dataclasses.fields(spec)} == ENCOUNTER_FIELDS


@pytest.mark.parametrize(
    ("raw_edition", "expected"),
    [
        (2014, "2014"),
        (" 2014 ", "2014"),
        ("5e", "2014"),
        (2024, "2024"),
        (" 2024 ", "2024"),
        ("5.5e", "2024"),
    ],
)
def test_normalize_intent_canonicalizes_edition_aliases(raw_edition: object, expected: str) -> None:
    assert normalize_intent("encounter", {"edition": raw_edition}).edition == expected


@pytest.mark.parametrize("difficulty", ["trivial", "challenging"])
def test_direct_and_mapped_paths_reject_unknown_difficulty(difficulty: str) -> None:
    with pytest.raises(ToolError, match=r"^Unknown difficulty '.*'\.$"):
        encounter._parse_args(f"difficulty={difficulty}")
    with pytest.raises(ValueError, match=r"^Unknown difficulty '.*'\.$"):
        build_search({"difficulty": difficulty})


@pytest.mark.parametrize("value", ["nan", "inf", "-inf"])
@pytest.mark.parametrize("field", ["cr_min", "cr_max"])
def test_direct_and_mapped_paths_reject_non_finite_cr(value: str, field: str) -> None:
    with pytest.raises(ToolError, match=rf"^{field} must be a non-negative number\.$"):
        encounter._parse_args(f"{field}={value}")
    with pytest.raises(ValueError, match=rf"^{field} must be a non-negative number\.$"):
        build_search({field: value})


def test_typed_creature_filtering_renders_model_fields_and_trait_text() -> None:
    selected = make_creature(
        "Forest Sentinel",
        edition="5.5e",
        cr=3,
        size="Large",
        type="Construct",
        alignment="Unaligned",
        traits=[
            {
                "name": "Forest Camouflage",
                "desc": "This guardian blends into the forest canopy.",
            }
        ],
    )
    wrong_region = make_creature("Desert Sentinel", edition="5.5e", cr=3)
    wrong_edition = make_creature(
        "Forest Relative",
        edition="5e",
        cr=3,
        traits=[{"name": "Habitat", "desc": "forest"}],
    )
    wrong_cr = make_creature(
        "Forest Ancient",
        edition="5.5e",
        cr=7,
        traits=[{"name": "Habitat", "desc": "forest"}],
    )
    rng = RecordingRng(selected)

    result = encounter.run(
        "region=forest edition=2024 cr_min=2 cr_max=4",
        {
            "reference": {"creatures": [wrong_region, wrong_edition, wrong_cr, selected]},
            "rng": rng,
        },
    )

    assert rng.candidates == [selected]
    assert result == {
        "text": (
            "Random Encounter\n\n"
            "Monster: Forest Sentinel\n"
            "CR: 3.0\n"
            "Size: Large\n"
            "Type: Construct\n"
            "Alignment: Unaligned\n"
            "Region Filter: forest\n"
            "Edition Filter: 2024"
        ),
        "meta": {
            "tool": "encounter",
            "monster_id": selected.id,
            "monster_name": selected.name,
            "cr": 3.0,
            "region": "forest",
            "edition": "2024",
            "candidate_count": 1,
            "selection_method": "random_filtered",
        },
    }


@pytest.mark.parametrize(("edition_filter", "model_edition"), [("2014", "5e"), ("2024", "5.5e")])
def test_creature_edition_aliases_are_explicit(edition_filter: str, model_edition: str) -> None:
    creature = make_creature("Alias Test", edition=model_edition)

    assert encounter._filter_creatures([creature], EncounterSpec(edition=edition_filter)) == [
        creature
    ]


@pytest.mark.parametrize(
    ("args", "message"),
    [
        ("level=0", "Level must be between 1 and 20."),
        ("level=abc", "Level must be numeric."),
        ("region=Atlantis", "Unknown region 'atlantis'."),
        ("edition=2025", "Edition must be 2014 or 2024."),
        ("cr_min=-1", "cr_min must be a non-negative number."),
        ("cr_max=abc", "cr_max must be a non-negative number."),
        ("cr_min=3 cr_max=2", "cr_min cannot be greater than cr_max."),
        ("unknown=value", "Unknown parameter 'unknown'."),
    ],
)
def test_invalid_inputs_raise_before_selection(args: str, message: str) -> None:
    creature = make_creature("Valid")
    rng = RecordingRng(creature)

    with pytest.raises(ToolError, match=f"^{re.escape(message)}$"):
        encounter.run(args, {"reference": {"creatures": [creature]}, "rng": rng})

    assert rng.candidates is None


def test_catalog_is_required_and_no_matches_raise_before_selection() -> None:
    creature = make_creature("Desert Creature")
    rng = RecordingRng(creature)

    with pytest.raises(ToolError, match=r"^The creature catalog is empty or unavailable\.$"):
        encounter.run("", {"reference": {"creatures": []}, "rng": rng})
    with pytest.raises(ToolError, match=r"^No creatures match the requested filters\.$"):
        encounter.run(
            "region=forest",
            {
                "reference": {"creatures": [creature]},
                "rng": rng,
            },
        )

    assert rng.candidates is None


def test_catalog_consumer_has_no_generic_recursive_fallback() -> None:
    source = Path(encounter.__file__).read_text()
    tree = ast.parse(source)

    assert "_get" not in source
    assert "_flatten" not in source
    creature_apis = {
        "_filter_creatures",
        "_match_region",
        "_match_edition",
        "_render_creature",
    }
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name in creature_apis:
            signature = ast.unparse(node.args)
            if node.returns is not None:
                signature += f" -> {ast.unparse(node.returns)}"
            assert "Any" not in signature
    catalog = next(
        node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == "_catalog"
    )
    assert ast.unparse(catalog.returns) == "list[Creature]"

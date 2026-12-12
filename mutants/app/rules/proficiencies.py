from enum import Enum
from typing import Literal, cast, get_args

SkillName = Literal[
    "acrobatics",
    "animal_handling",
    "arcana",
    "athletics",
    "deception",
    "history",
    "insight",
    "intimidation",
    "investigation",
    "medicine",
    "nature",
    "perception",
    "performance",
    "persuasion",
    "religion",
    "sleight_of_hand",
    "stealth",
    "survival",
]
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


class ProficiencyTier(str, Enum):
    NONE = "none"
    HALF = "half"
    PROFICIENT = "proficient"
    EXPERTISE = "expertise"


SKILL_NAMES: tuple[SkillName, ...] = get_args(SkillName)

TIER_MULTIPLIERS: dict[ProficiencyTier, float] = {
    ProficiencyTier.NONE: 0.0,
    ProficiencyTier.HALF: 0.5,
    ProficiencyTier.PROFICIENT: 1.0,
    ProficiencyTier.EXPERTISE: 2.0,
}


def proficiency_multiplier(tier: ProficiencyTier) -> float:
    """Return the proficiency-bonus multiplier for a proficiency tier."""
    return TIER_MULTIPLIERS[tier]
mutants_x_normalize_skill_name__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_normalize_skill_name__mutmut)
def normalize_skill_name(value: str) -> SkillName:
    """Normalize and validate a canonical D&D skill name."""
    normalized = value.strip().lower().replace("-", "_").replace(" ", "_")
    if normalized not in SKILL_NAMES:
        raise ValueError(f"Unknown skill: {value}")
    return cast(SkillName, normalized)


def x_normalize_skill_name__mutmut_orig(value: str) -> SkillName:
    """Normalize and validate a canonical D&D skill name."""
    normalized = value.strip().lower().replace("-", "_").replace(" ", "_")
    if normalized not in SKILL_NAMES:
        raise ValueError(f"Unknown skill: {value}")
    return cast(SkillName, normalized)


def x_normalize_skill_name__mutmut_1(value: str) -> SkillName:
    """Normalize and validate a canonical D&D skill name."""
    normalized = None
    if normalized not in SKILL_NAMES:
        raise ValueError(f"Unknown skill: {value}")
    return cast(SkillName, normalized)


def x_normalize_skill_name__mutmut_2(value: str) -> SkillName:
    """Normalize and validate a canonical D&D skill name."""
    normalized = value.strip().lower().replace("-", "_").replace(None, "_")
    if normalized not in SKILL_NAMES:
        raise ValueError(f"Unknown skill: {value}")
    return cast(SkillName, normalized)


def x_normalize_skill_name__mutmut_3(value: str) -> SkillName:
    """Normalize and validate a canonical D&D skill name."""
    normalized = value.strip().lower().replace("-", "_").replace(" ", None)
    if normalized not in SKILL_NAMES:
        raise ValueError(f"Unknown skill: {value}")
    return cast(SkillName, normalized)


def x_normalize_skill_name__mutmut_4(value: str) -> SkillName:
    """Normalize and validate a canonical D&D skill name."""
    normalized = value.strip().lower().replace("-", "_").replace("_")
    if normalized not in SKILL_NAMES:
        raise ValueError(f"Unknown skill: {value}")
    return cast(SkillName, normalized)


def x_normalize_skill_name__mutmut_5(value: str) -> SkillName:
    """Normalize and validate a canonical D&D skill name."""
    normalized = value.strip().lower().replace("-", "_").replace(" ", )
    if normalized not in SKILL_NAMES:
        raise ValueError(f"Unknown skill: {value}")
    return cast(SkillName, normalized)


def x_normalize_skill_name__mutmut_6(value: str) -> SkillName:
    """Normalize and validate a canonical D&D skill name."""
    normalized = value.strip().lower().replace(None, "_").replace(" ", "_")
    if normalized not in SKILL_NAMES:
        raise ValueError(f"Unknown skill: {value}")
    return cast(SkillName, normalized)


def x_normalize_skill_name__mutmut_7(value: str) -> SkillName:
    """Normalize and validate a canonical D&D skill name."""
    normalized = value.strip().lower().replace("-", None).replace(" ", "_")
    if normalized not in SKILL_NAMES:
        raise ValueError(f"Unknown skill: {value}")
    return cast(SkillName, normalized)


def x_normalize_skill_name__mutmut_8(value: str) -> SkillName:
    """Normalize and validate a canonical D&D skill name."""
    normalized = value.strip().lower().replace("_").replace(" ", "_")
    if normalized not in SKILL_NAMES:
        raise ValueError(f"Unknown skill: {value}")
    return cast(SkillName, normalized)


def x_normalize_skill_name__mutmut_9(value: str) -> SkillName:
    """Normalize and validate a canonical D&D skill name."""
    normalized = value.strip().lower().replace("-", ).replace(" ", "_")
    if normalized not in SKILL_NAMES:
        raise ValueError(f"Unknown skill: {value}")
    return cast(SkillName, normalized)


def x_normalize_skill_name__mutmut_10(value: str) -> SkillName:
    """Normalize and validate a canonical D&D skill name."""
    normalized = value.strip().upper().replace("-", "_").replace(" ", "_")
    if normalized not in SKILL_NAMES:
        raise ValueError(f"Unknown skill: {value}")
    return cast(SkillName, normalized)


def x_normalize_skill_name__mutmut_11(value: str) -> SkillName:
    """Normalize and validate a canonical D&D skill name."""
    normalized = value.strip().lower().replace("XX-XX", "_").replace(" ", "_")
    if normalized not in SKILL_NAMES:
        raise ValueError(f"Unknown skill: {value}")
    return cast(SkillName, normalized)


def x_normalize_skill_name__mutmut_12(value: str) -> SkillName:
    """Normalize and validate a canonical D&D skill name."""
    normalized = value.strip().lower().replace("-", "XX_XX").replace(" ", "_")
    if normalized not in SKILL_NAMES:
        raise ValueError(f"Unknown skill: {value}")
    return cast(SkillName, normalized)


def x_normalize_skill_name__mutmut_13(value: str) -> SkillName:
    """Normalize and validate a canonical D&D skill name."""
    normalized = value.strip().lower().replace("-", "_").replace("XX XX", "_")
    if normalized not in SKILL_NAMES:
        raise ValueError(f"Unknown skill: {value}")
    return cast(SkillName, normalized)


def x_normalize_skill_name__mutmut_14(value: str) -> SkillName:
    """Normalize and validate a canonical D&D skill name."""
    normalized = value.strip().lower().replace("-", "_").replace(" ", "XX_XX")
    if normalized not in SKILL_NAMES:
        raise ValueError(f"Unknown skill: {value}")
    return cast(SkillName, normalized)


def x_normalize_skill_name__mutmut_15(value: str) -> SkillName:
    """Normalize and validate a canonical D&D skill name."""
    normalized = value.strip().lower().replace("-", "_").replace(" ", "_")
    if normalized in SKILL_NAMES:
        raise ValueError(f"Unknown skill: {value}")
    return cast(SkillName, normalized)


def x_normalize_skill_name__mutmut_16(value: str) -> SkillName:
    """Normalize and validate a canonical D&D skill name."""
    normalized = value.strip().lower().replace("-", "_").replace(" ", "_")
    if normalized not in SKILL_NAMES:
        raise ValueError(None)
    return cast(SkillName, normalized)


def x_normalize_skill_name__mutmut_17(value: str) -> SkillName:
    """Normalize and validate a canonical D&D skill name."""
    normalized = value.strip().lower().replace("-", "_").replace(" ", "_")
    if normalized not in SKILL_NAMES:
        raise ValueError(f"Unknown skill: {value}")
    return cast(None, normalized)


def x_normalize_skill_name__mutmut_18(value: str) -> SkillName:
    """Normalize and validate a canonical D&D skill name."""
    normalized = value.strip().lower().replace("-", "_").replace(" ", "_")
    if normalized not in SKILL_NAMES:
        raise ValueError(f"Unknown skill: {value}")
    return cast(SkillName, None)


def x_normalize_skill_name__mutmut_19(value: str) -> SkillName:
    """Normalize and validate a canonical D&D skill name."""
    normalized = value.strip().lower().replace("-", "_").replace(" ", "_")
    if normalized not in SKILL_NAMES:
        raise ValueError(f"Unknown skill: {value}")
    return cast(normalized)


def x_normalize_skill_name__mutmut_20(value: str) -> SkillName:
    """Normalize and validate a canonical D&D skill name."""
    normalized = value.strip().lower().replace("-", "_").replace(" ", "_")
    if normalized not in SKILL_NAMES:
        raise ValueError(f"Unknown skill: {value}")
    return cast(SkillName, )

mutants_x_normalize_skill_name__mutmut['_mutmut_orig'] = x_normalize_skill_name__mutmut_orig # type: ignore # mutmut generated
mutants_x_normalize_skill_name__mutmut['x_normalize_skill_name__mutmut_1'] = x_normalize_skill_name__mutmut_1 # type: ignore # mutmut generated
mutants_x_normalize_skill_name__mutmut['x_normalize_skill_name__mutmut_2'] = x_normalize_skill_name__mutmut_2 # type: ignore # mutmut generated
mutants_x_normalize_skill_name__mutmut['x_normalize_skill_name__mutmut_3'] = x_normalize_skill_name__mutmut_3 # type: ignore # mutmut generated
mutants_x_normalize_skill_name__mutmut['x_normalize_skill_name__mutmut_4'] = x_normalize_skill_name__mutmut_4 # type: ignore # mutmut generated
mutants_x_normalize_skill_name__mutmut['x_normalize_skill_name__mutmut_5'] = x_normalize_skill_name__mutmut_5 # type: ignore # mutmut generated
mutants_x_normalize_skill_name__mutmut['x_normalize_skill_name__mutmut_6'] = x_normalize_skill_name__mutmut_6 # type: ignore # mutmut generated
mutants_x_normalize_skill_name__mutmut['x_normalize_skill_name__mutmut_7'] = x_normalize_skill_name__mutmut_7 # type: ignore # mutmut generated
mutants_x_normalize_skill_name__mutmut['x_normalize_skill_name__mutmut_8'] = x_normalize_skill_name__mutmut_8 # type: ignore # mutmut generated
mutants_x_normalize_skill_name__mutmut['x_normalize_skill_name__mutmut_9'] = x_normalize_skill_name__mutmut_9 # type: ignore # mutmut generated
mutants_x_normalize_skill_name__mutmut['x_normalize_skill_name__mutmut_10'] = x_normalize_skill_name__mutmut_10 # type: ignore # mutmut generated
mutants_x_normalize_skill_name__mutmut['x_normalize_skill_name__mutmut_11'] = x_normalize_skill_name__mutmut_11 # type: ignore # mutmut generated
mutants_x_normalize_skill_name__mutmut['x_normalize_skill_name__mutmut_12'] = x_normalize_skill_name__mutmut_12 # type: ignore # mutmut generated
mutants_x_normalize_skill_name__mutmut['x_normalize_skill_name__mutmut_13'] = x_normalize_skill_name__mutmut_13 # type: ignore # mutmut generated
mutants_x_normalize_skill_name__mutmut['x_normalize_skill_name__mutmut_14'] = x_normalize_skill_name__mutmut_14 # type: ignore # mutmut generated
mutants_x_normalize_skill_name__mutmut['x_normalize_skill_name__mutmut_15'] = x_normalize_skill_name__mutmut_15 # type: ignore # mutmut generated
mutants_x_normalize_skill_name__mutmut['x_normalize_skill_name__mutmut_16'] = x_normalize_skill_name__mutmut_16 # type: ignore # mutmut generated
mutants_x_normalize_skill_name__mutmut['x_normalize_skill_name__mutmut_17'] = x_normalize_skill_name__mutmut_17 # type: ignore # mutmut generated
mutants_x_normalize_skill_name__mutmut['x_normalize_skill_name__mutmut_18'] = x_normalize_skill_name__mutmut_18 # type: ignore # mutmut generated
mutants_x_normalize_skill_name__mutmut['x_normalize_skill_name__mutmut_19'] = x_normalize_skill_name__mutmut_19 # type: ignore # mutmut generated
mutants_x_normalize_skill_name__mutmut['x_normalize_skill_name__mutmut_20'] = x_normalize_skill_name__mutmut_20 # type: ignore # mutmut generated

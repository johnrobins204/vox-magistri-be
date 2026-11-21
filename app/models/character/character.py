# app/models/character.py

from dataclasses import dataclass, field


@dataclass(slots=True)
class AbilityScores:
    STR: int = 10
    DEX: int = 10
    CON: int = 10
    INT: int = 10
    WIS: int = 10
    CHA: int = 10

@dataclass(slots=True)
class CharacterIdentity:
    name: str
    lineage: str

    species_id: str | None = None
    subrace_id: str | None = None

    age: int | None = None
    gender: str | None = None
    height: str | None = None
    weight: str | None = None

    alignment: str | None = None

    background_id: str | None = None

    faith: str | None = None
    homeland: str | None = None

    appearance: str = ""
    personality_traits: list[str] = field(default_factory=list)
    ideals: list[str] = field(default_factory=list)
    bonds: list[str] = field(default_factory=list)
    flaws: list[str] = field(default_factory=list)

    notes: str = ""

@dataclass(slots=True)
class AbilitySaveState:
    strength: bool = False
    dexterity: bool = False
    constitution: bool = False
    intelligence: bool = False
    wisdom: bool = False
    charisma: bool = False

@dataclass(slots=True)
class SkillState:
    proficient: bool = False
    expertise: bool = False

@dataclass(slots=True)
class Skills:
    athletics: SkillState = field(default_factory=SkillState)

    acrobatics: SkillState = field(default_factory=SkillState)
    sleight_of_hand: SkillState = field(default_factory=SkillState)
    stealth: SkillState = field(default_factory=SkillState)

    arcana: SkillState = field(default_factory=SkillState)
    history: SkillState = field(default_factory=SkillState)
    investigation: SkillState = field(default_factory=SkillState)
    nature: SkillState = field(default_factory=SkillState)
    religion: SkillState = field(default_factory=SkillState)

    animal_handling: SkillState = field(default_factory=SkillState)
    insight: SkillState = field(default_factory=SkillState)
    medicine: SkillState = field(default_factory=SkillState)
    perception: SkillState = field(default_factory=SkillState)
    survival: SkillState = field(default_factory=SkillState)

    deception: SkillState = field(default_factory=SkillState)
    intimidation: SkillState = field(default_factory=SkillState)
    performance: SkillState = field(default_factory=SkillState)
    persuasion: SkillState = field(default_factory=SkillState)

@dataclass(slots=True)
class ClassLevel:
    class_id: str
    subclass_id: str | None = None
    level: int = 1

@dataclass(slots=True)
class CharacterClasses:
    classes: list[ClassLevel] = field(default_factory=list)

@dataclass(slots=True)
class HitPoints:
    current: int
    maximum: int

    temporary: int = 0

    hit_dice_current: dict[str, int] = field(default_factory=dict)
    hit_dice_max: dict[str, int] = field(default_factory=dict)

    death_successes: int = 0
    death_failures: int = 0

@dataclass(slots=True)
class CombatStats:
    armor_class: int = 10

    initiative_bonus: int = 0

    speed_walk: int = 30
    speed_fly: int = 0
    speed_swim: int = 0
    speed_climb: int = 0
    speed_burrow: int = 0

    passive_perception: int = 10
    passive_investigation: int = 10
    passive_insight: int = 10

@dataclass(slots=True)
class Resource:
    name: str
    current: int
    maximum: int

@dataclass(slots=True)
class ResourcePool:
    resources: list[Resource] = field(default_factory=list)


@dataclass(slots=True)
class SpellSlots:
    level_1: int = 0
    level_2: int = 0
    level_3: int = 0
    level_4: int = 0
    level_5: int = 0
    level_6: int = 0
    level_7: int = 0
    level_8: int = 0
    level_9: int = 0

@dataclass(slots=True)
class Spellcasting:
    casting_ability: str | None = None

    spell_attack_bonus: int = 0
    spell_save_dc: int = 8

    slots_current: SpellSlots = field(default_factory=SpellSlots)
    slots_max: SpellSlots = field(default_factory=SpellSlots)

    prepared_spells: list[str] = field(default_factory=list)
    known_spells: list[str] = field(default_factory=list)

@dataclass(slots=True)
class Proficiencies:
    armor: list[str] = field(default_factory=list)
    weapons: list[str] = field(default_factory=list)
    tools: list[str] = field(default_factory=list)
    languages: list[str] = field(default_factory=list)

@dataclass(slots=True)
class Defenses:
    resistances: list[str] = field(default_factory=list)
    immunities: list[str] = field(default_factory=list)
    vulnerabilities: list[str] = field(default_factory=list)

    condition_immunities: list[str] = field(default_factory=list)

@dataclass(slots=True)
class CharacterFeature:
    id: str
    source: str

    name: str
    description: str

    uses_current: int | None = None
    uses_max: int | None = None



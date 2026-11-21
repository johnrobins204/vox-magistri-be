
from dataclasses import dataclass, field

@dataclass(slots=True)
class Character:
    id: str

    identity: CharacterIdentity

    abilities: AbilityScores

    classes: CharacterClasses

    hp: HitPoints

    combat: CombatStats

    saves: AbilitySaveState

    skills: Skills

    spellcasting: Spellcasting

    proficiencies: Proficiencies

    defenses: Defenses

    advancement: Advancement

    resources: ResourcePool

    currency: Currency

    inventory: list[InventoryItem] = field(default_factory=list)

    features: list[CharacterFeature] = field(default_factory=list)

    effects: list[ActiveEffect] = field(default_factory=list)

    conditions: list[Condition] = field(default_factory=list)
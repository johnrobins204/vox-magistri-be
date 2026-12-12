from typing import Annotated, Literal

from pydantic import Field, StringConstraints

from app.models.base import MutableDomainModel

Slug = Annotated[
    str,
    StringConstraints(pattern=r"^(?:|[a-z0-9]+(?:-[a-z0-9]+)*)$", max_length=64),
]

TraitText = Annotated[
    str,
    StringConstraints(strip_whitespace=True, min_length=1, max_length=300),
]

Alignment = Literal[
    "lawful_good",
    "neutral_good",
    "chaotic_good",
    "lawful_neutral",
    "true_neutral",
    "chaotic_neutral",
    "lawful_evil",
    "neutral_evil",
    "chaotic_evil",
    "unaligned",
]
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


class CharacterIdentity(MutableDomainModel):
    """Biographical state and catalog selections for a character."""

    species_slug: Slug = ""
    subspecies_slug: Slug = ""
    background_slug: Slug = ""
    alignment: Alignment | None = None
    pronouns: str = Field(default="", max_length=80)

    name: str = Field(..., min_length=1, max_length=60)

    age: str = Field(default="", max_length=80)
    height: str = Field(default="", max_length=40)
    weight: str = Field(default="", max_length=40)
    eyes: str = Field(default="", max_length=80)
    skin: str = Field(default="", max_length=80)
    hair: str = Field(default="", max_length=80)

    appearance: str = Field(default="", max_length=2000)
    personality_traits: list[TraitText] = Field(default_factory=list, max_length=10)
    ideals: list[TraitText] = Field(default_factory=list, max_length=10)
    bonds: list[TraitText] = Field(default_factory=list, max_length=10)
    flaws: list[TraitText] = Field(default_factory=list, max_length=10)
    backstory: str = Field(default="", max_length=10000)

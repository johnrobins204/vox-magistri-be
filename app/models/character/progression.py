from __future__ import annotations

import math
from typing import Literal

from pydantic import Field

from app.models.base import DomainInvariantError, MutableDomainModel

RechargeTrigger = Literal["none", "short_rest", "long_rest", "dawn", "turn"]


class ClassLevel(MutableDomainModel):
    """Single class track supporting single-class and multiclass characters."""

    class_slug: str = Field(min_length=1)
    subclass_slug: str = ""
    level: int = Field(default=1, ge=1, le=20)
    hit_die_sides: int = Field(default=8, ge=4, le=12)
    hit_dice_used: int = Field(default=0, ge=0)

    @property
    def hit_dice_remaining(self) -> int:
        return max(0, self.level - self.hit_dice_used)

    def spend_hit_die(self, count: int = 1) -> None:
        if count < 1:
            raise DomainInvariantError("Must spend at least 1 hit die")
        if self.hit_dice_remaining < count:
            raise DomainInvariantError(f"Not enough d{self.hit_die_sides} hit dice remaining")
        self.hit_dice_used += count

    def recover_hit_dice(self, count: int) -> int:
        if count < 0:
            raise DomainInvariantError("Recovery count cannot be negative")
        restored = min(self.hit_dice_used, count)
        self.hit_dice_used -= restored
        return restored


class FeatureResource(MutableDomainModel):
    """Tracked class feature, racial trait, or feat with optional limited uses."""

    slug: str = Field(min_length=1)
    name: str = Field(min_length=1)
    source: str = ""
    description: str = ""
    max_uses: int | None = Field(default=None, ge=0)
    uses_remaining: int | None = Field(default=None, ge=0)
    recharge_on: RechargeTrigger = "none"

    def expend(self, uses: int = 1) -> None:
        if self.max_uses is None or self.uses_remaining is None:
            return
        if uses < 1:
            raise DomainInvariantError("Must expend at least 1 use")
        if self.uses_remaining < uses:
            raise DomainInvariantError(f"Insufficient uses of {self.name}")
        self.uses_remaining -= uses

    def restore(self) -> None:
        if self.max_uses is not None:
            self.uses_remaining = self.max_uses


class CharacterProgression(MutableDomainModel):
    """Tracks class levels, XP, feats, and limited-use features."""

    classes: list[ClassLevel] = Field(default_factory=list)
    xp: int = Field(default=0, ge=0)
    milestone_leveling: bool = True
    feats: list[str] = Field(default_factory=list)
    features: list[FeatureResource] = Field(default_factory=list)

    @property
    def total_level(self) -> int:
        if not self.classes:
            return 1
        return min(20, sum(c.level for c in self.classes))

    @property
    def proficiency_bonus(self) -> int:
        return math.ceil(self.total_level / 4) + 1

    @property
    def primary_class_slug(self) -> str:
        return self.classes[0].class_slug if self.classes else ""

    def add_or_advance_class(
        self,
        class_slug: str,
        *,
        hit_die_sides: int = 8,
        subclass_slug: str = "",
    ) -> ClassLevel:
        total = sum(class_level.level for class_level in self.classes)
        if total >= 20:
            raise DomainInvariantError("Character is already at maximum level 20")
        for existing in self.classes:
            if existing.class_slug == class_slug:
                existing.level += 1
                if subclass_slug:
                    existing.subclass_slug = subclass_slug
                return existing
        created = ClassLevel(
            class_slug=class_slug,
            subclass_slug=subclass_slug,
            level=1,
            hit_die_sides=hit_die_sides,
        )
        self.classes.append(created)
        return created

    def recharge_features(self, trigger: Literal["short_rest", "long_rest", "dawn"]) -> None:
        for feature in self.features:
            if trigger == "long_rest" and feature.recharge_on in ("short_rest", "long_rest"):
                feature.restore()
            elif feature.recharge_on == trigger:
                feature.restore()

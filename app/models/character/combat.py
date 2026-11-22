from __future__ import annotations

from pydantic import Field, model_validator

from app.models.base import DomainInvariantError, MutableDomainModel


class DeathSaves(MutableDomainModel):
    """Tracks death saving throw successes and failures (0..3)."""

    successes: int = Field(default=0, ge=0, le=3)
    failures: int = Field(default=0, ge=0, le=3)

    @property
    def is_stabilized(self) -> bool:
        return self.successes >= 3

    @property
    def is_dead(self) -> bool:
        return self.failures >= 3

    def record_success(self, count: int = 1) -> None:
        self.successes = min(3, self.successes + max(0, count))

    def record_failure(self, count: int = 1) -> None:
        self.failures = min(3, self.failures + max(0, count))

    def reset(self) -> None:
        self.successes = 0
        self.failures = 0


class HitPoints(MutableDomainModel):
    """Mutable hit point pool with temp HP absorption and clamping."""

    max_hp: int = Field(default=10, ge=1)
    current_hp: int = Field(default=10, ge=0)
    temp_hp: int = Field(default=0, ge=0)

    @model_validator(mode="after")
    def _clamp_hp(self) -> HitPoints:
        if self.current_hp > self.max_hp:
            self.current_hp = self.max_hp
        return self

    @property
    def is_bloodied(self) -> bool:
        return self.current_hp <= (self.max_hp // 2)

    @property
    def is_zero(self) -> bool:
        return self.current_hp == 0

    def apply_damage(self, amount: int) -> dict[str, int]:
        if amount < 0:
            raise DomainInvariantError(f"Damage cannot be negative: {amount}")
        absorbed = min(self.temp_hp, amount)
        self.temp_hp -= absorbed
        remaining = amount - absorbed
        hp_lost = min(self.current_hp, remaining)
        self.current_hp -= hp_lost
        return {
            "absorbed_by_temp_hp": absorbed,
            "hp_lost": hp_lost,
            "overflow_damage": remaining - hp_lost,
            "current_hp": self.current_hp,
            "temp_hp": self.temp_hp,
        }

    def heal(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError(f"Healing cannot be negative: {amount}")
        before = self.current_hp
        self.current_hp = min(self.max_hp, self.current_hp + amount)
        return self.current_hp - before

    def grant_temp_hp(self, amount: int) -> int:
        if amount < 0:
            raise DomainInvariantError(f"Temp HP cannot be negative: {amount}")
        self.temp_hp = max(self.temp_hp, amount)
        return self.temp_hp


class MovementSpeeds(MutableDomainModel):
    walk: int = Field(default=30, ge=0)
    fly: int = Field(default=0, ge=0)
    swim: int = Field(default=0, ge=0)
    climb: int = Field(default=0, ge=0)
    burrow: int = Field(default=0, ge=0)


class CombatStats(MutableDomainModel):
    """Combat vitals, AC overrides, initiative bonuses, and speeds."""

    hp: HitPoints = Field(default_factory=HitPoints)
    death_saves: DeathSaves = Field(default_factory=DeathSaves)
    base_unarmored_ac: int = Field(default=10, ge=0)
    ac_bonus: int = 0
    initiative_bonus: int = 0
    speeds: MovementSpeeds = Field(default_factory=MovementSpeeds)
    attacks_per_action: int = Field(default=1, ge=1)
    heroic_inspiration: bool = False

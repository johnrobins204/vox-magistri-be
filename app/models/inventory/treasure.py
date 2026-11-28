from __future__ import annotations

from decimal import Decimal
from enum import StrEnum

from pydantic import Field

from app.models.base import DomainInvariantError, MutableDomainModel


class Currency(StrEnum):
    CP = "cp"
    SP = "sp"
    EP = "ep"
    GP = "gp"
    PP = "pp"


COIN_CP_RATES: dict[Currency, int] = {
    Currency.CP: 1,
    Currency.SP: 10,
    Currency.EP: 50,
    Currency.GP: 100,
    Currency.PP: 1000,
}

COIN_GP_RATES: dict[Currency, Decimal] = {
    Currency.CP: Decimal("0.01"),
    Currency.SP: Decimal("0.1"),
    Currency.EP: Decimal("0.5"),
    Currency.GP: Decimal("1"),
    Currency.PP: Decimal("10"),
}


class ValuablesCategory(StrEnum):
    GEM = "gem"
    ART_OBJECT = "art_object"
    TRADE_GOOD = "trade_good"
    BULLION = "bullion"
    OTHER = "other"


class ValuablesEntry(MutableDomainModel):
    name: str = Field(..., min_length=1, max_length=120)
    category: ValuablesCategory = ValuablesCategory.OTHER
    unit_value_gp: Decimal = Field(default=Decimal("0"), ge=Decimal("0"))
    quantity: int = Field(default=1, ge=1)
    unit_weight_lb: Decimal = Field(default=Decimal("0"), ge=Decimal("0"))
    appraised: bool = True
    notes: str = ""
    location: str = "carried"

    @property
    def total_value_gp(self) -> Decimal:
        return self.unit_value_gp * self.quantity

    @property
    def total_weight_lb(self) -> Decimal:
        return self.unit_weight_lb * self.quantity


class CurrencyPurse(MutableDomainModel):
    cp: int = Field(default=0, ge=0)
    sp: int = Field(default=0, ge=0)
    ep: int = Field(default=0, ge=0)
    gp: int = Field(default=0, ge=0)
    pp: int = Field(default=0, ge=0)

    @property
    def total_coin_count(self) -> int:
        return self.cp + self.sp + self.ep + self.gp + self.pp

    @property
    def total_cp(self) -> int:
        return self.cp + self.sp * 10 + self.ep * 50 + self.gp * 100 + self.pp * 1000

    @property
    def total_gp(self) -> Decimal:
        return Decimal(self.total_cp) / Decimal(100)

    @property
    def total_weight_lb(self) -> Decimal:
        return Decimal(self.total_coin_count) / Decimal(50)

    def can_afford_cp(self, amount_cp: int) -> bool:
        return self.total_cp >= amount_cp

    def can_afford_gp(self, amount_gp: Decimal | int | float) -> bool:
        cost_cp = int(Decimal(str(amount_gp)) * 100)
        return self.total_cp >= cost_cp

    def add(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
        self.cp += cp
        self.sp += sp
        self.ep += ep
        self.gp += gp
        self.pp += pp
        self.touch()

    def spend(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
            if getattr(self, denom) < delta:
                raise DomainInvariantError(f"insufficient {denom}")
        self.cp -= cp
        self.sp -= sp
        self.ep -= ep
        self.gp -= gp
        self.pp -= pp
        self.touch()

    def spend_cp(self, amount_cp: int) -> None:
        if amount_cp < 0:
            raise DomainInvariantError("spend amount must be non-negative")
        if amount_cp > self.total_cp:
            raise DomainInvariantError("insufficient funds")
        remaining_cp = self.total_cp - amount_cp
        self.pp, remaining_cp = divmod(remaining_cp, 1000)
        self.gp, remaining_cp = divmod(remaining_cp, 100)
        self.ep = 0
        self.sp, self.cp = divmod(remaining_cp, 10)
        self.touch()

    def spend_gp(self, amount_gp: Decimal | int | float) -> None:
        cost_cp = int(Decimal(str(amount_gp)) * 100)
        self.spend_cp(cost_cp)


class Treasure(MutableDomainModel):
    purse: CurrencyPurse = Field(default_factory=CurrencyPurse)
    valuables: list[ValuablesEntry] = Field(default_factory=list)
    coin_weight_divisor: int = Field(default=50, gt=0)

    @property
    def total_coin_count(self) -> int:
        return self.purse.total_coin_count

    @property
    def coin_weight_lb(self) -> Decimal:
        return Decimal(self.total_coin_count) / Decimal(self.coin_weight_divisor)

    @property
    def coins_in_gp(self) -> Decimal:
        return self.purse.total_gp

    @property
    def valuables_in_gp(self) -> Decimal:
        return sum((item.total_value_gp for item in self.valuables), Decimal("0"))

    @property
    def total_value_gp(self) -> Decimal:
        return self.coins_in_gp + self.valuables_in_gp

    @property
    def total_weight_lb(self) -> Decimal:
        return self.coin_weight_lb + sum(
            (item.total_weight_lb for item in self.valuables), Decimal("0")
        )

    def add_coins(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError("coin amount must be non-negative")
        setattr(self.purse, currency.value, getattr(self.purse, currency.value) + amount)
        self.purse.touch()
        self.touch()

    def spend_coins(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError("coin amount must be non-negative")
        current = getattr(self.purse, currency.value)
        if amount > current:
            raise DomainInvariantError(
                f"insufficient {currency.value}: have {current}, need {amount}"
            )
        setattr(self.purse, currency.value, current - amount)
        self.purse.touch()
        self.touch()

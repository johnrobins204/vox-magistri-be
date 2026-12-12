from __future__ import annotations

from decimal import Decimal
from enum import StrEnum

from pydantic import Field

from app.models.base import DomainInvariantError, MutableDomainModel
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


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
mutants_xǁCurrencyPurseǁcan_afford_cp__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁcan_afford_gp__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁadd__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_cp__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_gp__mutmut: MutantDict = {}  # type: ignore # mutmut generated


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

    @_mutmut_mutated(mutants_xǁCurrencyPurseǁcan_afford_cp__mutmut)
    def can_afford_cp(self, amount_cp: int) -> bool:
        return self.total_cp >= amount_cp

    def xǁCurrencyPurseǁcan_afford_cp__mutmut_orig(self, amount_cp: int) -> bool:
        return self.total_cp >= amount_cp

    def xǁCurrencyPurseǁcan_afford_cp__mutmut_1(self, amount_cp: int) -> bool:
        return self.total_cp > amount_cp

    @_mutmut_mutated(mutants_xǁCurrencyPurseǁcan_afford_gp__mutmut)
    def can_afford_gp(self, amount_gp: Decimal | int | float) -> bool:
        cost_cp = int(Decimal(str(amount_gp)) * 100)
        return self.total_cp >= cost_cp

    def xǁCurrencyPurseǁcan_afford_gp__mutmut_orig(self, amount_gp: Decimal | int | float) -> bool:
        cost_cp = int(Decimal(str(amount_gp)) * 100)
        return self.total_cp >= cost_cp

    def xǁCurrencyPurseǁcan_afford_gp__mutmut_1(self, amount_gp: Decimal | int | float) -> bool:
        cost_cp = None
        return self.total_cp >= cost_cp

    def xǁCurrencyPurseǁcan_afford_gp__mutmut_2(self, amount_gp: Decimal | int | float) -> bool:
        cost_cp = int(None)
        return self.total_cp >= cost_cp

    def xǁCurrencyPurseǁcan_afford_gp__mutmut_3(self, amount_gp: Decimal | int | float) -> bool:
        cost_cp = int(Decimal(str(amount_gp)) / 100)
        return self.total_cp >= cost_cp

    def xǁCurrencyPurseǁcan_afford_gp__mutmut_4(self, amount_gp: Decimal | int | float) -> bool:
        cost_cp = int(Decimal(None) * 100)
        return self.total_cp >= cost_cp

    def xǁCurrencyPurseǁcan_afford_gp__mutmut_5(self, amount_gp: Decimal | int | float) -> bool:
        cost_cp = int(Decimal(str(None)) * 100)
        return self.total_cp >= cost_cp

    def xǁCurrencyPurseǁcan_afford_gp__mutmut_6(self, amount_gp: Decimal | int | float) -> bool:
        cost_cp = int(Decimal(str(amount_gp)) * 101)
        return self.total_cp >= cost_cp

    def xǁCurrencyPurseǁcan_afford_gp__mutmut_7(self, amount_gp: Decimal | int | float) -> bool:
        cost_cp = int(Decimal(str(amount_gp)) * 100)
        return self.total_cp > cost_cp

    @_mutmut_mutated(mutants_xǁCurrencyPurseǁadd__mutmut)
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

    def xǁCurrencyPurseǁadd__mutmut_orig(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
        self.cp += cp
        self.sp += sp
        self.ep += ep
        self.gp += gp
        self.pp += pp
        self.touch()

    def xǁCurrencyPurseǁadd__mutmut_1(self, *, cp: int = 1, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
        self.cp += cp
        self.sp += sp
        self.ep += ep
        self.gp += gp
        self.pp += pp
        self.touch()

    def xǁCurrencyPurseǁadd__mutmut_2(self, *, cp: int = 0, sp: int = 1, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
        self.cp += cp
        self.sp += sp
        self.ep += ep
        self.gp += gp
        self.pp += pp
        self.touch()

    def xǁCurrencyPurseǁadd__mutmut_3(self, *, cp: int = 0, sp: int = 0, ep: int = 1, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
        self.cp += cp
        self.sp += sp
        self.ep += ep
        self.gp += gp
        self.pp += pp
        self.touch()

    def xǁCurrencyPurseǁadd__mutmut_4(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 1, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
        self.cp += cp
        self.sp += sp
        self.ep += ep
        self.gp += gp
        self.pp += pp
        self.touch()

    def xǁCurrencyPurseǁadd__mutmut_5(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 1) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
        self.cp += cp
        self.sp += sp
        self.ep += ep
        self.gp += gp
        self.pp += pp
        self.touch()

    def xǁCurrencyPurseǁadd__mutmut_6(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("XXcpXX", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
        self.cp += cp
        self.sp += sp
        self.ep += ep
        self.gp += gp
        self.pp += pp
        self.touch()

    def xǁCurrencyPurseǁadd__mutmut_7(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("CP", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
        self.cp += cp
        self.sp += sp
        self.ep += ep
        self.gp += gp
        self.pp += pp
        self.touch()

    def xǁCurrencyPurseǁadd__mutmut_8(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("XXspXX", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
        self.cp += cp
        self.sp += sp
        self.ep += ep
        self.gp += gp
        self.pp += pp
        self.touch()

    def xǁCurrencyPurseǁadd__mutmut_9(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("SP", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
        self.cp += cp
        self.sp += sp
        self.ep += ep
        self.gp += gp
        self.pp += pp
        self.touch()

    def xǁCurrencyPurseǁadd__mutmut_10(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("XXepXX", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
        self.cp += cp
        self.sp += sp
        self.ep += ep
        self.gp += gp
        self.pp += pp
        self.touch()

    def xǁCurrencyPurseǁadd__mutmut_11(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("EP", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
        self.cp += cp
        self.sp += sp
        self.ep += ep
        self.gp += gp
        self.pp += pp
        self.touch()

    def xǁCurrencyPurseǁadd__mutmut_12(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("XXgpXX", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
        self.cp += cp
        self.sp += sp
        self.ep += ep
        self.gp += gp
        self.pp += pp
        self.touch()

    def xǁCurrencyPurseǁadd__mutmut_13(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("GP", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
        self.cp += cp
        self.sp += sp
        self.ep += ep
        self.gp += gp
        self.pp += pp
        self.touch()

    def xǁCurrencyPurseǁadd__mutmut_14(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("XXppXX", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
        self.cp += cp
        self.sp += sp
        self.ep += ep
        self.gp += gp
        self.pp += pp
        self.touch()

    def xǁCurrencyPurseǁadd__mutmut_15(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("PP", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
        self.cp += cp
        self.sp += sp
        self.ep += ep
        self.gp += gp
        self.pp += pp
        self.touch()

    def xǁCurrencyPurseǁadd__mutmut_16(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta <= 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
        self.cp += cp
        self.sp += sp
        self.ep += ep
        self.gp += gp
        self.pp += pp
        self.touch()

    def xǁCurrencyPurseǁadd__mutmut_17(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 1:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
        self.cp += cp
        self.sp += sp
        self.ep += ep
        self.gp += gp
        self.pp += pp
        self.touch()

    def xǁCurrencyPurseǁadd__mutmut_18(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(None)
        self.cp += cp
        self.sp += sp
        self.ep += ep
        self.gp += gp
        self.pp += pp
        self.touch()

    def xǁCurrencyPurseǁadd__mutmut_19(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
        self.cp = cp
        self.sp += sp
        self.ep += ep
        self.gp += gp
        self.pp += pp
        self.touch()

    def xǁCurrencyPurseǁadd__mutmut_20(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
        self.cp -= cp
        self.sp += sp
        self.ep += ep
        self.gp += gp
        self.pp += pp
        self.touch()

    def xǁCurrencyPurseǁadd__mutmut_21(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
        self.cp += cp
        self.sp = sp
        self.ep += ep
        self.gp += gp
        self.pp += pp
        self.touch()

    def xǁCurrencyPurseǁadd__mutmut_22(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
        self.cp += cp
        self.sp -= sp
        self.ep += ep
        self.gp += gp
        self.pp += pp
        self.touch()

    def xǁCurrencyPurseǁadd__mutmut_23(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
        self.cp += cp
        self.sp += sp
        self.ep = ep
        self.gp += gp
        self.pp += pp
        self.touch()

    def xǁCurrencyPurseǁadd__mutmut_24(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
        self.cp += cp
        self.sp += sp
        self.ep -= ep
        self.gp += gp
        self.pp += pp
        self.touch()

    def xǁCurrencyPurseǁadd__mutmut_25(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
        self.cp += cp
        self.sp += sp
        self.ep += ep
        self.gp = gp
        self.pp += pp
        self.touch()

    def xǁCurrencyPurseǁadd__mutmut_26(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
        self.cp += cp
        self.sp += sp
        self.ep += ep
        self.gp -= gp
        self.pp += pp
        self.touch()

    def xǁCurrencyPurseǁadd__mutmut_27(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
        self.cp += cp
        self.sp += sp
        self.ep += ep
        self.gp += gp
        self.pp = pp
        self.touch()

    def xǁCurrencyPurseǁadd__mutmut_28(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
        self.cp += cp
        self.sp += sp
        self.ep += ep
        self.gp += gp
        self.pp -= pp
        self.touch()

    @_mutmut_mutated(mutants_xǁCurrencyPurseǁspend__mutmut)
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

    def xǁCurrencyPurseǁspend__mutmut_orig(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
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

    def xǁCurrencyPurseǁspend__mutmut_1(self, *, cp: int = 1, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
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

    def xǁCurrencyPurseǁspend__mutmut_2(self, *, cp: int = 0, sp: int = 1, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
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

    def xǁCurrencyPurseǁspend__mutmut_3(self, *, cp: int = 0, sp: int = 0, ep: int = 1, gp: int = 0, pp: int = 0) -> None:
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

    def xǁCurrencyPurseǁspend__mutmut_4(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 1, pp: int = 0) -> None:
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

    def xǁCurrencyPurseǁspend__mutmut_5(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 1) -> None:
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

    def xǁCurrencyPurseǁspend__mutmut_6(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("XXcpXX", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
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

    def xǁCurrencyPurseǁspend__mutmut_7(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("CP", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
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

    def xǁCurrencyPurseǁspend__mutmut_8(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("XXspXX", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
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

    def xǁCurrencyPurseǁspend__mutmut_9(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("SP", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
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

    def xǁCurrencyPurseǁspend__mutmut_10(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("XXepXX", ep), ("gp", gp), ("pp", pp)):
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

    def xǁCurrencyPurseǁspend__mutmut_11(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("EP", ep), ("gp", gp), ("pp", pp)):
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

    def xǁCurrencyPurseǁspend__mutmut_12(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("XXgpXX", gp), ("pp", pp)):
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

    def xǁCurrencyPurseǁspend__mutmut_13(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("GP", gp), ("pp", pp)):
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

    def xǁCurrencyPurseǁspend__mutmut_14(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("XXppXX", pp)):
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

    def xǁCurrencyPurseǁspend__mutmut_15(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("PP", pp)):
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

    def xǁCurrencyPurseǁspend__mutmut_16(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta <= 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
            if getattr(self, denom) < delta:
                raise DomainInvariantError(f"insufficient {denom}")
        self.cp -= cp
        self.sp -= sp
        self.ep -= ep
        self.gp -= gp
        self.pp -= pp
        self.touch()

    def xǁCurrencyPurseǁspend__mutmut_17(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 1:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
            if getattr(self, denom) < delta:
                raise DomainInvariantError(f"insufficient {denom}")
        self.cp -= cp
        self.sp -= sp
        self.ep -= ep
        self.gp -= gp
        self.pp -= pp
        self.touch()

    def xǁCurrencyPurseǁspend__mutmut_18(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(None)
            if getattr(self, denom) < delta:
                raise DomainInvariantError(f"insufficient {denom}")
        self.cp -= cp
        self.sp -= sp
        self.ep -= ep
        self.gp -= gp
        self.pp -= pp
        self.touch()

    def xǁCurrencyPurseǁspend__mutmut_19(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
            if getattr(None, denom) < delta:
                raise DomainInvariantError(f"insufficient {denom}")
        self.cp -= cp
        self.sp -= sp
        self.ep -= ep
        self.gp -= gp
        self.pp -= pp
        self.touch()

    def xǁCurrencyPurseǁspend__mutmut_20(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
            if getattr(self, None) < delta:
                raise DomainInvariantError(f"insufficient {denom}")
        self.cp -= cp
        self.sp -= sp
        self.ep -= ep
        self.gp -= gp
        self.pp -= pp
        self.touch()

    def xǁCurrencyPurseǁspend__mutmut_21(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
            if getattr(denom) < delta:
                raise DomainInvariantError(f"insufficient {denom}")
        self.cp -= cp
        self.sp -= sp
        self.ep -= ep
        self.gp -= gp
        self.pp -= pp
        self.touch()

    def xǁCurrencyPurseǁspend__mutmut_22(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
            if getattr(self, ) < delta:
                raise DomainInvariantError(f"insufficient {denom}")
        self.cp -= cp
        self.sp -= sp
        self.ep -= ep
        self.gp -= gp
        self.pp -= pp
        self.touch()

    def xǁCurrencyPurseǁspend__mutmut_23(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
            if getattr(self, denom) <= delta:
                raise DomainInvariantError(f"insufficient {denom}")
        self.cp -= cp
        self.sp -= sp
        self.ep -= ep
        self.gp -= gp
        self.pp -= pp
        self.touch()

    def xǁCurrencyPurseǁspend__mutmut_24(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
            if getattr(self, denom) < delta:
                raise DomainInvariantError(None)
        self.cp -= cp
        self.sp -= sp
        self.ep -= ep
        self.gp -= gp
        self.pp -= pp
        self.touch()

    def xǁCurrencyPurseǁspend__mutmut_25(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
            if getattr(self, denom) < delta:
                raise DomainInvariantError(f"insufficient {denom}")
        self.cp = cp
        self.sp -= sp
        self.ep -= ep
        self.gp -= gp
        self.pp -= pp
        self.touch()

    def xǁCurrencyPurseǁspend__mutmut_26(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
            if getattr(self, denom) < delta:
                raise DomainInvariantError(f"insufficient {denom}")
        self.cp += cp
        self.sp -= sp
        self.ep -= ep
        self.gp -= gp
        self.pp -= pp
        self.touch()

    def xǁCurrencyPurseǁspend__mutmut_27(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
            if getattr(self, denom) < delta:
                raise DomainInvariantError(f"insufficient {denom}")
        self.cp -= cp
        self.sp = sp
        self.ep -= ep
        self.gp -= gp
        self.pp -= pp
        self.touch()

    def xǁCurrencyPurseǁspend__mutmut_28(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
            if getattr(self, denom) < delta:
                raise DomainInvariantError(f"insufficient {denom}")
        self.cp -= cp
        self.sp += sp
        self.ep -= ep
        self.gp -= gp
        self.pp -= pp
        self.touch()

    def xǁCurrencyPurseǁspend__mutmut_29(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
            if getattr(self, denom) < delta:
                raise DomainInvariantError(f"insufficient {denom}")
        self.cp -= cp
        self.sp -= sp
        self.ep = ep
        self.gp -= gp
        self.pp -= pp
        self.touch()

    def xǁCurrencyPurseǁspend__mutmut_30(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
            if getattr(self, denom) < delta:
                raise DomainInvariantError(f"insufficient {denom}")
        self.cp -= cp
        self.sp -= sp
        self.ep += ep
        self.gp -= gp
        self.pp -= pp
        self.touch()

    def xǁCurrencyPurseǁspend__mutmut_31(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
            if getattr(self, denom) < delta:
                raise DomainInvariantError(f"insufficient {denom}")
        self.cp -= cp
        self.sp -= sp
        self.ep -= ep
        self.gp = gp
        self.pp -= pp
        self.touch()

    def xǁCurrencyPurseǁspend__mutmut_32(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
            if getattr(self, denom) < delta:
                raise DomainInvariantError(f"insufficient {denom}")
        self.cp -= cp
        self.sp -= sp
        self.ep -= ep
        self.gp += gp
        self.pp -= pp
        self.touch()

    def xǁCurrencyPurseǁspend__mutmut_33(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
            if getattr(self, denom) < delta:
                raise DomainInvariantError(f"insufficient {denom}")
        self.cp -= cp
        self.sp -= sp
        self.ep -= ep
        self.gp -= gp
        self.pp = pp
        self.touch()

    def xǁCurrencyPurseǁspend__mutmut_34(self, *, cp: int = 0, sp: int = 0, ep: int = 0, gp: int = 0, pp: int = 0) -> None:
        for denom, delta in (("cp", cp), ("sp", sp), ("ep", ep), ("gp", gp), ("pp", pp)):
            if delta < 0:
                raise DomainInvariantError(f"{denom} delta must be non-negative")
            if getattr(self, denom) < delta:
                raise DomainInvariantError(f"insufficient {denom}")
        self.cp -= cp
        self.sp -= sp
        self.ep -= ep
        self.gp -= gp
        self.pp += pp
        self.touch()

    @_mutmut_mutated(mutants_xǁCurrencyPurseǁspend_cp__mutmut)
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

    def xǁCurrencyPurseǁspend_cp__mutmut_orig(self, amount_cp: int) -> None:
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

    def xǁCurrencyPurseǁspend_cp__mutmut_1(self, amount_cp: int) -> None:
        if amount_cp <= 0:
            raise DomainInvariantError("spend amount must be non-negative")
        if amount_cp > self.total_cp:
            raise DomainInvariantError("insufficient funds")
        remaining_cp = self.total_cp - amount_cp
        self.pp, remaining_cp = divmod(remaining_cp, 1000)
        self.gp, remaining_cp = divmod(remaining_cp, 100)
        self.ep = 0
        self.sp, self.cp = divmod(remaining_cp, 10)
        self.touch()

    def xǁCurrencyPurseǁspend_cp__mutmut_2(self, amount_cp: int) -> None:
        if amount_cp < 1:
            raise DomainInvariantError("spend amount must be non-negative")
        if amount_cp > self.total_cp:
            raise DomainInvariantError("insufficient funds")
        remaining_cp = self.total_cp - amount_cp
        self.pp, remaining_cp = divmod(remaining_cp, 1000)
        self.gp, remaining_cp = divmod(remaining_cp, 100)
        self.ep = 0
        self.sp, self.cp = divmod(remaining_cp, 10)
        self.touch()

    def xǁCurrencyPurseǁspend_cp__mutmut_3(self, amount_cp: int) -> None:
        if amount_cp < 0:
            raise DomainInvariantError(None)
        if amount_cp > self.total_cp:
            raise DomainInvariantError("insufficient funds")
        remaining_cp = self.total_cp - amount_cp
        self.pp, remaining_cp = divmod(remaining_cp, 1000)
        self.gp, remaining_cp = divmod(remaining_cp, 100)
        self.ep = 0
        self.sp, self.cp = divmod(remaining_cp, 10)
        self.touch()

    def xǁCurrencyPurseǁspend_cp__mutmut_4(self, amount_cp: int) -> None:
        if amount_cp < 0:
            raise DomainInvariantError("XXspend amount must be non-negativeXX")
        if amount_cp > self.total_cp:
            raise DomainInvariantError("insufficient funds")
        remaining_cp = self.total_cp - amount_cp
        self.pp, remaining_cp = divmod(remaining_cp, 1000)
        self.gp, remaining_cp = divmod(remaining_cp, 100)
        self.ep = 0
        self.sp, self.cp = divmod(remaining_cp, 10)
        self.touch()

    def xǁCurrencyPurseǁspend_cp__mutmut_5(self, amount_cp: int) -> None:
        if amount_cp < 0:
            raise DomainInvariantError("SPEND AMOUNT MUST BE NON-NEGATIVE")
        if amount_cp > self.total_cp:
            raise DomainInvariantError("insufficient funds")
        remaining_cp = self.total_cp - amount_cp
        self.pp, remaining_cp = divmod(remaining_cp, 1000)
        self.gp, remaining_cp = divmod(remaining_cp, 100)
        self.ep = 0
        self.sp, self.cp = divmod(remaining_cp, 10)
        self.touch()

    def xǁCurrencyPurseǁspend_cp__mutmut_6(self, amount_cp: int) -> None:
        if amount_cp < 0:
            raise DomainInvariantError("spend amount must be non-negative")
        if amount_cp >= self.total_cp:
            raise DomainInvariantError("insufficient funds")
        remaining_cp = self.total_cp - amount_cp
        self.pp, remaining_cp = divmod(remaining_cp, 1000)
        self.gp, remaining_cp = divmod(remaining_cp, 100)
        self.ep = 0
        self.sp, self.cp = divmod(remaining_cp, 10)
        self.touch()

    def xǁCurrencyPurseǁspend_cp__mutmut_7(self, amount_cp: int) -> None:
        if amount_cp < 0:
            raise DomainInvariantError("spend amount must be non-negative")
        if amount_cp > self.total_cp:
            raise DomainInvariantError(None)
        remaining_cp = self.total_cp - amount_cp
        self.pp, remaining_cp = divmod(remaining_cp, 1000)
        self.gp, remaining_cp = divmod(remaining_cp, 100)
        self.ep = 0
        self.sp, self.cp = divmod(remaining_cp, 10)
        self.touch()

    def xǁCurrencyPurseǁspend_cp__mutmut_8(self, amount_cp: int) -> None:
        if amount_cp < 0:
            raise DomainInvariantError("spend amount must be non-negative")
        if amount_cp > self.total_cp:
            raise DomainInvariantError("XXinsufficient fundsXX")
        remaining_cp = self.total_cp - amount_cp
        self.pp, remaining_cp = divmod(remaining_cp, 1000)
        self.gp, remaining_cp = divmod(remaining_cp, 100)
        self.ep = 0
        self.sp, self.cp = divmod(remaining_cp, 10)
        self.touch()

    def xǁCurrencyPurseǁspend_cp__mutmut_9(self, amount_cp: int) -> None:
        if amount_cp < 0:
            raise DomainInvariantError("spend amount must be non-negative")
        if amount_cp > self.total_cp:
            raise DomainInvariantError("INSUFFICIENT FUNDS")
        remaining_cp = self.total_cp - amount_cp
        self.pp, remaining_cp = divmod(remaining_cp, 1000)
        self.gp, remaining_cp = divmod(remaining_cp, 100)
        self.ep = 0
        self.sp, self.cp = divmod(remaining_cp, 10)
        self.touch()

    def xǁCurrencyPurseǁspend_cp__mutmut_10(self, amount_cp: int) -> None:
        if amount_cp < 0:
            raise DomainInvariantError("spend amount must be non-negative")
        if amount_cp > self.total_cp:
            raise DomainInvariantError("insufficient funds")
        remaining_cp = None
        self.pp, remaining_cp = divmod(remaining_cp, 1000)
        self.gp, remaining_cp = divmod(remaining_cp, 100)
        self.ep = 0
        self.sp, self.cp = divmod(remaining_cp, 10)
        self.touch()

    def xǁCurrencyPurseǁspend_cp__mutmut_11(self, amount_cp: int) -> None:
        if amount_cp < 0:
            raise DomainInvariantError("spend amount must be non-negative")
        if amount_cp > self.total_cp:
            raise DomainInvariantError("insufficient funds")
        remaining_cp = self.total_cp + amount_cp
        self.pp, remaining_cp = divmod(remaining_cp, 1000)
        self.gp, remaining_cp = divmod(remaining_cp, 100)
        self.ep = 0
        self.sp, self.cp = divmod(remaining_cp, 10)
        self.touch()

    def xǁCurrencyPurseǁspend_cp__mutmut_12(self, amount_cp: int) -> None:
        if amount_cp < 0:
            raise DomainInvariantError("spend amount must be non-negative")
        if amount_cp > self.total_cp:
            raise DomainInvariantError("insufficient funds")
        remaining_cp = self.total_cp - amount_cp
        self.pp, remaining_cp = None
        self.gp, remaining_cp = divmod(remaining_cp, 100)
        self.ep = 0
        self.sp, self.cp = divmod(remaining_cp, 10)
        self.touch()

    def xǁCurrencyPurseǁspend_cp__mutmut_13(self, amount_cp: int) -> None:
        if amount_cp < 0:
            raise DomainInvariantError("spend amount must be non-negative")
        if amount_cp > self.total_cp:
            raise DomainInvariantError("insufficient funds")
        remaining_cp = self.total_cp - amount_cp
        self.pp, remaining_cp = divmod(None, 1000)
        self.gp, remaining_cp = divmod(remaining_cp, 100)
        self.ep = 0
        self.sp, self.cp = divmod(remaining_cp, 10)
        self.touch()

    def xǁCurrencyPurseǁspend_cp__mutmut_14(self, amount_cp: int) -> None:
        if amount_cp < 0:
            raise DomainInvariantError("spend amount must be non-negative")
        if amount_cp > self.total_cp:
            raise DomainInvariantError("insufficient funds")
        remaining_cp = self.total_cp - amount_cp
        self.pp, remaining_cp = divmod(remaining_cp, None)
        self.gp, remaining_cp = divmod(remaining_cp, 100)
        self.ep = 0
        self.sp, self.cp = divmod(remaining_cp, 10)
        self.touch()

    def xǁCurrencyPurseǁspend_cp__mutmut_15(self, amount_cp: int) -> None:
        if amount_cp < 0:
            raise DomainInvariantError("spend amount must be non-negative")
        if amount_cp > self.total_cp:
            raise DomainInvariantError("insufficient funds")
        remaining_cp = self.total_cp - amount_cp
        self.pp, remaining_cp = divmod(1000)
        self.gp, remaining_cp = divmod(remaining_cp, 100)
        self.ep = 0
        self.sp, self.cp = divmod(remaining_cp, 10)
        self.touch()

    def xǁCurrencyPurseǁspend_cp__mutmut_16(self, amount_cp: int) -> None:
        if amount_cp < 0:
            raise DomainInvariantError("spend amount must be non-negative")
        if amount_cp > self.total_cp:
            raise DomainInvariantError("insufficient funds")
        remaining_cp = self.total_cp - amount_cp
        self.pp, remaining_cp = divmod(remaining_cp, )
        self.gp, remaining_cp = divmod(remaining_cp, 100)
        self.ep = 0
        self.sp, self.cp = divmod(remaining_cp, 10)
        self.touch()

    def xǁCurrencyPurseǁspend_cp__mutmut_17(self, amount_cp: int) -> None:
        if amount_cp < 0:
            raise DomainInvariantError("spend amount must be non-negative")
        if amount_cp > self.total_cp:
            raise DomainInvariantError("insufficient funds")
        remaining_cp = self.total_cp - amount_cp
        self.pp, remaining_cp = divmod(remaining_cp, 1001)
        self.gp, remaining_cp = divmod(remaining_cp, 100)
        self.ep = 0
        self.sp, self.cp = divmod(remaining_cp, 10)
        self.touch()

    def xǁCurrencyPurseǁspend_cp__mutmut_18(self, amount_cp: int) -> None:
        if amount_cp < 0:
            raise DomainInvariantError("spend amount must be non-negative")
        if amount_cp > self.total_cp:
            raise DomainInvariantError("insufficient funds")
        remaining_cp = self.total_cp - amount_cp
        self.pp, remaining_cp = divmod(remaining_cp, 1000)
        self.gp, remaining_cp = None
        self.ep = 0
        self.sp, self.cp = divmod(remaining_cp, 10)
        self.touch()

    def xǁCurrencyPurseǁspend_cp__mutmut_19(self, amount_cp: int) -> None:
        if amount_cp < 0:
            raise DomainInvariantError("spend amount must be non-negative")
        if amount_cp > self.total_cp:
            raise DomainInvariantError("insufficient funds")
        remaining_cp = self.total_cp - amount_cp
        self.pp, remaining_cp = divmod(remaining_cp, 1000)
        self.gp, remaining_cp = divmod(None, 100)
        self.ep = 0
        self.sp, self.cp = divmod(remaining_cp, 10)
        self.touch()

    def xǁCurrencyPurseǁspend_cp__mutmut_20(self, amount_cp: int) -> None:
        if amount_cp < 0:
            raise DomainInvariantError("spend amount must be non-negative")
        if amount_cp > self.total_cp:
            raise DomainInvariantError("insufficient funds")
        remaining_cp = self.total_cp - amount_cp
        self.pp, remaining_cp = divmod(remaining_cp, 1000)
        self.gp, remaining_cp = divmod(remaining_cp, None)
        self.ep = 0
        self.sp, self.cp = divmod(remaining_cp, 10)
        self.touch()

    def xǁCurrencyPurseǁspend_cp__mutmut_21(self, amount_cp: int) -> None:
        if amount_cp < 0:
            raise DomainInvariantError("spend amount must be non-negative")
        if amount_cp > self.total_cp:
            raise DomainInvariantError("insufficient funds")
        remaining_cp = self.total_cp - amount_cp
        self.pp, remaining_cp = divmod(remaining_cp, 1000)
        self.gp, remaining_cp = divmod(100)
        self.ep = 0
        self.sp, self.cp = divmod(remaining_cp, 10)
        self.touch()

    def xǁCurrencyPurseǁspend_cp__mutmut_22(self, amount_cp: int) -> None:
        if amount_cp < 0:
            raise DomainInvariantError("spend amount must be non-negative")
        if amount_cp > self.total_cp:
            raise DomainInvariantError("insufficient funds")
        remaining_cp = self.total_cp - amount_cp
        self.pp, remaining_cp = divmod(remaining_cp, 1000)
        self.gp, remaining_cp = divmod(remaining_cp, )
        self.ep = 0
        self.sp, self.cp = divmod(remaining_cp, 10)
        self.touch()

    def xǁCurrencyPurseǁspend_cp__mutmut_23(self, amount_cp: int) -> None:
        if amount_cp < 0:
            raise DomainInvariantError("spend amount must be non-negative")
        if amount_cp > self.total_cp:
            raise DomainInvariantError("insufficient funds")
        remaining_cp = self.total_cp - amount_cp
        self.pp, remaining_cp = divmod(remaining_cp, 1000)
        self.gp, remaining_cp = divmod(remaining_cp, 101)
        self.ep = 0
        self.sp, self.cp = divmod(remaining_cp, 10)
        self.touch()

    def xǁCurrencyPurseǁspend_cp__mutmut_24(self, amount_cp: int) -> None:
        if amount_cp < 0:
            raise DomainInvariantError("spend amount must be non-negative")
        if amount_cp > self.total_cp:
            raise DomainInvariantError("insufficient funds")
        remaining_cp = self.total_cp - amount_cp
        self.pp, remaining_cp = divmod(remaining_cp, 1000)
        self.gp, remaining_cp = divmod(remaining_cp, 100)
        self.ep = None
        self.sp, self.cp = divmod(remaining_cp, 10)
        self.touch()

    def xǁCurrencyPurseǁspend_cp__mutmut_25(self, amount_cp: int) -> None:
        if amount_cp < 0:
            raise DomainInvariantError("spend amount must be non-negative")
        if amount_cp > self.total_cp:
            raise DomainInvariantError("insufficient funds")
        remaining_cp = self.total_cp - amount_cp
        self.pp, remaining_cp = divmod(remaining_cp, 1000)
        self.gp, remaining_cp = divmod(remaining_cp, 100)
        self.ep = 1
        self.sp, self.cp = divmod(remaining_cp, 10)
        self.touch()

    def xǁCurrencyPurseǁspend_cp__mutmut_26(self, amount_cp: int) -> None:
        if amount_cp < 0:
            raise DomainInvariantError("spend amount must be non-negative")
        if amount_cp > self.total_cp:
            raise DomainInvariantError("insufficient funds")
        remaining_cp = self.total_cp - amount_cp
        self.pp, remaining_cp = divmod(remaining_cp, 1000)
        self.gp, remaining_cp = divmod(remaining_cp, 100)
        self.ep = 0
        self.sp, self.cp = None
        self.touch()

    def xǁCurrencyPurseǁspend_cp__mutmut_27(self, amount_cp: int) -> None:
        if amount_cp < 0:
            raise DomainInvariantError("spend amount must be non-negative")
        if amount_cp > self.total_cp:
            raise DomainInvariantError("insufficient funds")
        remaining_cp = self.total_cp - amount_cp
        self.pp, remaining_cp = divmod(remaining_cp, 1000)
        self.gp, remaining_cp = divmod(remaining_cp, 100)
        self.ep = 0
        self.sp, self.cp = divmod(None, 10)
        self.touch()

    def xǁCurrencyPurseǁspend_cp__mutmut_28(self, amount_cp: int) -> None:
        if amount_cp < 0:
            raise DomainInvariantError("spend amount must be non-negative")
        if amount_cp > self.total_cp:
            raise DomainInvariantError("insufficient funds")
        remaining_cp = self.total_cp - amount_cp
        self.pp, remaining_cp = divmod(remaining_cp, 1000)
        self.gp, remaining_cp = divmod(remaining_cp, 100)
        self.ep = 0
        self.sp, self.cp = divmod(remaining_cp, None)
        self.touch()

    def xǁCurrencyPurseǁspend_cp__mutmut_29(self, amount_cp: int) -> None:
        if amount_cp < 0:
            raise DomainInvariantError("spend amount must be non-negative")
        if amount_cp > self.total_cp:
            raise DomainInvariantError("insufficient funds")
        remaining_cp = self.total_cp - amount_cp
        self.pp, remaining_cp = divmod(remaining_cp, 1000)
        self.gp, remaining_cp = divmod(remaining_cp, 100)
        self.ep = 0
        self.sp, self.cp = divmod(10)
        self.touch()

    def xǁCurrencyPurseǁspend_cp__mutmut_30(self, amount_cp: int) -> None:
        if amount_cp < 0:
            raise DomainInvariantError("spend amount must be non-negative")
        if amount_cp > self.total_cp:
            raise DomainInvariantError("insufficient funds")
        remaining_cp = self.total_cp - amount_cp
        self.pp, remaining_cp = divmod(remaining_cp, 1000)
        self.gp, remaining_cp = divmod(remaining_cp, 100)
        self.ep = 0
        self.sp, self.cp = divmod(remaining_cp, )
        self.touch()

    def xǁCurrencyPurseǁspend_cp__mutmut_31(self, amount_cp: int) -> None:
        if amount_cp < 0:
            raise DomainInvariantError("spend amount must be non-negative")
        if amount_cp > self.total_cp:
            raise DomainInvariantError("insufficient funds")
        remaining_cp = self.total_cp - amount_cp
        self.pp, remaining_cp = divmod(remaining_cp, 1000)
        self.gp, remaining_cp = divmod(remaining_cp, 100)
        self.ep = 0
        self.sp, self.cp = divmod(remaining_cp, 11)
        self.touch()

    @_mutmut_mutated(mutants_xǁCurrencyPurseǁspend_gp__mutmut)
    def spend_gp(self, amount_gp: Decimal | int | float) -> None:
        cost_cp = int(Decimal(str(amount_gp)) * 100)
        self.spend_cp(cost_cp)

    def xǁCurrencyPurseǁspend_gp__mutmut_orig(self, amount_gp: Decimal | int | float) -> None:
        cost_cp = int(Decimal(str(amount_gp)) * 100)
        self.spend_cp(cost_cp)

    def xǁCurrencyPurseǁspend_gp__mutmut_1(self, amount_gp: Decimal | int | float) -> None:
        cost_cp = None
        self.spend_cp(cost_cp)

    def xǁCurrencyPurseǁspend_gp__mutmut_2(self, amount_gp: Decimal | int | float) -> None:
        cost_cp = int(None)
        self.spend_cp(cost_cp)

    def xǁCurrencyPurseǁspend_gp__mutmut_3(self, amount_gp: Decimal | int | float) -> None:
        cost_cp = int(Decimal(str(amount_gp)) / 100)
        self.spend_cp(cost_cp)

    def xǁCurrencyPurseǁspend_gp__mutmut_4(self, amount_gp: Decimal | int | float) -> None:
        cost_cp = int(Decimal(None) * 100)
        self.spend_cp(cost_cp)

    def xǁCurrencyPurseǁspend_gp__mutmut_5(self, amount_gp: Decimal | int | float) -> None:
        cost_cp = int(Decimal(str(None)) * 100)
        self.spend_cp(cost_cp)

    def xǁCurrencyPurseǁspend_gp__mutmut_6(self, amount_gp: Decimal | int | float) -> None:
        cost_cp = int(Decimal(str(amount_gp)) * 101)
        self.spend_cp(cost_cp)

    def xǁCurrencyPurseǁspend_gp__mutmut_7(self, amount_gp: Decimal | int | float) -> None:
        cost_cp = int(Decimal(str(amount_gp)) * 100)
        self.spend_cp(None)

mutants_xǁCurrencyPurseǁcan_afford_cp__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁcan_afford_cp__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁcan_afford_cp__mutmut['xǁCurrencyPurseǁcan_afford_cp__mutmut_1'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁcan_afford_cp__mutmut_1') # type: ignore # mutmut generated

mutants_xǁCurrencyPurseǁcan_afford_gp__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁcan_afford_gp__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁcan_afford_gp__mutmut['xǁCurrencyPurseǁcan_afford_gp__mutmut_1'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁcan_afford_gp__mutmut_1') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁcan_afford_gp__mutmut['xǁCurrencyPurseǁcan_afford_gp__mutmut_2'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁcan_afford_gp__mutmut_2') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁcan_afford_gp__mutmut['xǁCurrencyPurseǁcan_afford_gp__mutmut_3'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁcan_afford_gp__mutmut_3') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁcan_afford_gp__mutmut['xǁCurrencyPurseǁcan_afford_gp__mutmut_4'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁcan_afford_gp__mutmut_4') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁcan_afford_gp__mutmut['xǁCurrencyPurseǁcan_afford_gp__mutmut_5'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁcan_afford_gp__mutmut_5') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁcan_afford_gp__mutmut['xǁCurrencyPurseǁcan_afford_gp__mutmut_6'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁcan_afford_gp__mutmut_6') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁcan_afford_gp__mutmut['xǁCurrencyPurseǁcan_afford_gp__mutmut_7'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁcan_afford_gp__mutmut_7') # type: ignore # mutmut generated

mutants_xǁCurrencyPurseǁadd__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁadd__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁadd__mutmut['xǁCurrencyPurseǁadd__mutmut_1'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁadd__mutmut_1') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁadd__mutmut['xǁCurrencyPurseǁadd__mutmut_2'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁadd__mutmut_2') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁadd__mutmut['xǁCurrencyPurseǁadd__mutmut_3'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁadd__mutmut_3') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁadd__mutmut['xǁCurrencyPurseǁadd__mutmut_4'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁadd__mutmut_4') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁadd__mutmut['xǁCurrencyPurseǁadd__mutmut_5'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁadd__mutmut_5') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁadd__mutmut['xǁCurrencyPurseǁadd__mutmut_6'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁadd__mutmut_6') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁadd__mutmut['xǁCurrencyPurseǁadd__mutmut_7'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁadd__mutmut_7') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁadd__mutmut['xǁCurrencyPurseǁadd__mutmut_8'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁadd__mutmut_8') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁadd__mutmut['xǁCurrencyPurseǁadd__mutmut_9'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁadd__mutmut_9') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁadd__mutmut['xǁCurrencyPurseǁadd__mutmut_10'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁadd__mutmut_10') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁadd__mutmut['xǁCurrencyPurseǁadd__mutmut_11'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁadd__mutmut_11') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁadd__mutmut['xǁCurrencyPurseǁadd__mutmut_12'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁadd__mutmut_12') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁadd__mutmut['xǁCurrencyPurseǁadd__mutmut_13'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁadd__mutmut_13') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁadd__mutmut['xǁCurrencyPurseǁadd__mutmut_14'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁadd__mutmut_14') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁadd__mutmut['xǁCurrencyPurseǁadd__mutmut_15'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁadd__mutmut_15') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁadd__mutmut['xǁCurrencyPurseǁadd__mutmut_16'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁadd__mutmut_16') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁadd__mutmut['xǁCurrencyPurseǁadd__mutmut_17'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁadd__mutmut_17') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁadd__mutmut['xǁCurrencyPurseǁadd__mutmut_18'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁadd__mutmut_18') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁadd__mutmut['xǁCurrencyPurseǁadd__mutmut_19'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁadd__mutmut_19') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁadd__mutmut['xǁCurrencyPurseǁadd__mutmut_20'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁadd__mutmut_20') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁadd__mutmut['xǁCurrencyPurseǁadd__mutmut_21'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁadd__mutmut_21') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁadd__mutmut['xǁCurrencyPurseǁadd__mutmut_22'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁadd__mutmut_22') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁadd__mutmut['xǁCurrencyPurseǁadd__mutmut_23'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁadd__mutmut_23') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁadd__mutmut['xǁCurrencyPurseǁadd__mutmut_24'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁadd__mutmut_24') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁadd__mutmut['xǁCurrencyPurseǁadd__mutmut_25'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁadd__mutmut_25') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁadd__mutmut['xǁCurrencyPurseǁadd__mutmut_26'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁadd__mutmut_26') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁadd__mutmut['xǁCurrencyPurseǁadd__mutmut_27'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁadd__mutmut_27') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁadd__mutmut['xǁCurrencyPurseǁadd__mutmut_28'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁadd__mutmut_28') # type: ignore # mutmut generated

mutants_xǁCurrencyPurseǁspend__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_1'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_1') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_2'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_2') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_3'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_3') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_4'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_4') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_5'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_5') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_6'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_6') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_7'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_7') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_8'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_8') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_9'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_9') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_10'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_10') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_11'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_11') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_12'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_12') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_13'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_13') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_14'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_14') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_15'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_15') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_16'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_16') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_17'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_17') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_18'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_18') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_19'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_19') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_20'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_20') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_21'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_21') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_22'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_22') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_23'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_23') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_24'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_24') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_25'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_25') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_26'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_26') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_27'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_27') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_28'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_28') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_29'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_29') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_30'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_30') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_31'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_31') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_32'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_32') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_33'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_33') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend__mutmut['xǁCurrencyPurseǁspend__mutmut_34'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend__mutmut_34') # type: ignore # mutmut generated

mutants_xǁCurrencyPurseǁspend_cp__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_cp__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_cp__mutmut['xǁCurrencyPurseǁspend_cp__mutmut_1'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_cp__mutmut_1') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_cp__mutmut['xǁCurrencyPurseǁspend_cp__mutmut_2'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_cp__mutmut_2') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_cp__mutmut['xǁCurrencyPurseǁspend_cp__mutmut_3'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_cp__mutmut_3') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_cp__mutmut['xǁCurrencyPurseǁspend_cp__mutmut_4'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_cp__mutmut_4') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_cp__mutmut['xǁCurrencyPurseǁspend_cp__mutmut_5'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_cp__mutmut_5') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_cp__mutmut['xǁCurrencyPurseǁspend_cp__mutmut_6'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_cp__mutmut_6') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_cp__mutmut['xǁCurrencyPurseǁspend_cp__mutmut_7'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_cp__mutmut_7') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_cp__mutmut['xǁCurrencyPurseǁspend_cp__mutmut_8'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_cp__mutmut_8') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_cp__mutmut['xǁCurrencyPurseǁspend_cp__mutmut_9'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_cp__mutmut_9') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_cp__mutmut['xǁCurrencyPurseǁspend_cp__mutmut_10'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_cp__mutmut_10') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_cp__mutmut['xǁCurrencyPurseǁspend_cp__mutmut_11'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_cp__mutmut_11') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_cp__mutmut['xǁCurrencyPurseǁspend_cp__mutmut_12'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_cp__mutmut_12') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_cp__mutmut['xǁCurrencyPurseǁspend_cp__mutmut_13'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_cp__mutmut_13') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_cp__mutmut['xǁCurrencyPurseǁspend_cp__mutmut_14'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_cp__mutmut_14') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_cp__mutmut['xǁCurrencyPurseǁspend_cp__mutmut_15'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_cp__mutmut_15') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_cp__mutmut['xǁCurrencyPurseǁspend_cp__mutmut_16'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_cp__mutmut_16') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_cp__mutmut['xǁCurrencyPurseǁspend_cp__mutmut_17'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_cp__mutmut_17') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_cp__mutmut['xǁCurrencyPurseǁspend_cp__mutmut_18'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_cp__mutmut_18') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_cp__mutmut['xǁCurrencyPurseǁspend_cp__mutmut_19'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_cp__mutmut_19') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_cp__mutmut['xǁCurrencyPurseǁspend_cp__mutmut_20'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_cp__mutmut_20') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_cp__mutmut['xǁCurrencyPurseǁspend_cp__mutmut_21'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_cp__mutmut_21') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_cp__mutmut['xǁCurrencyPurseǁspend_cp__mutmut_22'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_cp__mutmut_22') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_cp__mutmut['xǁCurrencyPurseǁspend_cp__mutmut_23'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_cp__mutmut_23') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_cp__mutmut['xǁCurrencyPurseǁspend_cp__mutmut_24'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_cp__mutmut_24') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_cp__mutmut['xǁCurrencyPurseǁspend_cp__mutmut_25'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_cp__mutmut_25') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_cp__mutmut['xǁCurrencyPurseǁspend_cp__mutmut_26'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_cp__mutmut_26') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_cp__mutmut['xǁCurrencyPurseǁspend_cp__mutmut_27'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_cp__mutmut_27') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_cp__mutmut['xǁCurrencyPurseǁspend_cp__mutmut_28'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_cp__mutmut_28') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_cp__mutmut['xǁCurrencyPurseǁspend_cp__mutmut_29'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_cp__mutmut_29') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_cp__mutmut['xǁCurrencyPurseǁspend_cp__mutmut_30'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_cp__mutmut_30') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_cp__mutmut['xǁCurrencyPurseǁspend_cp__mutmut_31'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_cp__mutmut_31') # type: ignore # mutmut generated

mutants_xǁCurrencyPurseǁspend_gp__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_gp__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_gp__mutmut['xǁCurrencyPurseǁspend_gp__mutmut_1'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_gp__mutmut_1') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_gp__mutmut['xǁCurrencyPurseǁspend_gp__mutmut_2'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_gp__mutmut_2') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_gp__mutmut['xǁCurrencyPurseǁspend_gp__mutmut_3'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_gp__mutmut_3') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_gp__mutmut['xǁCurrencyPurseǁspend_gp__mutmut_4'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_gp__mutmut_4') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_gp__mutmut['xǁCurrencyPurseǁspend_gp__mutmut_5'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_gp__mutmut_5') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_gp__mutmut['xǁCurrencyPurseǁspend_gp__mutmut_6'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_gp__mutmut_6') # type: ignore # mutmut generated
mutants_xǁCurrencyPurseǁspend_gp__mutmut['xǁCurrencyPurseǁspend_gp__mutmut_7'] = _mutmut_get_class_attribute(CurrencyPurse, 'xǁCurrencyPurseǁspend_gp__mutmut_7') # type: ignore # mutmut generated
mutants_xǁTreasureǁadd_coins__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁTreasureǁspend_coins__mutmut: MutantDict = {}  # type: ignore # mutmut generated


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

    @_mutmut_mutated(mutants_xǁTreasureǁadd_coins__mutmut)
    def add_coins(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError("coin amount must be non-negative")
        setattr(self.purse, currency.value, getattr(self.purse, currency.value) + amount)
        self.purse.touch()
        self.touch()

    def xǁTreasureǁadd_coins__mutmut_orig(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError("coin amount must be non-negative")
        setattr(self.purse, currency.value, getattr(self.purse, currency.value) + amount)
        self.purse.touch()
        self.touch()

    def xǁTreasureǁadd_coins__mutmut_1(self, currency: Currency, amount: int) -> None:
        if amount <= 0:
            raise DomainInvariantError("coin amount must be non-negative")
        setattr(self.purse, currency.value, getattr(self.purse, currency.value) + amount)
        self.purse.touch()
        self.touch()

    def xǁTreasureǁadd_coins__mutmut_2(self, currency: Currency, amount: int) -> None:
        if amount < 1:
            raise DomainInvariantError("coin amount must be non-negative")
        setattr(self.purse, currency.value, getattr(self.purse, currency.value) + amount)
        self.purse.touch()
        self.touch()

    def xǁTreasureǁadd_coins__mutmut_3(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError(None)
        setattr(self.purse, currency.value, getattr(self.purse, currency.value) + amount)
        self.purse.touch()
        self.touch()

    def xǁTreasureǁadd_coins__mutmut_4(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError("XXcoin amount must be non-negativeXX")
        setattr(self.purse, currency.value, getattr(self.purse, currency.value) + amount)
        self.purse.touch()
        self.touch()

    def xǁTreasureǁadd_coins__mutmut_5(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError("COIN AMOUNT MUST BE NON-NEGATIVE")
        setattr(self.purse, currency.value, getattr(self.purse, currency.value) + amount)
        self.purse.touch()
        self.touch()

    def xǁTreasureǁadd_coins__mutmut_6(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError("coin amount must be non-negative")
        setattr(None, currency.value, getattr(self.purse, currency.value) + amount)
        self.purse.touch()
        self.touch()

    def xǁTreasureǁadd_coins__mutmut_7(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError("coin amount must be non-negative")
        setattr(self.purse, None, getattr(self.purse, currency.value) + amount)
        self.purse.touch()
        self.touch()

    def xǁTreasureǁadd_coins__mutmut_8(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError("coin amount must be non-negative")
        setattr(self.purse, currency.value, None)
        self.purse.touch()
        self.touch()

    def xǁTreasureǁadd_coins__mutmut_9(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError("coin amount must be non-negative")
        setattr(currency.value, getattr(self.purse, currency.value) + amount)
        self.purse.touch()
        self.touch()

    def xǁTreasureǁadd_coins__mutmut_10(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError("coin amount must be non-negative")
        setattr(self.purse, getattr(self.purse, currency.value) + amount)
        self.purse.touch()
        self.touch()

    def xǁTreasureǁadd_coins__mutmut_11(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError("coin amount must be non-negative")
        setattr(self.purse, currency.value, )
        self.purse.touch()
        self.touch()

    def xǁTreasureǁadd_coins__mutmut_12(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError("coin amount must be non-negative")
        setattr(self.purse, currency.value, getattr(self.purse, currency.value) - amount)
        self.purse.touch()
        self.touch()

    def xǁTreasureǁadd_coins__mutmut_13(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError("coin amount must be non-negative")
        setattr(self.purse, currency.value, getattr(None, currency.value) + amount)
        self.purse.touch()
        self.touch()

    def xǁTreasureǁadd_coins__mutmut_14(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError("coin amount must be non-negative")
        setattr(self.purse, currency.value, getattr(self.purse, None) + amount)
        self.purse.touch()
        self.touch()

    def xǁTreasureǁadd_coins__mutmut_15(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError("coin amount must be non-negative")
        setattr(self.purse, currency.value, getattr(currency.value) + amount)
        self.purse.touch()
        self.touch()

    def xǁTreasureǁadd_coins__mutmut_16(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError("coin amount must be non-negative")
        setattr(self.purse, currency.value, getattr(self.purse, ) + amount)
        self.purse.touch()
        self.touch()

    @_mutmut_mutated(mutants_xǁTreasureǁspend_coins__mutmut)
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

    def xǁTreasureǁspend_coins__mutmut_orig(self, currency: Currency, amount: int) -> None:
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

    def xǁTreasureǁspend_coins__mutmut_1(self, currency: Currency, amount: int) -> None:
        if amount <= 0:
            raise DomainInvariantError("coin amount must be non-negative")
        current = getattr(self.purse, currency.value)
        if amount > current:
            raise DomainInvariantError(
                f"insufficient {currency.value}: have {current}, need {amount}"
            )
        setattr(self.purse, currency.value, current - amount)
        self.purse.touch()
        self.touch()

    def xǁTreasureǁspend_coins__mutmut_2(self, currency: Currency, amount: int) -> None:
        if amount < 1:
            raise DomainInvariantError("coin amount must be non-negative")
        current = getattr(self.purse, currency.value)
        if amount > current:
            raise DomainInvariantError(
                f"insufficient {currency.value}: have {current}, need {amount}"
            )
        setattr(self.purse, currency.value, current - amount)
        self.purse.touch()
        self.touch()

    def xǁTreasureǁspend_coins__mutmut_3(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError(None)
        current = getattr(self.purse, currency.value)
        if amount > current:
            raise DomainInvariantError(
                f"insufficient {currency.value}: have {current}, need {amount}"
            )
        setattr(self.purse, currency.value, current - amount)
        self.purse.touch()
        self.touch()

    def xǁTreasureǁspend_coins__mutmut_4(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError("XXcoin amount must be non-negativeXX")
        current = getattr(self.purse, currency.value)
        if amount > current:
            raise DomainInvariantError(
                f"insufficient {currency.value}: have {current}, need {amount}"
            )
        setattr(self.purse, currency.value, current - amount)
        self.purse.touch()
        self.touch()

    def xǁTreasureǁspend_coins__mutmut_5(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError("COIN AMOUNT MUST BE NON-NEGATIVE")
        current = getattr(self.purse, currency.value)
        if amount > current:
            raise DomainInvariantError(
                f"insufficient {currency.value}: have {current}, need {amount}"
            )
        setattr(self.purse, currency.value, current - amount)
        self.purse.touch()
        self.touch()

    def xǁTreasureǁspend_coins__mutmut_6(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError("coin amount must be non-negative")
        current = None
        if amount > current:
            raise DomainInvariantError(
                f"insufficient {currency.value}: have {current}, need {amount}"
            )
        setattr(self.purse, currency.value, current - amount)
        self.purse.touch()
        self.touch()

    def xǁTreasureǁspend_coins__mutmut_7(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError("coin amount must be non-negative")
        current = getattr(None, currency.value)
        if amount > current:
            raise DomainInvariantError(
                f"insufficient {currency.value}: have {current}, need {amount}"
            )
        setattr(self.purse, currency.value, current - amount)
        self.purse.touch()
        self.touch()

    def xǁTreasureǁspend_coins__mutmut_8(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError("coin amount must be non-negative")
        current = getattr(self.purse, None)
        if amount > current:
            raise DomainInvariantError(
                f"insufficient {currency.value}: have {current}, need {amount}"
            )
        setattr(self.purse, currency.value, current - amount)
        self.purse.touch()
        self.touch()

    def xǁTreasureǁspend_coins__mutmut_9(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError("coin amount must be non-negative")
        current = getattr(currency.value)
        if amount > current:
            raise DomainInvariantError(
                f"insufficient {currency.value}: have {current}, need {amount}"
            )
        setattr(self.purse, currency.value, current - amount)
        self.purse.touch()
        self.touch()

    def xǁTreasureǁspend_coins__mutmut_10(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError("coin amount must be non-negative")
        current = getattr(self.purse, )
        if amount > current:
            raise DomainInvariantError(
                f"insufficient {currency.value}: have {current}, need {amount}"
            )
        setattr(self.purse, currency.value, current - amount)
        self.purse.touch()
        self.touch()

    def xǁTreasureǁspend_coins__mutmut_11(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError("coin amount must be non-negative")
        current = getattr(self.purse, currency.value)
        if amount >= current:
            raise DomainInvariantError(
                f"insufficient {currency.value}: have {current}, need {amount}"
            )
        setattr(self.purse, currency.value, current - amount)
        self.purse.touch()
        self.touch()

    def xǁTreasureǁspend_coins__mutmut_12(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError("coin amount must be non-negative")
        current = getattr(self.purse, currency.value)
        if amount > current:
            raise DomainInvariantError(
                None
            )
        setattr(self.purse, currency.value, current - amount)
        self.purse.touch()
        self.touch()

    def xǁTreasureǁspend_coins__mutmut_13(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError("coin amount must be non-negative")
        current = getattr(self.purse, currency.value)
        if amount > current:
            raise DomainInvariantError(
                f"insufficient {currency.value}: have {current}, need {amount}"
            )
        setattr(None, currency.value, current - amount)
        self.purse.touch()
        self.touch()

    def xǁTreasureǁspend_coins__mutmut_14(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError("coin amount must be non-negative")
        current = getattr(self.purse, currency.value)
        if amount > current:
            raise DomainInvariantError(
                f"insufficient {currency.value}: have {current}, need {amount}"
            )
        setattr(self.purse, None, current - amount)
        self.purse.touch()
        self.touch()

    def xǁTreasureǁspend_coins__mutmut_15(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError("coin amount must be non-negative")
        current = getattr(self.purse, currency.value)
        if amount > current:
            raise DomainInvariantError(
                f"insufficient {currency.value}: have {current}, need {amount}"
            )
        setattr(self.purse, currency.value, None)
        self.purse.touch()
        self.touch()

    def xǁTreasureǁspend_coins__mutmut_16(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError("coin amount must be non-negative")
        current = getattr(self.purse, currency.value)
        if amount > current:
            raise DomainInvariantError(
                f"insufficient {currency.value}: have {current}, need {amount}"
            )
        setattr(currency.value, current - amount)
        self.purse.touch()
        self.touch()

    def xǁTreasureǁspend_coins__mutmut_17(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError("coin amount must be non-negative")
        current = getattr(self.purse, currency.value)
        if amount > current:
            raise DomainInvariantError(
                f"insufficient {currency.value}: have {current}, need {amount}"
            )
        setattr(self.purse, current - amount)
        self.purse.touch()
        self.touch()

    def xǁTreasureǁspend_coins__mutmut_18(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError("coin amount must be non-negative")
        current = getattr(self.purse, currency.value)
        if amount > current:
            raise DomainInvariantError(
                f"insufficient {currency.value}: have {current}, need {amount}"
            )
        setattr(self.purse, currency.value, )
        self.purse.touch()
        self.touch()

    def xǁTreasureǁspend_coins__mutmut_19(self, currency: Currency, amount: int) -> None:
        if amount < 0:
            raise DomainInvariantError("coin amount must be non-negative")
        current = getattr(self.purse, currency.value)
        if amount > current:
            raise DomainInvariantError(
                f"insufficient {currency.value}: have {current}, need {amount}"
            )
        setattr(self.purse, currency.value, current + amount)
        self.purse.touch()
        self.touch()

mutants_xǁTreasureǁadd_coins__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁadd_coins__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁTreasureǁadd_coins__mutmut['xǁTreasureǁadd_coins__mutmut_1'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁadd_coins__mutmut_1') # type: ignore # mutmut generated
mutants_xǁTreasureǁadd_coins__mutmut['xǁTreasureǁadd_coins__mutmut_2'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁadd_coins__mutmut_2') # type: ignore # mutmut generated
mutants_xǁTreasureǁadd_coins__mutmut['xǁTreasureǁadd_coins__mutmut_3'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁadd_coins__mutmut_3') # type: ignore # mutmut generated
mutants_xǁTreasureǁadd_coins__mutmut['xǁTreasureǁadd_coins__mutmut_4'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁadd_coins__mutmut_4') # type: ignore # mutmut generated
mutants_xǁTreasureǁadd_coins__mutmut['xǁTreasureǁadd_coins__mutmut_5'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁadd_coins__mutmut_5') # type: ignore # mutmut generated
mutants_xǁTreasureǁadd_coins__mutmut['xǁTreasureǁadd_coins__mutmut_6'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁadd_coins__mutmut_6') # type: ignore # mutmut generated
mutants_xǁTreasureǁadd_coins__mutmut['xǁTreasureǁadd_coins__mutmut_7'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁadd_coins__mutmut_7') # type: ignore # mutmut generated
mutants_xǁTreasureǁadd_coins__mutmut['xǁTreasureǁadd_coins__mutmut_8'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁadd_coins__mutmut_8') # type: ignore # mutmut generated
mutants_xǁTreasureǁadd_coins__mutmut['xǁTreasureǁadd_coins__mutmut_9'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁadd_coins__mutmut_9') # type: ignore # mutmut generated
mutants_xǁTreasureǁadd_coins__mutmut['xǁTreasureǁadd_coins__mutmut_10'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁadd_coins__mutmut_10') # type: ignore # mutmut generated
mutants_xǁTreasureǁadd_coins__mutmut['xǁTreasureǁadd_coins__mutmut_11'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁadd_coins__mutmut_11') # type: ignore # mutmut generated
mutants_xǁTreasureǁadd_coins__mutmut['xǁTreasureǁadd_coins__mutmut_12'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁadd_coins__mutmut_12') # type: ignore # mutmut generated
mutants_xǁTreasureǁadd_coins__mutmut['xǁTreasureǁadd_coins__mutmut_13'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁadd_coins__mutmut_13') # type: ignore # mutmut generated
mutants_xǁTreasureǁadd_coins__mutmut['xǁTreasureǁadd_coins__mutmut_14'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁadd_coins__mutmut_14') # type: ignore # mutmut generated
mutants_xǁTreasureǁadd_coins__mutmut['xǁTreasureǁadd_coins__mutmut_15'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁadd_coins__mutmut_15') # type: ignore # mutmut generated
mutants_xǁTreasureǁadd_coins__mutmut['xǁTreasureǁadd_coins__mutmut_16'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁadd_coins__mutmut_16') # type: ignore # mutmut generated

mutants_xǁTreasureǁspend_coins__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁspend_coins__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁTreasureǁspend_coins__mutmut['xǁTreasureǁspend_coins__mutmut_1'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁspend_coins__mutmut_1') # type: ignore # mutmut generated
mutants_xǁTreasureǁspend_coins__mutmut['xǁTreasureǁspend_coins__mutmut_2'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁspend_coins__mutmut_2') # type: ignore # mutmut generated
mutants_xǁTreasureǁspend_coins__mutmut['xǁTreasureǁspend_coins__mutmut_3'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁspend_coins__mutmut_3') # type: ignore # mutmut generated
mutants_xǁTreasureǁspend_coins__mutmut['xǁTreasureǁspend_coins__mutmut_4'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁspend_coins__mutmut_4') # type: ignore # mutmut generated
mutants_xǁTreasureǁspend_coins__mutmut['xǁTreasureǁspend_coins__mutmut_5'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁspend_coins__mutmut_5') # type: ignore # mutmut generated
mutants_xǁTreasureǁspend_coins__mutmut['xǁTreasureǁspend_coins__mutmut_6'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁspend_coins__mutmut_6') # type: ignore # mutmut generated
mutants_xǁTreasureǁspend_coins__mutmut['xǁTreasureǁspend_coins__mutmut_7'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁspend_coins__mutmut_7') # type: ignore # mutmut generated
mutants_xǁTreasureǁspend_coins__mutmut['xǁTreasureǁspend_coins__mutmut_8'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁspend_coins__mutmut_8') # type: ignore # mutmut generated
mutants_xǁTreasureǁspend_coins__mutmut['xǁTreasureǁspend_coins__mutmut_9'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁspend_coins__mutmut_9') # type: ignore # mutmut generated
mutants_xǁTreasureǁspend_coins__mutmut['xǁTreasureǁspend_coins__mutmut_10'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁspend_coins__mutmut_10') # type: ignore # mutmut generated
mutants_xǁTreasureǁspend_coins__mutmut['xǁTreasureǁspend_coins__mutmut_11'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁspend_coins__mutmut_11') # type: ignore # mutmut generated
mutants_xǁTreasureǁspend_coins__mutmut['xǁTreasureǁspend_coins__mutmut_12'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁspend_coins__mutmut_12') # type: ignore # mutmut generated
mutants_xǁTreasureǁspend_coins__mutmut['xǁTreasureǁspend_coins__mutmut_13'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁspend_coins__mutmut_13') # type: ignore # mutmut generated
mutants_xǁTreasureǁspend_coins__mutmut['xǁTreasureǁspend_coins__mutmut_14'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁspend_coins__mutmut_14') # type: ignore # mutmut generated
mutants_xǁTreasureǁspend_coins__mutmut['xǁTreasureǁspend_coins__mutmut_15'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁspend_coins__mutmut_15') # type: ignore # mutmut generated
mutants_xǁTreasureǁspend_coins__mutmut['xǁTreasureǁspend_coins__mutmut_16'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁspend_coins__mutmut_16') # type: ignore # mutmut generated
mutants_xǁTreasureǁspend_coins__mutmut['xǁTreasureǁspend_coins__mutmut_17'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁspend_coins__mutmut_17') # type: ignore # mutmut generated
mutants_xǁTreasureǁspend_coins__mutmut['xǁTreasureǁspend_coins__mutmut_18'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁspend_coins__mutmut_18') # type: ignore # mutmut generated
mutants_xǁTreasureǁspend_coins__mutmut['xǁTreasureǁspend_coins__mutmut_19'] = _mutmut_get_class_attribute(Treasure, 'xǁTreasureǁspend_coins__mutmut_19') # type: ignore # mutmut generated

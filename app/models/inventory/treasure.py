from dataclasses import dataclass, field
from decimal import Decimal
from enum import Enum

class Currency(str, Enum):
    CP = "cp"
    SP = "sp"
    EP = "ep"
    GP = "gp"
    PP = "pp"

class ValuablesCategory(str, Enum):
    GEM = "gem"
    ART_OBJECT = "art_object"
    TRADE_GOOD = "trade_good"
    BULLION = "bullion"
    OTHER = "other"

@dataclass(slots=True)
class ValuablesItem:
    name: str
    category: ValuablesCategory
    unit_value_gp: Decimal
    quantity: int = 1
    unit_weight_lb: Decimal = Decimal("0")
    appraised: bool = True
    notes: str = ""
    location: str = "carried"  # e.g., "carried", "bag_of_holding", "vault"

    @property
    def total_value_gp(self) -> Decimal:
        return self.unit_value_gp * self.quantity

    @property
    def total_weight_lb(self) -> Decimal:
        return self.unit_weight_lb * self.quantity

@dataclass(slots=True)
class Treasure:
    coins: dict[Currency, int] = field(
        default_factory=lambda: {
            Currency.CP: 0,
            Currency.SP: 0,
            Currency.EP: 0,
            Currency.GP: 0,
            Currency.PP: 0,
        }
    )
    valuables: list[ValuablesItem] = field(default_factory=list)
    coin_weight_divisor: int = 50  # 5e standard: 50 coins = 1 lb

    @property
    def total_coin_count(self) -> int:
        return sum(self.coins.values())

    @property
    def coin_weight_lb(self) -> Decimal:
        return Decimal(self.total_coin_count) / Decimal(self.coin_weight_divisor)

    @property
    def coins_in_gp(self) -> Decimal:
        rates = {
            Currency.CP: Decimal("0.01"),
            Currency.SP: Decimal("0.1"),
            Currency.EP: Decimal("0.5"),
            Currency.GP: Decimal("1"),
            Currency.PP: Decimal("10"),
        }
        return sum((Decimal(count) * rates[curr] for curr, count in self.coins.items()), Decimal("0"))

    @property
    def valuables_in_gp(self) -> Decimal:
        return sum((item.total_value_gp for item in self.valuables), Decimal("0"))

    @property
    def total_value_gp(self) -> Decimal:
        return self.coins_in_gp + self.valuables_in_gp

    @property
    def total_weight_lb(self) -> Decimal:
        return self.coin_weight_lb + sum((item.total_weight_lb for item in self.valuables), Decimal("0"))
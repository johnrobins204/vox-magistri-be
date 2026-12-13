"""Focused domain boundary characterization for REQ-0079."""

from copy import deepcopy
from decimal import Decimal

import pytest
from pydantic import BaseModel

from app.models.action_economy import (
    ParticipantEconomyState,
    PersistentResourceState,
    PlanProgress,
)
from app.models.base import DomainInvariantError
from app.models.character.ability import AbilityScores
from app.models.character.character import Character
from app.models.character.progression import ClassLevel
from app.models.character.skills import CharacterSkills
from app.models.inventory.equipment import (
    ArmorItem,
    EquipmentLoadout,
    EquipSlot,
    WondrousItem,
)
from app.models.inventory.treasure import Currency, CurrencyPurse, Treasure
from app.rules.proficiencies import ProficiencyTier
from app.rules.skills import skill_bonus
from app.services.action_economy.action_economy_transitions import (
    ActionEconomyError,
    apply_step,
)


def _snapshot(model: BaseModel) -> dict[str, object]:
    return model.model_dump(mode="json")


@pytest.mark.parametrize(
    ("amount", "expected_temporary"),
    [
        pytest.param(0, 5, id="zero-keeps-existing-temp-hp"),
        pytest.param(5, 5, id="equal-keeps-existing-temp-hp"),
        pytest.param(3, 5, id="lower-keeps-existing-temp-hp"),
        pytest.param(8, 8, id="higher-overflow-replaces-temp-hp"),
    ],
)
def test_grant_temp_hp_boundaries(amount: int, expected_temporary: int) -> None:
    character = Character(
        identity={"name": "Boundary"},
        hit_points={"current": 7, "maximum": 10, "temporary": 5},
    )

    returned = character.grant_temp_hp(amount)

    assert returned == expected_temporary
    assert character.hit_points.temporary == expected_temporary
    assert character.hit_points.current == 7


def test_grant_temp_hp_rejects_negative_amount_atomically() -> None:
    character = Character(
        identity={"name": "Boundary"},
        hit_points={"current": 7, "maximum": 10, "temporary": 5},
    )
    before = deepcopy(_snapshot(character))

    with pytest.raises(
        DomainInvariantError, match="temp HP amount must be non-negative"
    ):
        character.grant_temp_hp(-1)

    assert _snapshot(character) == before


@pytest.mark.parametrize(
    ("amount", "expected_loss", "expected_current", "expected_temporary"),
    [
        pytest.param(0, 0, 7, 5, id="zero-damage-changes-nothing"),
        pytest.param(3, 0, 7, 2, id="lower-damage-only-consumes-temp-hp"),
        pytest.param(5, 0, 7, 0, id="equal-damage-exactly-consumes-temp-hp"),
        pytest.param(12, 7, 0, 0, id="overflow-damage-clamps-current-hp-to-zero"),
    ],
)
def test_take_damage_boundaries(
    amount: int,
    expected_loss: int,
    expected_current: int,
    expected_temporary: int,
) -> None:
    character = Character(
        identity={"name": "Boundary"},
        hit_points={"current": 7, "maximum": 10, "temporary": 5},
    )

    actual_loss = character.take_damage(amount)

    assert actual_loss == expected_loss
    assert character.hit_points.current == expected_current
    assert character.hit_points.temporary == expected_temporary


def test_take_damage_rejects_negative_amount_atomically() -> None:
    character = Character(
        identity={"name": "Boundary"},
        hit_points={"current": 7, "maximum": 10, "temporary": 5},
    )
    before = deepcopy(_snapshot(character))

    with pytest.raises(
        DomainInvariantError, match="damage amount must be non-negative"
    ):
        character.take_damage(-1)

    assert _snapshot(character) == before


@pytest.mark.parametrize(
    ("amount", "expected_healing", "expected_current"),
    [
        pytest.param(0, 0, 4, id="zero-healing-changes-nothing"),
        pytest.param(3, 3, 7, id="lower-healing-applies-full-amount"),
        pytest.param(6, 6, 10, id="equal-healing-reaches-maximum"),
        pytest.param(9, 6, 10, id="overflow-healing-caps-at-maximum"),
    ],
)
def test_heal_boundaries(
    amount: int,
    expected_healing: int,
    expected_current: int,
) -> None:
    character = Character(
        identity={"name": "Boundary"},
        hit_points={"current": 4, "maximum": 10, "temporary": 2},
    )

    actual_healing = character.heal(amount)

    assert actual_healing == expected_healing
    assert character.hit_points.current == expected_current
    assert character.hit_points.temporary == 2


def test_heal_rejects_negative_amount_atomically() -> None:
    character = Character(
        identity={"name": "Boundary"},
        hit_points={"current": 4, "maximum": 10, "temporary": 2},
    )
    before = deepcopy(_snapshot(character))

    with pytest.raises(DomainInvariantError, match="heal amount must be non-negative"):
        character.heal(-1)

    assert _snapshot(character) == before


@pytest.mark.parametrize(
    ("spend", "expected"),
    [
        pytest.param({}, (1, 2, 3, 4, 5), id="zero-preserves-all-denominations"),
        pytest.param(
            {"cp": 1, "sp": 2, "ep": 3, "gp": 4, "pp": 5},
            (0, 0, 0, 0, 0),
            id="exact-denomination-balances-empty-purse",
        ),
        pytest.param(
            {"cp": 1, "sp": 1, "ep": 1, "gp": 1, "pp": 1},
            (0, 1, 2, 3, 4),
            id="lower-denomination-spend-has-exact-state",
        ),
    ],
)
def test_currency_purse_spend_exact_denominations(
    spend: dict[str, int],
    expected: tuple[int, int, int, int, int],
) -> None:
    purse = CurrencyPurse(cp=1, sp=2, ep=3, gp=4, pp=5)

    purse.spend(**spend)

    assert (purse.cp, purse.sp, purse.ep, purse.gp, purse.pp) == expected


@pytest.mark.parametrize(
    ("spend", "message"),
    [
        pytest.param({"cp": 2}, "insufficient cp", id="overdraw-cp-errors"),
        pytest.param(
            {"sp": -1}, "sp delta must be non-negative", id="negative-sp-errors"
        ),
    ],
)
def test_currency_purse_spend_rejection_is_atomic(
    spend: dict[str, int],
    message: str,
) -> None:
    purse = CurrencyPurse(cp=1, sp=2, ep=3, gp=4, pp=5)
    before = deepcopy(_snapshot(purse))

    with pytest.raises(DomainInvariantError, match=message):
        purse.spend(**spend)

    assert _snapshot(purse) == before


@pytest.mark.parametrize(
    ("amount_cp", "expected", "expected_total"),
    [
        pytest.param(
            0, (5, 3, 0, 9, 5), 5395, id="zero-rebalances-and-preserves-total"
        ),
        pytest.param(35, (5, 3, 0, 6, 0), 5360, id="conversion-remainder-spends-35-cp"),
        pytest.param(5395, (0, 0, 0, 0, 0), 0, id="exact-total-empty-spend"),
    ],
)
def test_currency_purse_spend_cp_boundaries(
    amount_cp: int,
    expected: tuple[int, int, int, int, int],
    expected_total: int,
) -> None:
    purse = CurrencyPurse(cp=5, sp=4, ep=3, gp=2, pp=5)

    purse.spend_cp(amount_cp)

    assert (purse.pp, purse.gp, purse.ep, purse.sp, purse.cp) == expected
    assert purse.total_cp == expected_total


@pytest.mark.parametrize(
    ("amount_cp", "message"),
    [
        pytest.param(
            -1, "spend amount must be non-negative", id="negative-amount-errors"
        ),
        pytest.param(1246, "insufficient funds", id="overdraw-total-errors"),
    ],
)
def test_currency_purse_spend_cp_rejection_is_atomic(
    amount_cp: int,
    message: str,
) -> None:
    purse = CurrencyPurse(cp=5, sp=4, gp=2, pp=1)
    before = deepcopy(_snapshot(purse))

    with pytest.raises(DomainInvariantError, match=message):
        purse.spend_cp(amount_cp)

    assert _snapshot(purse) == before


@pytest.mark.parametrize(
    ("amount_gp", "expected", "expected_total"),
    [
        pytest.param(
            Decimal("0"),
            (5, 3, 0, 9, 5),
            5395,
            id="zero-gp-rebalances-and-preserves-total",
        ),
        pytest.param(
            Decimal("1.25"),
            (5, 2, 0, 7, 0),
            5270,
            id="fractional-gp-converts-with-remainder",
        ),
        pytest.param(
            Decimal("53.95"),
            (0, 0, 0, 0, 0),
            0,
            id="exact-total-gp-empty-spend",
        ),
    ],
)
def test_currency_purse_spend_gp_boundaries(
    amount_gp: Decimal,
    expected: tuple[int, int, int, int, int],
    expected_total: int,
) -> None:
    purse = CurrencyPurse(cp=5, sp=4, ep=3, gp=2, pp=5)

    purse.spend_gp(amount_gp)

    assert (purse.pp, purse.gp, purse.ep, purse.sp, purse.cp) == expected
    assert purse.total_cp == expected_total


@pytest.mark.parametrize(
    ("amount_gp", "message"),
    [
        pytest.param(
            Decimal("-0.01"),
            "spend amount must be non-negative",
            id="negative-gp-errors",
        ),
        pytest.param(Decimal("12.46"), "insufficient funds", id="overdraw-gp-errors"),
    ],
)
def test_currency_purse_spend_gp_rejection_is_atomic(
    amount_gp: Decimal,
    message: str,
) -> None:
    purse = CurrencyPurse(cp=5, sp=4, gp=2, pp=1)
    before = deepcopy(_snapshot(purse))

    with pytest.raises(DomainInvariantError, match=message):
        purse.spend_gp(amount_gp)

    assert _snapshot(purse) == before


@pytest.mark.parametrize(
    ("currency", "amount", "expected"),
    [
        pytest.param(Currency.GP, 0, 7, id="zero-gp-coins-preserve-balance"),
        pytest.param(Currency.GP, 3, 4, id="lower-gp-coins-subtract-exactly"),
        pytest.param(Currency.GP, 7, 0, id="exact-gp-coins-empty-balance"),
    ],
)
def test_treasure_spend_coins_boundaries(
    currency: Currency,
    amount: int,
    expected: int,
) -> None:
    treasure = Treasure(purse=CurrencyPurse(gp=7, sp=4))

    treasure.spend_coins(currency, amount)

    assert treasure.purse.gp == expected
    assert treasure.purse.sp == 4


@pytest.mark.parametrize(
    ("amount", "message"),
    [
        pytest.param(
            -1, "coin amount must be non-negative", id="negative-coins-errors"
        ),
        pytest.param(8, "insufficient gp: have 7, need 8", id="overdraw-gp-errors"),
    ],
)
def test_treasure_spend_coins_rejection_is_atomic(
    amount: int,
    message: str,
) -> None:
    treasure = Treasure(purse=CurrencyPurse(gp=7, sp=4))
    before = deepcopy(_snapshot(treasure))

    with pytest.raises(DomainInvariantError, match=message):
        treasure.spend_coins(Currency.GP, amount)

    assert _snapshot(treasure) == before


@pytest.mark.parametrize(
    ("item", "count", "expected"),
    [
        pytest.param(
            {"max_charges": None, "charges_remaining": None},
            50,
            None,
            id="untracked-charges-ignore-expenditure",
        ),
        pytest.param(
            {"max_charges": 3, "charges_remaining": 2},
            1,
            1,
            id="lower-count-leaves-one-charge",
        ),
        pytest.param(
            {"max_charges": 3, "charges_remaining": 2},
            2,
            0,
            id="exact-count-depletes-charges",
        ),
    ],
)
def test_wondrous_item_expend_charge_boundaries(
    item: dict[str, int | None],
    count: int,
    expected: int | None,
) -> None:
    wondrous = WondrousItem(name="Test wand", **item)

    returned = wondrous.expend_charge(count)

    assert returned is None
    assert wondrous.charges_remaining == expected


@pytest.mark.parametrize(
    ("count", "message"),
    [
        pytest.param(0, "Must expend at least 1 charge", id="zero-count-errors"),
        pytest.param(-1, "Must expend at least 1 charge", id="negative-count-errors"),
        pytest.param(
            3, "Insufficient charges on Test wand", id="insufficient-count-errors"
        ),
    ],
)
def test_wondrous_item_expend_rejection_is_atomic(
    count: int,
    message: str,
) -> None:
    wondrous = WondrousItem(
        name="Test wand",
        max_charges=3,
        charges_remaining=2,
    )
    before = deepcopy(_snapshot(wondrous))

    with pytest.raises(DomainInvariantError, match=message):
        wondrous.expend_charge(count)

    assert _snapshot(wondrous) == before


@pytest.mark.parametrize(
    ("item", "count", "restored", "expected"),
    [
        pytest.param(
            {"max_charges": None, "charges_remaining": None},
            4,
            0,
            None,
            id="untracked-charges-restore-zero",
        ),
        pytest.param(
            {"max_charges": 5, "charges_remaining": 2},
            0,
            0,
            2,
            id="zero-restoration-returns-zero",
        ),
        pytest.param(
            {"max_charges": 5, "charges_remaining": 2},
            2,
            2,
            4,
            id="lower-restoration-applies-exactly",
        ),
        pytest.param(
            {"max_charges": 5, "charges_remaining": 2},
            10,
            3,
            5,
            id="overflow-restoration-caps-at-maximum",
        ),
    ],
)
def test_wondrous_item_restore_charge_boundaries(
    item: dict[str, int | None],
    count: int,
    restored: int,
    expected: int | None,
) -> None:
    wondrous = WondrousItem(name="Test wand", **item)

    actual = wondrous.restore_charges(count)

    assert actual == restored
    assert wondrous.charges_remaining == expected


def test_wondrous_item_restore_negative_rejection_is_atomic() -> None:
    wondrous = WondrousItem(name="Test wand", max_charges=5, charges_remaining=2)
    before = deepcopy(_snapshot(wondrous))

    with pytest.raises(DomainInvariantError, match="Cannot restore negative charges"):
        wondrous.restore_charges(-1)

    assert _snapshot(wondrous) == before


def test_all_ability_modifiers_are_exact_and_in_canonical_order() -> None:
    abilities = AbilityScores(
        strength=8,
        dexterity=10,
        constitution=11,
        intelligence=14,
        wisdom=17,
        charisma=20,
    )

    assert list(abilities.all_modifiers().items()) == [
        ("strength", -1),
        ("dexterity", 0),
        ("constitution", 0),
        ("intelligence", 2),
        ("wisdom", 3),
        ("charisma", 5),
    ]


@pytest.mark.parametrize(
    ("count", "expected_used", "expected_remaining"),
    [
        pytest.param(1, 3, 2, id="lower-spend-decrements-hit-dice"),
        pytest.param(2, 4, 1, id="exact-spend-consumes-all-available-dice"),
    ],
)
def test_hit_die_spend_boundaries(
    count: int,
    expected_used: int,
    expected_remaining: int,
) -> None:
    class_level = ClassLevel(class_slug="fighter", level=5, hit_dice_used=2)

    class_level.spend_hit_die(count)

    assert class_level.hit_dice_used == expected_used
    assert class_level.hit_dice_remaining == expected_remaining


@pytest.mark.parametrize(
    ("count", "message"),
    [
        pytest.param(0, "Must spend at least 1 hit die", id="zero-spend-errors"),
        pytest.param(-1, "Must spend at least 1 hit die", id="negative-spend-errors"),
        pytest.param(
            4, "Not enough d8 hit dice remaining", id="overdraw-hit-die-errors"
        ),
    ],
)
def test_hit_die_spend_rejection_is_atomic(count: int, message: str) -> None:
    class_level = ClassLevel(class_slug="fighter", level=5, hit_dice_used=2)
    before = deepcopy(_snapshot(class_level))

    with pytest.raises(DomainInvariantError, match=message):
        class_level.spend_hit_die(count)

    assert _snapshot(class_level) == before


@pytest.mark.parametrize(
    ("count", "restored", "expected_used"),
    [
        pytest.param(0, 0, 3, id="zero-recovery-restores-nothing"),
        pytest.param(2, 2, 1, id="lower-recovery-restores-exact-count"),
        pytest.param(10, 3, 0, id="overflow-recovery-caps-at-used-dice"),
    ],
)
def test_hit_die_recovery_boundaries(
    count: int,
    restored: int,
    expected_used: int,
) -> None:
    class_level = ClassLevel(class_slug="fighter", level=5, hit_dice_used=3)

    actual = class_level.recover_hit_dice(count)

    assert actual == restored
    assert class_level.hit_dice_used == expected_used


def test_hit_die_negative_recovery_is_atomic() -> None:
    class_level = ClassLevel(class_slug="fighter", level=5, hit_dice_used=3)
    before = deepcopy(_snapshot(class_level))

    with pytest.raises(DomainInvariantError, match="Recovery count cannot be negative"):
        class_level.recover_hit_dice(-1)

    assert _snapshot(class_level) == before


@pytest.mark.parametrize(
    ("resource_id", "expected"),
    [
        pytest.param("feature", 2, id="feature-state-lookup-returns-exact-count"),
        pytest.param("wand", 1, id="inventory-state-lookup-returns-exact-count"),
    ],
)
def test_persistent_resource_state_lookup_boundaries(
    resource_id: str,
    expected: int,
) -> None:
    state = PersistentResourceState(
        features={"feature": {"remaining": 2, "maximum": 3}},
        inventory_charges={"wand": {"remaining": 1, "maximum": 2}},
    )

    assert state.remaining(resource_id) == expected


@pytest.mark.parametrize(
    ("collection", "resource_id"),
    [
        pytest.param("features", "feature", id="feature-exact-spend"),
        pytest.param("inventory_charges", "wand", id="inventory-exact-spend"),
    ],
)
def test_persistent_resource_spend_is_exact_copy_first(
    collection: str,
    resource_id: str,
) -> None:
    state = PersistentResourceState(
        **{
            collection: {
                resource_id: {
                    "remaining": 2,
                    "maximum": 2,
                }
            }
        }
    )
    before = deepcopy(_snapshot(state))

    spent = state.spend(resource_id, 2)

    assert _snapshot(state) == before
    assert spent.remaining(resource_id) == 0


def test_persistent_resource_spend_and_lookup_errors_are_atomic() -> None:
    state = PersistentResourceState(
        features={"feature": {"remaining": 1, "maximum": 2}},
    )
    before = deepcopy(_snapshot(state))

    with pytest.raises(DomainInvariantError, match="persistent resource exhausted"):
        state.spend("feature", 2)
    with pytest.raises(DomainInvariantError, match="unregistered persistent resource"):
        state.spend("missing")
    with pytest.raises(DomainInvariantError, match="unregistered persistent resource"):
        state.remaining("missing")

    assert _snapshot(state) == before


@pytest.mark.parametrize(
    ("trigger", "expected"),
    [
        pytest.param("short_rest", 3, id="matching-short-rest-fully-restores"),
        pytest.param("long_rest", 3, id="long-rest-also-restores-short-rest-resource"),
        pytest.param("dawn", 1, id="nonmatching-trigger-preserves-count"),
    ],
)
def test_persistent_resource_recharge_boundaries(
    trigger: str,
    expected: int,
) -> None:
    state = PersistentResourceState(
        features={
            "feature": {
                "remaining": 1,
                "maximum": 3,
                "recharge_on": "short_rest",
            }
        }
    )
    before = deepcopy(_snapshot(state))

    recharged = state.recharge(trigger)

    assert _snapshot(state) == before
    assert recharged.remaining("feature") == expected


@pytest.mark.parametrize(
    ("total_steps", "completed_steps", "expected"),
    [
        pytest.param(2, 0, 1, id="next-step-advances-progress"),
        pytest.param(2, 1, 2, id="final-step-completes-plan"),
    ],
)
def test_plan_progress_complete_next_boundaries(
    total_steps: int,
    completed_steps: int,
    expected: int,
) -> None:
    progress = PlanProgress(total_steps=total_steps, completed_steps=completed_steps)

    progress.complete_next()

    assert progress.completed_steps == expected


@pytest.mark.parametrize(
    ("total_steps", "completed_steps"),
    [
        pytest.param(0, 0, id="empty-plan-has-no-next-step"),
        pytest.param(1, 1, id="completed-plan-has-no-next-step"),
    ],
)
def test_plan_progress_exhausted_rejection_is_atomic(
    total_steps: int,
    completed_steps: int,
) -> None:
    progress = PlanProgress(total_steps=total_steps, completed_steps=completed_steps)
    before = deepcopy(_snapshot(progress))

    with pytest.raises(DomainInvariantError, match="plan has no remaining steps"):
        progress.complete_next()

    assert _snapshot(progress) == before


@pytest.mark.parametrize(
    ("distance", "expected"),
    [
        pytest.param(0, 10, id="zero-move-preserves-budget"),
        pytest.param(4, 6, id="lower-move-spends-exact-distance"),
        pytest.param(10, 0, id="exact-move-exhausts-budget"),
    ],
)
def test_apply_step_movement_boundaries(distance: int, expected: int) -> None:
    state = ParticipantEconomyState(
        participant_id="actor",
        movement={"walk_remaining": 10},
    )

    apply_step(state, "move", distance)

    assert state.movement.walk_remaining == expected


def test_apply_step_movement_overdraw_is_atomic() -> None:
    state = ParticipantEconomyState(
        participant_id="actor",
        movement={"walk_remaining": 10},
    )
    before = deepcopy(_snapshot(state))

    with pytest.raises(ActionEconomyError, match="movement budget exceeded"):
        apply_step(state, "move", 11)

    assert _snapshot(state) == before


@pytest.mark.parametrize(
    ("kind", "remaining_field", "expected"),
    [
        pytest.param(
            "action",
            "action_remaining",
            (0, 1, 1),
            id="action-step-exhausts-action",
        ),
        pytest.param(
            "bonus",
            "bonus_remaining",
            (1, 0, 1),
            id="bonus-step-exhausts-bonus",
        ),
        pytest.param(
            "reaction",
            "reaction_remaining",
            (1, 1, 0),
            id="reaction-step-exhausts-reaction",
        ),
    ],
)
def test_apply_step_finite_boundaries(
    kind: str,
    remaining_field: str,
    expected: tuple[int, int, int],
) -> None:
    state = ParticipantEconomyState(participant_id="actor")

    apply_step(state, kind)

    assert getattr(state.finite, remaining_field) == 0
    assert (
        state.finite.action_remaining,
        state.finite.bonus_remaining,
        state.finite.reaction_remaining,
    ) == expected


def test_apply_step_exhausted_finite_budget_is_atomic() -> None:
    state = ParticipantEconomyState(
        participant_id="actor",
        finite={"action_remaining": 0},
    )
    before = deepcopy(_snapshot(state))

    with pytest.raises(ActionEconomyError, match="action budget exhausted"):
        apply_step(state, "action")

    assert _snapshot(state) == before


@pytest.mark.parametrize(
    ("bonuses", "skill", "expected"),
    [
        pytest.param({}, "perception", 0, id="missing-passive-skill-bonus-is-zero"),
        pytest.param(
            {"perception": 4},
            "perception",
            4,
            id="stored-passive-skill-bonus-is-exact",
        ),
    ],
)
def test_passive_skill_bonus_boundaries(
    bonuses: dict[str, int],
    skill: str,
    expected: int,
) -> None:
    skills = CharacterSkills(passive_bonuses=bonuses)

    assert skills.passive_bonus(skill) == expected  # type: ignore[arg-type]


@pytest.mark.parametrize(
    ("proficiency_bonus", "tier", "miscellaneous_bonus", "global_bonus", "expected"),
    [
        pytest.param(3, ProficiencyTier.HALF, 0, 0, 3, id="half-proficiency-floors"),
        pytest.param(
            3, ProficiencyTier.PROFICIENT, 2, -1, 6, id="all-bonus-sources-compose"
        ),
        pytest.param(
            3, ProficiencyTier.EXPERTISE, -2, 1, 7, id="expertise-with-signed-bonuses"
        ),
    ],
)
def test_skill_bonus_composition_boundaries(
    proficiency_bonus: int,
    tier: ProficiencyTier,
    miscellaneous_bonus: int,
    global_bonus: int,
    expected: int,
) -> None:
    assert (
        skill_bonus(
            ability_modifier=2,
            proficiency_bonus=proficiency_bonus,
            tier=tier,
            miscellaneous_bonus=miscellaneous_bonus,
            global_bonus=global_bonus,
        )
        == expected
    )


@pytest.mark.parametrize(
    ("category", "base_ac", "dex_mod", "ac_bonus", "expected"),
    [
        pytest.param("light", 11, -2, 0, 9, id="light-armor-applies-negative-dex"),
        pytest.param("medium", 14, 5, 0, 16, id="medium-armor-caps-positive-dex"),
        pytest.param("medium", 14, -2, 1, 13, id="medium-armor-keeps-negative-dex"),
        pytest.param("heavy", 16, 5, 1, 17, id="heavy-armor-ignores-dex"),
        pytest.param("shield", 2, 5, 1, 3, id="shield-ignores-dex"),
    ],
)
def test_armor_item_ac_boundaries(
    category: str,
    base_ac: int,
    dex_mod: int,
    ac_bonus: int,
    expected: int,
) -> None:
    armor = ArmorItem(
        name="Armor",
        armor_category=category,  # type: ignore[arg-type]
        base_ac=base_ac,
        ac_bonus=ac_bonus,
    )

    assert armor.compute_ac(dex_mod) == expected


def test_equipped_armor_class_composes_only_eligible_bonuses() -> None:
    loadout = EquipmentLoadout(
        armor=[
            ArmorItem(
                name="Breastplate",
                armor_category="medium",
                equipped=True,
                base_ac=14,
            ),
            ArmorItem(
                name="Shield",
                armor_category="shield",
                equipped=True,
                base_ac=2,
                ac_bonus=1,
            ),
        ],
        wondrous_items=[
            WondrousItem(
                name="Cloak",
                equipped_slot=EquipSlot.CLOAK,
                ac_bonus=2,
            ),
            WondrousItem(
                name="Unattuned Ring",
                equipped_slot=EquipSlot.RING_1,
                requires_attunement=True,
                attuned=False,
                ac_bonus=10,
            ),
            WondrousItem(
                name="Attuned Ring",
                equipped_slot=EquipSlot.RING_2,
                requires_attunement=True,
                attuned=True,
                ac_bonus=3,
            ),
            WondrousItem(
                name="Stored Relic",
                equipped_slot=EquipSlot.NONE,
                ac_bonus=20,
            ),
        ],
    )

    assert loadout.compute_armor_class(dex_mod=5) == 24

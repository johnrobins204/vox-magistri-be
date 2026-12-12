import pytest
from pydantic import ValidationError

from app.models.character.character import Character
from app.models.encounter import CombatParticipant, EncounterState
from app.schemas.action_economy import ActionEconomyPlan
from app.services.action_economy.action_economy_service import ActionEconomyService
from app.services.action_economy.action_economy_transitions import ActionEconomyError
from app.services.repos import SqliteSessionStore


def open_store():
    store = SqliteSessionStore(":memory:")
    store.create_session(
        "s-1",
        Character.model_validate(
            {
                "identity": {
                    "species_slug": "",
                    "subspecies_slug": "",
                    "background_slug": "",
                    "alignment": None,
                    "pronouns": "",
                    "name": "Hero",
                    "age": "",
                    "height": "",
                    "weight": "",
                    "eyes": "",
                    "skin": "",
                    "hair": "",
                    "appearance": "",
                    "personality_traits": [],
                    "ideals": [],
                    "bonds": [],
                    "flaws": [],
                    "backstory": "",
                },
                "hit_points": {
                    "current": 20,
                    "maximum": 20,
                    "temporary": 0,
                    "hit_dice_current": {},
                    "hit_dice_max": {},
                    "death_successes": 0,
                    "death_failures": 0,
                },
            }
        ).model_dump(mode="json"),
    )
    participant = CombatParticipant(
        id="hero",
        name="Hero",
        side="player",
        initiative=20,
        hp_current=20,
        hp_max=20,
        character_link=True,
    )
    encounter = EncounterState(
        participants=[participant],
        active_participant_id="hero",
        ruleset="5.5e",
    )
    store.save_encounter("s-1", encounter.model_dump(mode="json"))
    return store


def test_commit_step_commits_economy_and_audit_once():
    store = open_store()
    service = ActionEconomyService(store=store)
    try:
        plan = ActionEconomyPlan(
            actor_id="hero",
            ruleset="5.5e",
            steps=[{"kind": "move", "distance_feet": 10}],
        )
        result = service.commit_step("s-1", plan)
        assert result["encounter"]["actor_economies"]["hero"]["movement"]["walk_remaining"] == 20
        audit = store.list_mutation_audit("s-1")
        assert len(audit) == 1
        assert {
            key: audit[0][key]
            for key in (
                "source",
                "command",
                "target_type",
                "target_id",
                "outcome",
                "reason",
            )
        } == {
            "source": "rest",
            "command": "action-economy",
            "target_type": "encounter",
            "target_id": result["encounter"]["id"],
            "outcome": "success",
            "reason": "action-economy step plan for actor hero",
        }
        assert audit[0]["session_id"] == "s-1"
        assert audit[0]["id"]
        assert audit[0]["timestamp"]
    finally:
        store.close()


def test_session_preparation_reads_once_and_pure_resolution_does_not_read(monkeypatch):
    store = open_store()
    service = ActionEconomyService(store=store)
    reads = []
    original_get_session = store.get_session
    original_get_encounter = store.get_encounter
    original_get_character = store.get_character

    def record(name, original):
        def wrapped(session_id):
            reads.append(name)
            return original(session_id)

        return wrapped

    monkeypatch.setattr(store, "get_session", record("session", original_get_session))
    monkeypatch.setattr(store, "get_encounter", record("encounter", original_get_encounter))
    monkeypatch.setattr(store, "get_character", record("character", original_get_character))
    try:
        plan = ActionEconomyPlan(
            actor_id="hero",
            ruleset="5.5e",
            steps=[{"kind": "move", "distance_feet": 10}],
        )

        prepared = service.prepare_plan("s-1", plan)
        assert reads == ["session", "encounter", "character"]

        reads.clear()
        resolved = service.prepare_commit(
            plan,
            prepared.encounter,
            character=prepared.character,
            npc_profile=prepared.npc_profile,
            rng=None,
        )
        assert reads == []
        assert resolved.encounter.actor_economies["hero"].movement.walk_remaining == 20
    finally:
        store.close()


def test_failed_or_repeated_step_cannot_spend_twice():
    store = open_store()
    service = ActionEconomyService(store=store)
    try:
        plan = ActionEconomyPlan(
            actor_id="hero",
            ruleset="5.5e",
            steps=[{"kind": "action", "action_id": "attack"}],
        )
        service.commit_step("s-1", plan)
        before = store.get_encounter("s-1")
        with pytest.raises(ActionEconomyError):
            service.commit_step("s-1", plan)
        assert store.get_encounter("s-1") == before
        assert len(store.list_mutation_audit("s-1")) == 1
    finally:
        store.close()


def test_store_rejects_noncanonical_documents_on_create_and_commit_without_writes():
    store = SqliteSessionStore(":memory:")
    canonical_character = Character.model_validate(
        {
            "id": "c-1",
            "identity": {
                "species_slug": "",
                "subspecies_slug": "",
                "background_slug": "",
                "alignment": None,
                "pronouns": "",
                "name": "Initial",
                "age": "",
                "height": "",
                "weight": "",
                "eyes": "",
                "skin": "",
                "hair": "",
                "appearance": "",
                "personality_traits": [],
                "ideals": [],
                "bonds": [],
                "flaws": [],
                "backstory": "",
            },
        }
    ).model_dump(mode="json")
    invalid_character = {**canonical_character, "noncanonical": True}
    invalid_encounter = EncounterState(
        participants=[
            CombatParticipant(
                id="hero",
                name="Hero",
                initiative=10,
                hp_current=10,
                hp_max=10,
                character_link=True,
            )
        ],
        active_participant_id="hero",
    ).model_dump(mode="json")
    invalid_encounter["noncanonical"] = True
    try:
        with pytest.raises(ValidationError):
            store.create_session("noncanonical", invalid_character)
        assert store.get_session("noncanonical") is None

        store.create_session(
            "strict",
            canonical_character,
        )
        before_character = store.get_character("strict")
        before_encounter = store.get_encounter("strict")
        with pytest.raises(ValidationError):
            store.commit_mutation(
                "strict",
                character=invalid_character,
                encounter=invalid_encounter,
                audit={
                    "source": "test",
                    "command": "import invalid document",
                    "target_type": "character",
                    "target_id": "c-1",
                    "outcome": "success",
                    "reason": "must reject",
                },
            )
        assert store.get_character("strict") == before_character
        assert store.get_encounter("strict") == before_encounter
        assert store.list_mutation_audit("strict") == []
    finally:
        store.close()


def test_failed_noncanonical_commit_leaves_document_and_audit_unchanged():
    store = open_store()
    before_character = store.get_character("s-1")
    before_encounter = store.get_encounter("s-1")
    try:
        with pytest.raises(ValidationError):
            store.commit_mutation(
                "s-1",
                character={**before_character, "noncanonical": True},
                encounter=before_encounter,
                audit={
                    "source": "test",
                    "command": "invalid document",
                    "target_type": "character",
                    "target_id": before_character["id"],
                    "outcome": "failure",
                    "reason": "must be atomic",
                },
            )
        assert store.get_character("s-1") == before_character
        assert store.get_encounter("s-1") == before_encounter
        assert store.list_mutation_audit("s-1") == []
    finally:
        store.close()


def test_store_rejects_noncanonical_save_and_read_documents_without_mutation():
    store = open_store()
    before = store.get_encounter("s-1")
    invalid_encounter = {
        **before,
        "noncanonical_states": {},
    }
    try:
        with pytest.raises(ValidationError):
            store.save_encounter("s-1", invalid_encounter)
        assert store.get_encounter("s-1") == before

        store._conn.execute(
            "UPDATE sessions SET encounter = ? WHERE id = ?",
            (
                '{"id":"noncanonical","active":true,"round":1,"participants":[],'
                '"noncanonical_states":{}}',
                "s-1",
            ),
        )
        with pytest.raises(ValidationError):
            store.get_encounter("s-1")
    finally:
        store.close()


@pytest.mark.parametrize("missing", ["character", "npc_profile"])
def test_missing_owned_actor_fails_before_roll_write_or_audit(monkeypatch, missing):
    store = SqliteSessionStore(":memory:")
    character = (
        None
        if missing == "character"
        else Character.model_validate(
            {
                "identity": {
                    "species_slug": "",
                    "subspecies_slug": "",
                    "background_slug": "",
                    "alignment": None,
                    "pronouns": "",
                    "name": "Hero",
                    "age": "",
                    "height": "",
                    "weight": "",
                    "eyes": "",
                    "skin": "",
                    "hair": "",
                    "appearance": "",
                    "personality_traits": [],
                    "ideals": [],
                    "bonds": [],
                    "flaws": [],
                    "backstory": "",
                },
                "hit_points": {
                    "current": 20,
                    "maximum": 20,
                    "temporary": 0,
                    "hit_dice_current": {},
                    "hit_dice_max": {},
                    "death_successes": 0,
                    "death_failures": 0,
                },
            }
        ).model_dump(mode="json")
    )
    store.create_session("missing-actor", character)
    encounter = EncounterState(
        participants=[
            CombatParticipant(
                id="actor",
                name="Actor",
                side="player",
                initiative=10,
                hp_current=10,
                hp_max=10,
                character_link=missing == "character",
            )
        ],
        active_participant_id="actor",
    )
    encounter.participants[0].npc_profile = (
        None if missing == "npc_profile" else encounter.participants[0].npc_profile
    )
    payload = encounter.model_dump(mode="json")
    if missing == "npc_profile":
        payload["participants"][0]["npc_profile"] = None
    store.save_encounter("missing-actor", payload)
    if missing == "npc_profile":
        original_get_encounter = store.get_encounter

        def get_missing_encounter(session_id):
            if session_id == "missing-actor":
                return payload
            return original_get_encounter(session_id)

        monkeypatch.setattr(store, "get_encounter", get_missing_encounter)

    class ForbiddenRng:
        def randint(self, *args):
            raise AssertionError("RNG must not run")

    before_encounter = store.get_encounter("missing-actor")
    before_character = store.get_character("missing-actor")
    try:
        with pytest.raises(ActionEconomyError):
            ActionEconomyService(store=store).commit_step(
                "missing-actor",
                ActionEconomyPlan(
                    actor_id="actor",
                    steps=[{"kind": "check", "ability": "wisdom", "dc": 10}],
                ),
                rng=ForbiddenRng(),
            )
        assert store.get_encounter("missing-actor") == before_encounter
        assert store.get_character("missing-actor") == before_character
        assert store.list_mutation_audit("missing-actor") == []
    finally:
        store.close()

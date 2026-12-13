from typing import Any

from pydantic import ValidationError

from app.models.action_economy import NPCProfile
from app.models.character.character import Character
from app.models.encounter import CombatParticipant, EncounterState
from app.services.encounter_transitions import (
    advance_turn,
    order_participants,
    remove_participant,
    start_encounter,
)
from app.type_defs import SessionStore


class EncounterError(Exception):
    def __init__(self, status_code: int, detail: str):
        super().__init__(detail)
        self.status_code = status_code
        self.detail = detail


class EncounterService:
    def __init__(self, store: SessionStore):
        self.store = store

    def start(
        self,
        session_id: str,
        participants: list[dict[str, Any]],
    ) -> dict[str, Any]:
        self._require_session(session_id)
        existing = self.store.get_encounter(session_id)
        if existing is not None and existing.get("active") is True:
            raise EncounterError(400, "Encounter is already active")
        character = self.store.get_character(session_id)
        typed_character = Character.model_validate(character) if character is not None else None
        try:
            normalized = [
                self._normalize_participant(values, index, typed_character)
                for index, values in enumerate(participants)
            ]
            encounter = start_encounter(normalized)
        except ValidationError as exc:
            raise EncounterError(400, "Invalid encounter participants") from exc
        saved = self.store.save_encounter(session_id, encounter.model_dump(mode="json"))
        assert saved is not None
        return saved

    def get(self, session_id: str) -> dict[str, Any]:
        self._require_session(session_id)
        encounter = self.store.get_encounter(session_id)
        if encounter is None:
            raise EncounterError(404, "No encounter for this session")
        return self._in_order(encounter)

    def add_participant(
        self,
        session_id: str,
        participant: dict[str, Any],
    ) -> dict[str, Any]:
        encounter = EncounterState.model_validate(self.get(session_id))
        if not encounter.active:
            raise EncounterError(400, "Encounter is not active")
        raw_character = self.store.get_character(session_id)
        character = Character.model_validate(raw_character) if raw_character is not None else None
        try:
            normalized = self._normalize_participant(
                participant,
                len(encounter.participants),
                character,
            )
            participants = [*encounter.participants, normalized]
            updated = EncounterState.model_validate(
                encounter.model_copy(
                    update={"participants": order_participants(participants)}
                ).model_dump()
            )
        except ValidationError as exc:
            raise EncounterError(400, "Invalid encounter participants") from exc
        saved = self.store.save_encounter(session_id, updated.model_dump(mode="json"))
        assert saved is not None
        return self._in_order(saved)

    def remove_participant(
        self,
        session_id: str,
        participant_id: str,
    ) -> dict[str, Any] | None:
        encounter = EncounterState.model_validate(self.get(session_id))
        try:
            updated = remove_participant(encounter, participant_id)
        except KeyError as exc:
            raise EncounterError(404, "Participant not found") from exc
        if not updated.participants:
            self.store.save_encounter(session_id, None)
            return None
        saved = self.store.save_encounter(session_id, updated.model_dump(mode="json"))
        assert saved is not None
        return self._in_order(saved)

    def advance(self, session_id: str) -> dict[str, Any]:
        encounter = EncounterState.model_validate(self.get(session_id))
        if not encounter.active:
            raise EncounterError(400, "Encounter is not active")
        character = None
        raw_character = self.store.get_character(session_id)
        if raw_character is not None:
            character = Character.model_validate(raw_character)
        try:
            changed = advance_turn(encounter, character=character)
            audit = {
                "source": "server",
                "command": "end-turn",
                "target_type": "encounter",
                "target_id": encounter.id,
                "outcome": "success",
                "reason": "encounter turn advanced",
            }
            kwargs: dict[str, Any] = {
                "encounter": changed.model_dump(mode="json"),
                "audit": audit,
            }
            next_actor = next(
                (
                    participant
                    for participant in changed.participants
                    if participant.id == changed.active_participant_id
                ),
                None,
            )
            if character is not None and next_actor is not None and next_actor.character_link:
                from app.services.action_economy.action_economy_resolutions import (
                    recharge_resources,
                )

                recharged = recharge_resources(character, None, "turn")
                if recharged["character"] is not None:
                    recharged_character = recharged["character"]
                    kwargs["character"] = Character.model_validate(recharged_character).model_dump(
                        mode="json"
                    )
            saved = self.store.commit_mutation(session_id, **kwargs)
            return self._in_order(saved["encounter"])
        except (KeyError, ValueError) as exc:
            raise EncounterError(409, "Encounter turn could not be advanced") from exc

    def end(self, session_id: str) -> None:
        self.get(session_id)
        self.store.save_encounter(session_id, None)

    def _require_session(self, session_id: str) -> None:
        if self.store.get_session(session_id) is None:
            raise EncounterError(404, "Session not found")

    @staticmethod
    def _character_hp(character: Character) -> tuple[int, int]:
        return character.hit_points.current, character.hit_points.maximum

    @classmethod
    def _normalize_participant(
        cls,
        values: dict[str, object],
        order: int,
        character: Character | None,
    ) -> CombatParticipant:
        data = dict(values)
        if data.get("character_link"):
            if character is None:
                raise EncounterError(
                    400,
                    "A linked participant requires a session character",
                )
            data["hp_current"], data["hp_max"] = cls._character_hp(character)
            data["conditions"] = list(character.conditions)
        elif data.get("npc_profile") is None:
            data["npc_profile"] = NPCProfile()
        data["order"] = order
        return CombatParticipant.model_validate(data)

    @staticmethod
    def _in_order(encounter: dict[str, Any]) -> dict[str, Any]:
        state = EncounterState.model_validate(encounter)
        state = state.model_copy(update={"participants": order_participants(state.participants)})
        return state.model_dump(mode="json")

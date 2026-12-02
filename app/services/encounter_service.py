from typing import Any

from pydantic import ValidationError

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
        normalized = []
        for index, values in enumerate(participants):
            data = dict(values)
            if data.get("character_link"):
                if character is None:
                    raise EncounterError(
                        400,
                        "A linked participant requires a session character",
                    )
                data["hp_current"] = character["hp_current"]
                data["hp_max"] = character["hp_max"]
                data["conditions"] = character.get("conditions") or []
            data["order"] = index
            normalized.append(CombatParticipant.model_validate(data))
        try:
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
        values = dict(participant)
        values["order"] = len(encounter.participants)
        if values.get("character_link"):
            character = self.store.get_character(session_id)
            if character is None:
                raise EncounterError(400, "A linked participant requires a session character")
            values["hp_current"] = character["hp_current"]
            values["hp_max"] = character["hp_max"]
            values["conditions"] = character.get("conditions") or []
        try:
            participants = [*encounter.participants, CombatParticipant.model_validate(values)]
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

    def update_participant(
        self,
        session_id: str,
        participant_id: str,
        *,
        hp_current: int | None = None,
        conditions: list[str] | None = None,
    ) -> dict[str, Any]:
        encounter = EncounterState.model_validate(self.get(session_id))
        target = next(
            (
                participant
                for participant in encounter.participants
                if participant.id == participant_id
            ),
            None,
        )
        if target is None:
            raise EncounterError(404, "Participant not found")
        changes = {}
        if hp_current is not None:
            changes["hp_current"] = hp_current
        if conditions is not None:
            changes["conditions"] = conditions
        updated_participant = target.model_copy(update=changes)
        try:
            updated_participant = CombatParticipant.model_validate(updated_participant.model_dump())
        except ValidationError as exc:
            raise EncounterError(400, "Invalid participant update") from exc
        participants = [
            updated_participant if participant.id == participant_id else participant
            for participant in encounter.participants
        ]
        updated = encounter.model_copy(update={"participants": participants})
        saved = self.store.save_encounter(
            session_id,
            updated.model_dump(mode="json"),
            sync_character=target.character_link,
        )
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
        saved = self.store.save_encounter(
            session_id,
            advance_turn(encounter).model_dump(mode="json"),
        )
        assert saved is not None
        return self._in_order(saved)

    def end(self, session_id: str) -> None:
        self.get(session_id)
        self.store.save_encounter(session_id, None)

    def _require_session(self, session_id: str) -> None:
        if self.store.get_session(session_id) is None:
            raise EncounterError(404, "Session not found")

    @staticmethod
    def _in_order(encounter: dict[str, Any]) -> dict[str, Any]:
        state = EncounterState.model_validate(encounter)
        state = state.model_copy(update={"participants": order_participants(state.participants)})
        return state.model_dump(mode="json")

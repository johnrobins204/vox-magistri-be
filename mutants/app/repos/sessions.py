"""Repository for session lifecycle, state snapshots, and audited mutations."""

import json
import sqlite3
from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Any
from uuid import uuid4

from app.repos.db import SqliteDatabase
from app.repos.repo_helpers import (
    audit_from_row,
    deepcopy_json,
    message_from_row,
    prepare_character,
    prepare_encounter,
    validate_audit,
    validate_audit_target,
)

MUTATION_UNSET: object = object()
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


@dataclass(frozen=True)
class _PreparedMutation:
    audit_id: str
    timestamp: datetime
    audit: dict[str, Any]
    character_supplied: bool
    character_data: dict[str, Any] | None
    character_text: str | None
    encounter_supplied: bool
    encounter_data: dict[str, Any] | None
    encounter_text: str | None
mutants_x__prepare_mutation__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__prepare_mutation__mutmut)
def _prepare_mutation(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_orig(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_1(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id and len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_2(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) and not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_3(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_4(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_5(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) >= 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_6(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 65:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_7(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError(None)
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_8(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("XXinvalid mutation session idXX")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_9(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("INVALID MUTATION SESSION ID")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_10(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_11(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError(None)
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_12(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("XXmutation audit is requiredXX")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_13(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("MUTATION AUDIT IS REQUIRED")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_14(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(None, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_15(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=None)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_16(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_17(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, )

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_18(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=False)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_19(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = None
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_20(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_21(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = None
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_22(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if (character_supplied) and False else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_23(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if (character_supplied) or True else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_24(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(None) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_25(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = None
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_26(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_27(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = None
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_28(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if (encounter_supplied) and False else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_29(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if (encounter_supplied) or True else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_30(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(None) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_31(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=None,
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_32(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=None,
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_33(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=None,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_34(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=None,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_35(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=None,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_36(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=None,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_37(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=None,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_38(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=None,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_39(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=None,
    )


def x__prepare_mutation__mutmut_40(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_41(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_42(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_43(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_44(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_45(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_46(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_47(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_48(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        )


def x__prepare_mutation__mutmut_49(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(None),
        timestamp=datetime.now(UTC),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )


def x__prepare_mutation__mutmut_50(
    session_id: str,
    *,
    character: dict[str, Any] | None | object,
    encounter: dict[str, Any] | None | object,
    audit: dict[str, Any] | None,
) -> _PreparedMutation:
    if not isinstance(session_id, str) or not session_id or len(session_id) > 64:
        raise ValueError("invalid mutation session id")
    if not isinstance(audit, dict):
        raise ValueError("mutation audit is required")
    validate_audit(audit, required=True)

    character_supplied = character is not MUTATION_UNSET
    character_data, character_text = (
        prepare_character(character) if character_supplied else (None, None)
    )
    encounter_supplied = encounter is not MUTATION_UNSET
    encounter_data, encounter_text = (
        prepare_encounter(encounter) if encounter_supplied else (None, None)
    )
    return _PreparedMutation(
        audit_id=str(uuid4()),
        timestamp=datetime.now(None),
        audit=audit,
        character_supplied=character_supplied,
        character_data=character_data,
        character_text=character_text,
        encounter_supplied=encounter_supplied,
        encounter_data=encounter_data,
        encounter_text=encounter_text,
    )

mutants_x__prepare_mutation__mutmut['_mutmut_orig'] = x__prepare_mutation__mutmut_orig # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_1'] = x__prepare_mutation__mutmut_1 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_2'] = x__prepare_mutation__mutmut_2 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_3'] = x__prepare_mutation__mutmut_3 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_4'] = x__prepare_mutation__mutmut_4 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_5'] = x__prepare_mutation__mutmut_5 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_6'] = x__prepare_mutation__mutmut_6 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_7'] = x__prepare_mutation__mutmut_7 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_8'] = x__prepare_mutation__mutmut_8 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_9'] = x__prepare_mutation__mutmut_9 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_10'] = x__prepare_mutation__mutmut_10 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_11'] = x__prepare_mutation__mutmut_11 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_12'] = x__prepare_mutation__mutmut_12 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_13'] = x__prepare_mutation__mutmut_13 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_14'] = x__prepare_mutation__mutmut_14 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_15'] = x__prepare_mutation__mutmut_15 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_16'] = x__prepare_mutation__mutmut_16 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_17'] = x__prepare_mutation__mutmut_17 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_18'] = x__prepare_mutation__mutmut_18 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_19'] = x__prepare_mutation__mutmut_19 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_20'] = x__prepare_mutation__mutmut_20 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_21'] = x__prepare_mutation__mutmut_21 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_22'] = x__prepare_mutation__mutmut_22 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_23'] = x__prepare_mutation__mutmut_23 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_24'] = x__prepare_mutation__mutmut_24 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_25'] = x__prepare_mutation__mutmut_25 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_26'] = x__prepare_mutation__mutmut_26 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_27'] = x__prepare_mutation__mutmut_27 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_28'] = x__prepare_mutation__mutmut_28 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_29'] = x__prepare_mutation__mutmut_29 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_30'] = x__prepare_mutation__mutmut_30 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_31'] = x__prepare_mutation__mutmut_31 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_32'] = x__prepare_mutation__mutmut_32 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_33'] = x__prepare_mutation__mutmut_33 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_34'] = x__prepare_mutation__mutmut_34 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_35'] = x__prepare_mutation__mutmut_35 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_36'] = x__prepare_mutation__mutmut_36 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_37'] = x__prepare_mutation__mutmut_37 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_38'] = x__prepare_mutation__mutmut_38 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_39'] = x__prepare_mutation__mutmut_39 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_40'] = x__prepare_mutation__mutmut_40 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_41'] = x__prepare_mutation__mutmut_41 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_42'] = x__prepare_mutation__mutmut_42 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_43'] = x__prepare_mutation__mutmut_43 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_44'] = x__prepare_mutation__mutmut_44 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_45'] = x__prepare_mutation__mutmut_45 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_46'] = x__prepare_mutation__mutmut_46 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_47'] = x__prepare_mutation__mutmut_47 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_48'] = x__prepare_mutation__mutmut_48 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_49'] = x__prepare_mutation__mutmut_49 # type: ignore # mutmut generated
mutants_x__prepare_mutation__mutmut['x__prepare_mutation__mutmut_50'] = x__prepare_mutation__mutmut_50 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__validate_mutation_targets__mutmut)
def _validate_mutation_targets(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_orig(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_1(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is not None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_2(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError(None)
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_3(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("XXlinked session character is requiredXX")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_4(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("LINKED SESSION CHARACTER IS REQUIRED")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_5(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = None
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_6(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get(None)
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_7(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("XXidXX")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_8(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("ID")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_9(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None or req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_10(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_11(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["XXidXX"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_12(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["ID"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_13(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] == existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_14(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError(None)
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_15(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("XXcharacter target does not belong to this sessionXX")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_16(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("CHARACTER TARGET DOES NOT BELONG TO THIS SESSION")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_17(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None or req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_18(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None or existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_19(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied or req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_20(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_21(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_22(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["XXidXX"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_23(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["ID"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_24(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] == existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_25(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get(None)
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_26(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("XXidXX")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_27(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("ID")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_28(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError(None)

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_29(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("XXencounter target does not belong to this sessionXX")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_30(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("ENCOUNTER TARGET DOES NOT BELONG TO THIS SESSION")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_31(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        None,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_32(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=None,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_33(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=None,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_34(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=None,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_35(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=None,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_36(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=None,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_37(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=None,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_38(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=None,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_39(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_40(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_41(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_42(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_43(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_44(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_45(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        economy_supplied=False,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_46(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_data=None,
    )


def x__validate_mutation_targets__mutmut_47(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=False,
        )


def x__validate_mutation_targets__mutmut_48(
    req: _PreparedMutation,
    existing_character: dict[str, Any] | None,
    existing_encounter: dict[str, Any] | None,
) -> None:
    if req.character_supplied:
        if existing_character is None:
            raise ValueError("linked session character is required")
        existing_character_id = existing_character.get("id")
        if existing_character_id is not None and req.character_data["id"] != existing_character_id:
            raise ValueError("character target does not belong to this session")
    if (
        req.encounter_supplied
        and req.encounter_data is not None
        and existing_encounter is not None
        and req.encounter_data["id"] != existing_encounter.get("id")
    ):
        raise ValueError("encounter target does not belong to this session")

    validate_audit_target(
        req.audit,
        existing_character=existing_character,
        existing_encounter=existing_encounter,
        character_supplied=req.character_supplied,
        character_data=req.character_data,
        encounter_supplied=req.encounter_supplied,
        encounter_data=req.encounter_data,
        economy_supplied=True,
        economy_data=None,
    )

mutants_x__validate_mutation_targets__mutmut['_mutmut_orig'] = x__validate_mutation_targets__mutmut_orig # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_1'] = x__validate_mutation_targets__mutmut_1 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_2'] = x__validate_mutation_targets__mutmut_2 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_3'] = x__validate_mutation_targets__mutmut_3 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_4'] = x__validate_mutation_targets__mutmut_4 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_5'] = x__validate_mutation_targets__mutmut_5 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_6'] = x__validate_mutation_targets__mutmut_6 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_7'] = x__validate_mutation_targets__mutmut_7 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_8'] = x__validate_mutation_targets__mutmut_8 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_9'] = x__validate_mutation_targets__mutmut_9 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_10'] = x__validate_mutation_targets__mutmut_10 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_11'] = x__validate_mutation_targets__mutmut_11 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_12'] = x__validate_mutation_targets__mutmut_12 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_13'] = x__validate_mutation_targets__mutmut_13 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_14'] = x__validate_mutation_targets__mutmut_14 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_15'] = x__validate_mutation_targets__mutmut_15 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_16'] = x__validate_mutation_targets__mutmut_16 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_17'] = x__validate_mutation_targets__mutmut_17 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_18'] = x__validate_mutation_targets__mutmut_18 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_19'] = x__validate_mutation_targets__mutmut_19 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_20'] = x__validate_mutation_targets__mutmut_20 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_21'] = x__validate_mutation_targets__mutmut_21 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_22'] = x__validate_mutation_targets__mutmut_22 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_23'] = x__validate_mutation_targets__mutmut_23 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_24'] = x__validate_mutation_targets__mutmut_24 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_25'] = x__validate_mutation_targets__mutmut_25 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_26'] = x__validate_mutation_targets__mutmut_26 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_27'] = x__validate_mutation_targets__mutmut_27 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_28'] = x__validate_mutation_targets__mutmut_28 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_29'] = x__validate_mutation_targets__mutmut_29 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_30'] = x__validate_mutation_targets__mutmut_30 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_31'] = x__validate_mutation_targets__mutmut_31 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_32'] = x__validate_mutation_targets__mutmut_32 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_33'] = x__validate_mutation_targets__mutmut_33 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_34'] = x__validate_mutation_targets__mutmut_34 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_35'] = x__validate_mutation_targets__mutmut_35 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_36'] = x__validate_mutation_targets__mutmut_36 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_37'] = x__validate_mutation_targets__mutmut_37 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_38'] = x__validate_mutation_targets__mutmut_38 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_39'] = x__validate_mutation_targets__mutmut_39 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_40'] = x__validate_mutation_targets__mutmut_40 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_41'] = x__validate_mutation_targets__mutmut_41 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_42'] = x__validate_mutation_targets__mutmut_42 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_43'] = x__validate_mutation_targets__mutmut_43 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_44'] = x__validate_mutation_targets__mutmut_44 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_45'] = x__validate_mutation_targets__mutmut_45 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_46'] = x__validate_mutation_targets__mutmut_46 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_47'] = x__validate_mutation_targets__mutmut_47 # type: ignore # mutmut generated
mutants_x__validate_mutation_targets__mutmut['x__validate_mutation_targets__mutmut_48'] = x__validate_mutation_targets__mutmut_48 # type: ignore # mutmut generated
mutants_x__apply_session_target_updates__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__apply_session_target_updates__mutmut)
def _apply_session_target_updates(
    conn: sqlite3.Connection,
    session_id: str,
    req: _PreparedMutation,
) -> None:
    assignments: list[str] = []
    params: list[Any] = []
    if req.character_supplied:
        assignments.append("character = ?")
        params.append(req.character_text)
    if req.encounter_supplied:
        assignments.append("encounter = ?")
        params.append(req.encounter_text)
    if not assignments:
        return
    params.append(session_id)
    cursor = conn.execute(
        f"UPDATE sessions SET {', '.join(assignments)} WHERE id = ?",
        params,
    )
    if cursor.rowcount == 0:
        raise KeyError(session_id)


def x__apply_session_target_updates__mutmut_orig(
    conn: sqlite3.Connection,
    session_id: str,
    req: _PreparedMutation,
) -> None:
    assignments: list[str] = []
    params: list[Any] = []
    if req.character_supplied:
        assignments.append("character = ?")
        params.append(req.character_text)
    if req.encounter_supplied:
        assignments.append("encounter = ?")
        params.append(req.encounter_text)
    if not assignments:
        return
    params.append(session_id)
    cursor = conn.execute(
        f"UPDATE sessions SET {', '.join(assignments)} WHERE id = ?",
        params,
    )
    if cursor.rowcount == 0:
        raise KeyError(session_id)


def x__apply_session_target_updates__mutmut_1(
    conn: sqlite3.Connection,
    session_id: str,
    req: _PreparedMutation,
) -> None:
    assignments: list[str] = None
    params: list[Any] = []
    if req.character_supplied:
        assignments.append("character = ?")
        params.append(req.character_text)
    if req.encounter_supplied:
        assignments.append("encounter = ?")
        params.append(req.encounter_text)
    if not assignments:
        return
    params.append(session_id)
    cursor = conn.execute(
        f"UPDATE sessions SET {', '.join(assignments)} WHERE id = ?",
        params,
    )
    if cursor.rowcount == 0:
        raise KeyError(session_id)


def x__apply_session_target_updates__mutmut_2(
    conn: sqlite3.Connection,
    session_id: str,
    req: _PreparedMutation,
) -> None:
    assignments: list[str] = []
    params: list[Any] = None
    if req.character_supplied:
        assignments.append("character = ?")
        params.append(req.character_text)
    if req.encounter_supplied:
        assignments.append("encounter = ?")
        params.append(req.encounter_text)
    if not assignments:
        return
    params.append(session_id)
    cursor = conn.execute(
        f"UPDATE sessions SET {', '.join(assignments)} WHERE id = ?",
        params,
    )
    if cursor.rowcount == 0:
        raise KeyError(session_id)


def x__apply_session_target_updates__mutmut_3(
    conn: sqlite3.Connection,
    session_id: str,
    req: _PreparedMutation,
) -> None:
    assignments: list[str] = []
    params: list[Any] = []
    if req.character_supplied:
        assignments.append(None)
        params.append(req.character_text)
    if req.encounter_supplied:
        assignments.append("encounter = ?")
        params.append(req.encounter_text)
    if not assignments:
        return
    params.append(session_id)
    cursor = conn.execute(
        f"UPDATE sessions SET {', '.join(assignments)} WHERE id = ?",
        params,
    )
    if cursor.rowcount == 0:
        raise KeyError(session_id)


def x__apply_session_target_updates__mutmut_4(
    conn: sqlite3.Connection,
    session_id: str,
    req: _PreparedMutation,
) -> None:
    assignments: list[str] = []
    params: list[Any] = []
    if req.character_supplied:
        assignments.append("XXcharacter = ?XX")
        params.append(req.character_text)
    if req.encounter_supplied:
        assignments.append("encounter = ?")
        params.append(req.encounter_text)
    if not assignments:
        return
    params.append(session_id)
    cursor = conn.execute(
        f"UPDATE sessions SET {', '.join(assignments)} WHERE id = ?",
        params,
    )
    if cursor.rowcount == 0:
        raise KeyError(session_id)


def x__apply_session_target_updates__mutmut_5(
    conn: sqlite3.Connection,
    session_id: str,
    req: _PreparedMutation,
) -> None:
    assignments: list[str] = []
    params: list[Any] = []
    if req.character_supplied:
        assignments.append("CHARACTER = ?")
        params.append(req.character_text)
    if req.encounter_supplied:
        assignments.append("encounter = ?")
        params.append(req.encounter_text)
    if not assignments:
        return
    params.append(session_id)
    cursor = conn.execute(
        f"UPDATE sessions SET {', '.join(assignments)} WHERE id = ?",
        params,
    )
    if cursor.rowcount == 0:
        raise KeyError(session_id)


def x__apply_session_target_updates__mutmut_6(
    conn: sqlite3.Connection,
    session_id: str,
    req: _PreparedMutation,
) -> None:
    assignments: list[str] = []
    params: list[Any] = []
    if req.character_supplied:
        assignments.append("character = ?")
        params.append(None)
    if req.encounter_supplied:
        assignments.append("encounter = ?")
        params.append(req.encounter_text)
    if not assignments:
        return
    params.append(session_id)
    cursor = conn.execute(
        f"UPDATE sessions SET {', '.join(assignments)} WHERE id = ?",
        params,
    )
    if cursor.rowcount == 0:
        raise KeyError(session_id)


def x__apply_session_target_updates__mutmut_7(
    conn: sqlite3.Connection,
    session_id: str,
    req: _PreparedMutation,
) -> None:
    assignments: list[str] = []
    params: list[Any] = []
    if req.character_supplied:
        assignments.append("character = ?")
        params.append(req.character_text)
    if req.encounter_supplied:
        assignments.append(None)
        params.append(req.encounter_text)
    if not assignments:
        return
    params.append(session_id)
    cursor = conn.execute(
        f"UPDATE sessions SET {', '.join(assignments)} WHERE id = ?",
        params,
    )
    if cursor.rowcount == 0:
        raise KeyError(session_id)


def x__apply_session_target_updates__mutmut_8(
    conn: sqlite3.Connection,
    session_id: str,
    req: _PreparedMutation,
) -> None:
    assignments: list[str] = []
    params: list[Any] = []
    if req.character_supplied:
        assignments.append("character = ?")
        params.append(req.character_text)
    if req.encounter_supplied:
        assignments.append("XXencounter = ?XX")
        params.append(req.encounter_text)
    if not assignments:
        return
    params.append(session_id)
    cursor = conn.execute(
        f"UPDATE sessions SET {', '.join(assignments)} WHERE id = ?",
        params,
    )
    if cursor.rowcount == 0:
        raise KeyError(session_id)


def x__apply_session_target_updates__mutmut_9(
    conn: sqlite3.Connection,
    session_id: str,
    req: _PreparedMutation,
) -> None:
    assignments: list[str] = []
    params: list[Any] = []
    if req.character_supplied:
        assignments.append("character = ?")
        params.append(req.character_text)
    if req.encounter_supplied:
        assignments.append("ENCOUNTER = ?")
        params.append(req.encounter_text)
    if not assignments:
        return
    params.append(session_id)
    cursor = conn.execute(
        f"UPDATE sessions SET {', '.join(assignments)} WHERE id = ?",
        params,
    )
    if cursor.rowcount == 0:
        raise KeyError(session_id)


def x__apply_session_target_updates__mutmut_10(
    conn: sqlite3.Connection,
    session_id: str,
    req: _PreparedMutation,
) -> None:
    assignments: list[str] = []
    params: list[Any] = []
    if req.character_supplied:
        assignments.append("character = ?")
        params.append(req.character_text)
    if req.encounter_supplied:
        assignments.append("encounter = ?")
        params.append(None)
    if not assignments:
        return
    params.append(session_id)
    cursor = conn.execute(
        f"UPDATE sessions SET {', '.join(assignments)} WHERE id = ?",
        params,
    )
    if cursor.rowcount == 0:
        raise KeyError(session_id)


def x__apply_session_target_updates__mutmut_11(
    conn: sqlite3.Connection,
    session_id: str,
    req: _PreparedMutation,
) -> None:
    assignments: list[str] = []
    params: list[Any] = []
    if req.character_supplied:
        assignments.append("character = ?")
        params.append(req.character_text)
    if req.encounter_supplied:
        assignments.append("encounter = ?")
        params.append(req.encounter_text)
    if assignments:
        return
    params.append(session_id)
    cursor = conn.execute(
        f"UPDATE sessions SET {', '.join(assignments)} WHERE id = ?",
        params,
    )
    if cursor.rowcount == 0:
        raise KeyError(session_id)


def x__apply_session_target_updates__mutmut_12(
    conn: sqlite3.Connection,
    session_id: str,
    req: _PreparedMutation,
) -> None:
    assignments: list[str] = []
    params: list[Any] = []
    if req.character_supplied:
        assignments.append("character = ?")
        params.append(req.character_text)
    if req.encounter_supplied:
        assignments.append("encounter = ?")
        params.append(req.encounter_text)
    if not assignments:
        return
    params.append(None)
    cursor = conn.execute(
        f"UPDATE sessions SET {', '.join(assignments)} WHERE id = ?",
        params,
    )
    if cursor.rowcount == 0:
        raise KeyError(session_id)


def x__apply_session_target_updates__mutmut_13(
    conn: sqlite3.Connection,
    session_id: str,
    req: _PreparedMutation,
) -> None:
    assignments: list[str] = []
    params: list[Any] = []
    if req.character_supplied:
        assignments.append("character = ?")
        params.append(req.character_text)
    if req.encounter_supplied:
        assignments.append("encounter = ?")
        params.append(req.encounter_text)
    if not assignments:
        return
    params.append(session_id)
    cursor = None
    if cursor.rowcount == 0:
        raise KeyError(session_id)


def x__apply_session_target_updates__mutmut_14(
    conn: sqlite3.Connection,
    session_id: str,
    req: _PreparedMutation,
) -> None:
    assignments: list[str] = []
    params: list[Any] = []
    if req.character_supplied:
        assignments.append("character = ?")
        params.append(req.character_text)
    if req.encounter_supplied:
        assignments.append("encounter = ?")
        params.append(req.encounter_text)
    if not assignments:
        return
    params.append(session_id)
    cursor = conn.execute(
        None,
        params,
    )
    if cursor.rowcount == 0:
        raise KeyError(session_id)


def x__apply_session_target_updates__mutmut_15(
    conn: sqlite3.Connection,
    session_id: str,
    req: _PreparedMutation,
) -> None:
    assignments: list[str] = []
    params: list[Any] = []
    if req.character_supplied:
        assignments.append("character = ?")
        params.append(req.character_text)
    if req.encounter_supplied:
        assignments.append("encounter = ?")
        params.append(req.encounter_text)
    if not assignments:
        return
    params.append(session_id)
    cursor = conn.execute(
        f"UPDATE sessions SET {', '.join(assignments)} WHERE id = ?",
        None,
    )
    if cursor.rowcount == 0:
        raise KeyError(session_id)


def x__apply_session_target_updates__mutmut_16(
    conn: sqlite3.Connection,
    session_id: str,
    req: _PreparedMutation,
) -> None:
    assignments: list[str] = []
    params: list[Any] = []
    if req.character_supplied:
        assignments.append("character = ?")
        params.append(req.character_text)
    if req.encounter_supplied:
        assignments.append("encounter = ?")
        params.append(req.encounter_text)
    if not assignments:
        return
    params.append(session_id)
    cursor = conn.execute(
        params,
    )
    if cursor.rowcount == 0:
        raise KeyError(session_id)


def x__apply_session_target_updates__mutmut_17(
    conn: sqlite3.Connection,
    session_id: str,
    req: _PreparedMutation,
) -> None:
    assignments: list[str] = []
    params: list[Any] = []
    if req.character_supplied:
        assignments.append("character = ?")
        params.append(req.character_text)
    if req.encounter_supplied:
        assignments.append("encounter = ?")
        params.append(req.encounter_text)
    if not assignments:
        return
    params.append(session_id)
    cursor = conn.execute(
        f"UPDATE sessions SET {', '.join(assignments)} WHERE id = ?",
        )
    if cursor.rowcount == 0:
        raise KeyError(session_id)


def x__apply_session_target_updates__mutmut_18(
    conn: sqlite3.Connection,
    session_id: str,
    req: _PreparedMutation,
) -> None:
    assignments: list[str] = []
    params: list[Any] = []
    if req.character_supplied:
        assignments.append("character = ?")
        params.append(req.character_text)
    if req.encounter_supplied:
        assignments.append("encounter = ?")
        params.append(req.encounter_text)
    if not assignments:
        return
    params.append(session_id)
    cursor = conn.execute(
        f"UPDATE sessions SET {', '.join(None)} WHERE id = ?",
        params,
    )
    if cursor.rowcount == 0:
        raise KeyError(session_id)


def x__apply_session_target_updates__mutmut_19(
    conn: sqlite3.Connection,
    session_id: str,
    req: _PreparedMutation,
) -> None:
    assignments: list[str] = []
    params: list[Any] = []
    if req.character_supplied:
        assignments.append("character = ?")
        params.append(req.character_text)
    if req.encounter_supplied:
        assignments.append("encounter = ?")
        params.append(req.encounter_text)
    if not assignments:
        return
    params.append(session_id)
    cursor = conn.execute(
        f"UPDATE sessions SET {'XX, XX'.join(assignments)} WHERE id = ?",
        params,
    )
    if cursor.rowcount == 0:
        raise KeyError(session_id)


def x__apply_session_target_updates__mutmut_20(
    conn: sqlite3.Connection,
    session_id: str,
    req: _PreparedMutation,
) -> None:
    assignments: list[str] = []
    params: list[Any] = []
    if req.character_supplied:
        assignments.append("character = ?")
        params.append(req.character_text)
    if req.encounter_supplied:
        assignments.append("encounter = ?")
        params.append(req.encounter_text)
    if not assignments:
        return
    params.append(session_id)
    cursor = conn.execute(
        f"UPDATE sessions SET {', '.join(assignments)} WHERE id = ?",
        params,
    )
    if cursor.rowcount != 0:
        raise KeyError(session_id)


def x__apply_session_target_updates__mutmut_21(
    conn: sqlite3.Connection,
    session_id: str,
    req: _PreparedMutation,
) -> None:
    assignments: list[str] = []
    params: list[Any] = []
    if req.character_supplied:
        assignments.append("character = ?")
        params.append(req.character_text)
    if req.encounter_supplied:
        assignments.append("encounter = ?")
        params.append(req.encounter_text)
    if not assignments:
        return
    params.append(session_id)
    cursor = conn.execute(
        f"UPDATE sessions SET {', '.join(assignments)} WHERE id = ?",
        params,
    )
    if cursor.rowcount == 1:
        raise KeyError(session_id)


def x__apply_session_target_updates__mutmut_22(
    conn: sqlite3.Connection,
    session_id: str,
    req: _PreparedMutation,
) -> None:
    assignments: list[str] = []
    params: list[Any] = []
    if req.character_supplied:
        assignments.append("character = ?")
        params.append(req.character_text)
    if req.encounter_supplied:
        assignments.append("encounter = ?")
        params.append(req.encounter_text)
    if not assignments:
        return
    params.append(session_id)
    cursor = conn.execute(
        f"UPDATE sessions SET {', '.join(assignments)} WHERE id = ?",
        params,
    )
    if cursor.rowcount == 0:
        raise KeyError(None)

mutants_x__apply_session_target_updates__mutmut['_mutmut_orig'] = x__apply_session_target_updates__mutmut_orig # type: ignore # mutmut generated
mutants_x__apply_session_target_updates__mutmut['x__apply_session_target_updates__mutmut_1'] = x__apply_session_target_updates__mutmut_1 # type: ignore # mutmut generated
mutants_x__apply_session_target_updates__mutmut['x__apply_session_target_updates__mutmut_2'] = x__apply_session_target_updates__mutmut_2 # type: ignore # mutmut generated
mutants_x__apply_session_target_updates__mutmut['x__apply_session_target_updates__mutmut_3'] = x__apply_session_target_updates__mutmut_3 # type: ignore # mutmut generated
mutants_x__apply_session_target_updates__mutmut['x__apply_session_target_updates__mutmut_4'] = x__apply_session_target_updates__mutmut_4 # type: ignore # mutmut generated
mutants_x__apply_session_target_updates__mutmut['x__apply_session_target_updates__mutmut_5'] = x__apply_session_target_updates__mutmut_5 # type: ignore # mutmut generated
mutants_x__apply_session_target_updates__mutmut['x__apply_session_target_updates__mutmut_6'] = x__apply_session_target_updates__mutmut_6 # type: ignore # mutmut generated
mutants_x__apply_session_target_updates__mutmut['x__apply_session_target_updates__mutmut_7'] = x__apply_session_target_updates__mutmut_7 # type: ignore # mutmut generated
mutants_x__apply_session_target_updates__mutmut['x__apply_session_target_updates__mutmut_8'] = x__apply_session_target_updates__mutmut_8 # type: ignore # mutmut generated
mutants_x__apply_session_target_updates__mutmut['x__apply_session_target_updates__mutmut_9'] = x__apply_session_target_updates__mutmut_9 # type: ignore # mutmut generated
mutants_x__apply_session_target_updates__mutmut['x__apply_session_target_updates__mutmut_10'] = x__apply_session_target_updates__mutmut_10 # type: ignore # mutmut generated
mutants_x__apply_session_target_updates__mutmut['x__apply_session_target_updates__mutmut_11'] = x__apply_session_target_updates__mutmut_11 # type: ignore # mutmut generated
mutants_x__apply_session_target_updates__mutmut['x__apply_session_target_updates__mutmut_12'] = x__apply_session_target_updates__mutmut_12 # type: ignore # mutmut generated
mutants_x__apply_session_target_updates__mutmut['x__apply_session_target_updates__mutmut_13'] = x__apply_session_target_updates__mutmut_13 # type: ignore # mutmut generated
mutants_x__apply_session_target_updates__mutmut['x__apply_session_target_updates__mutmut_14'] = x__apply_session_target_updates__mutmut_14 # type: ignore # mutmut generated
mutants_x__apply_session_target_updates__mutmut['x__apply_session_target_updates__mutmut_15'] = x__apply_session_target_updates__mutmut_15 # type: ignore # mutmut generated
mutants_x__apply_session_target_updates__mutmut['x__apply_session_target_updates__mutmut_16'] = x__apply_session_target_updates__mutmut_16 # type: ignore # mutmut generated
mutants_x__apply_session_target_updates__mutmut['x__apply_session_target_updates__mutmut_17'] = x__apply_session_target_updates__mutmut_17 # type: ignore # mutmut generated
mutants_x__apply_session_target_updates__mutmut['x__apply_session_target_updates__mutmut_18'] = x__apply_session_target_updates__mutmut_18 # type: ignore # mutmut generated
mutants_x__apply_session_target_updates__mutmut['x__apply_session_target_updates__mutmut_19'] = x__apply_session_target_updates__mutmut_19 # type: ignore # mutmut generated
mutants_x__apply_session_target_updates__mutmut['x__apply_session_target_updates__mutmut_20'] = x__apply_session_target_updates__mutmut_20 # type: ignore # mutmut generated
mutants_x__apply_session_target_updates__mutmut['x__apply_session_target_updates__mutmut_21'] = x__apply_session_target_updates__mutmut_21 # type: ignore # mutmut generated
mutants_x__apply_session_target_updates__mutmut['x__apply_session_target_updates__mutmut_22'] = x__apply_session_target_updates__mutmut_22 # type: ignore # mutmut generated
mutants_x__insert_campaign_entities__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__insert_campaign_entities__mutmut)
def _insert_campaign_entities(
    conn: sqlite3.Connection,
    session_id: str,
    selected_ids: list[str],
) -> None:
    seen: set[str] = set()
    position = 0
    for entity_id in selected_ids:
        if entity_id in seen:
            continue
        seen.add(entity_id)
        exists = conn.execute("SELECT 1 FROM world_entities WHERE id = ?", (entity_id,)).fetchone()
        if exists is None:
            raise KeyError(entity_id)
        conn.execute(
            "INSERT INTO session_campaign_entities "
            "(session_id, entity_id, position) VALUES (?, ?, ?)",
            (session_id, entity_id, position),
        )
        position += 1


def x__insert_campaign_entities__mutmut_orig(
    conn: sqlite3.Connection,
    session_id: str,
    selected_ids: list[str],
) -> None:
    seen: set[str] = set()
    position = 0
    for entity_id in selected_ids:
        if entity_id in seen:
            continue
        seen.add(entity_id)
        exists = conn.execute("SELECT 1 FROM world_entities WHERE id = ?", (entity_id,)).fetchone()
        if exists is None:
            raise KeyError(entity_id)
        conn.execute(
            "INSERT INTO session_campaign_entities "
            "(session_id, entity_id, position) VALUES (?, ?, ?)",
            (session_id, entity_id, position),
        )
        position += 1


def x__insert_campaign_entities__mutmut_1(
    conn: sqlite3.Connection,
    session_id: str,
    selected_ids: list[str],
) -> None:
    seen: set[str] = None
    position = 0
    for entity_id in selected_ids:
        if entity_id in seen:
            continue
        seen.add(entity_id)
        exists = conn.execute("SELECT 1 FROM world_entities WHERE id = ?", (entity_id,)).fetchone()
        if exists is None:
            raise KeyError(entity_id)
        conn.execute(
            "INSERT INTO session_campaign_entities "
            "(session_id, entity_id, position) VALUES (?, ?, ?)",
            (session_id, entity_id, position),
        )
        position += 1


def x__insert_campaign_entities__mutmut_2(
    conn: sqlite3.Connection,
    session_id: str,
    selected_ids: list[str],
) -> None:
    seen: set[str] = set()
    position = None
    for entity_id in selected_ids:
        if entity_id in seen:
            continue
        seen.add(entity_id)
        exists = conn.execute("SELECT 1 FROM world_entities WHERE id = ?", (entity_id,)).fetchone()
        if exists is None:
            raise KeyError(entity_id)
        conn.execute(
            "INSERT INTO session_campaign_entities "
            "(session_id, entity_id, position) VALUES (?, ?, ?)",
            (session_id, entity_id, position),
        )
        position += 1


def x__insert_campaign_entities__mutmut_3(
    conn: sqlite3.Connection,
    session_id: str,
    selected_ids: list[str],
) -> None:
    seen: set[str] = set()
    position = 1
    for entity_id in selected_ids:
        if entity_id in seen:
            continue
        seen.add(entity_id)
        exists = conn.execute("SELECT 1 FROM world_entities WHERE id = ?", (entity_id,)).fetchone()
        if exists is None:
            raise KeyError(entity_id)
        conn.execute(
            "INSERT INTO session_campaign_entities "
            "(session_id, entity_id, position) VALUES (?, ?, ?)",
            (session_id, entity_id, position),
        )
        position += 1


def x__insert_campaign_entities__mutmut_4(
    conn: sqlite3.Connection,
    session_id: str,
    selected_ids: list[str],
) -> None:
    seen: set[str] = set()
    position = 0
    for entity_id in selected_ids:
        if entity_id not in seen:
            continue
        seen.add(entity_id)
        exists = conn.execute("SELECT 1 FROM world_entities WHERE id = ?", (entity_id,)).fetchone()
        if exists is None:
            raise KeyError(entity_id)
        conn.execute(
            "INSERT INTO session_campaign_entities "
            "(session_id, entity_id, position) VALUES (?, ?, ?)",
            (session_id, entity_id, position),
        )
        position += 1


def x__insert_campaign_entities__mutmut_5(
    conn: sqlite3.Connection,
    session_id: str,
    selected_ids: list[str],
) -> None:
    seen: set[str] = set()
    position = 0
    for entity_id in selected_ids:
        if entity_id in seen:
            break
        seen.add(entity_id)
        exists = conn.execute("SELECT 1 FROM world_entities WHERE id = ?", (entity_id,)).fetchone()
        if exists is None:
            raise KeyError(entity_id)
        conn.execute(
            "INSERT INTO session_campaign_entities "
            "(session_id, entity_id, position) VALUES (?, ?, ?)",
            (session_id, entity_id, position),
        )
        position += 1


def x__insert_campaign_entities__mutmut_6(
    conn: sqlite3.Connection,
    session_id: str,
    selected_ids: list[str],
) -> None:
    seen: set[str] = set()
    position = 0
    for entity_id in selected_ids:
        if entity_id in seen:
            continue
        seen.add(None)
        exists = conn.execute("SELECT 1 FROM world_entities WHERE id = ?", (entity_id,)).fetchone()
        if exists is None:
            raise KeyError(entity_id)
        conn.execute(
            "INSERT INTO session_campaign_entities "
            "(session_id, entity_id, position) VALUES (?, ?, ?)",
            (session_id, entity_id, position),
        )
        position += 1


def x__insert_campaign_entities__mutmut_7(
    conn: sqlite3.Connection,
    session_id: str,
    selected_ids: list[str],
) -> None:
    seen: set[str] = set()
    position = 0
    for entity_id in selected_ids:
        if entity_id in seen:
            continue
        seen.add(entity_id)
        exists = None
        if exists is None:
            raise KeyError(entity_id)
        conn.execute(
            "INSERT INTO session_campaign_entities "
            "(session_id, entity_id, position) VALUES (?, ?, ?)",
            (session_id, entity_id, position),
        )
        position += 1


def x__insert_campaign_entities__mutmut_8(
    conn: sqlite3.Connection,
    session_id: str,
    selected_ids: list[str],
) -> None:
    seen: set[str] = set()
    position = 0
    for entity_id in selected_ids:
        if entity_id in seen:
            continue
        seen.add(entity_id)
        exists = conn.execute(None, (entity_id,)).fetchone()
        if exists is None:
            raise KeyError(entity_id)
        conn.execute(
            "INSERT INTO session_campaign_entities "
            "(session_id, entity_id, position) VALUES (?, ?, ?)",
            (session_id, entity_id, position),
        )
        position += 1


def x__insert_campaign_entities__mutmut_9(
    conn: sqlite3.Connection,
    session_id: str,
    selected_ids: list[str],
) -> None:
    seen: set[str] = set()
    position = 0
    for entity_id in selected_ids:
        if entity_id in seen:
            continue
        seen.add(entity_id)
        exists = conn.execute("SELECT 1 FROM world_entities WHERE id = ?", None).fetchone()
        if exists is None:
            raise KeyError(entity_id)
        conn.execute(
            "INSERT INTO session_campaign_entities "
            "(session_id, entity_id, position) VALUES (?, ?, ?)",
            (session_id, entity_id, position),
        )
        position += 1


def x__insert_campaign_entities__mutmut_10(
    conn: sqlite3.Connection,
    session_id: str,
    selected_ids: list[str],
) -> None:
    seen: set[str] = set()
    position = 0
    for entity_id in selected_ids:
        if entity_id in seen:
            continue
        seen.add(entity_id)
        exists = conn.execute((entity_id,)).fetchone()
        if exists is None:
            raise KeyError(entity_id)
        conn.execute(
            "INSERT INTO session_campaign_entities "
            "(session_id, entity_id, position) VALUES (?, ?, ?)",
            (session_id, entity_id, position),
        )
        position += 1


def x__insert_campaign_entities__mutmut_11(
    conn: sqlite3.Connection,
    session_id: str,
    selected_ids: list[str],
) -> None:
    seen: set[str] = set()
    position = 0
    for entity_id in selected_ids:
        if entity_id in seen:
            continue
        seen.add(entity_id)
        exists = conn.execute("SELECT 1 FROM world_entities WHERE id = ?", ).fetchone()
        if exists is None:
            raise KeyError(entity_id)
        conn.execute(
            "INSERT INTO session_campaign_entities "
            "(session_id, entity_id, position) VALUES (?, ?, ?)",
            (session_id, entity_id, position),
        )
        position += 1


def x__insert_campaign_entities__mutmut_12(
    conn: sqlite3.Connection,
    session_id: str,
    selected_ids: list[str],
) -> None:
    seen: set[str] = set()
    position = 0
    for entity_id in selected_ids:
        if entity_id in seen:
            continue
        seen.add(entity_id)
        exists = conn.execute("XXSELECT 1 FROM world_entities WHERE id = ?XX", (entity_id,)).fetchone()
        if exists is None:
            raise KeyError(entity_id)
        conn.execute(
            "INSERT INTO session_campaign_entities "
            "(session_id, entity_id, position) VALUES (?, ?, ?)",
            (session_id, entity_id, position),
        )
        position += 1


def x__insert_campaign_entities__mutmut_13(
    conn: sqlite3.Connection,
    session_id: str,
    selected_ids: list[str],
) -> None:
    seen: set[str] = set()
    position = 0
    for entity_id in selected_ids:
        if entity_id in seen:
            continue
        seen.add(entity_id)
        exists = conn.execute("select 1 from world_entities where id = ?", (entity_id,)).fetchone()
        if exists is None:
            raise KeyError(entity_id)
        conn.execute(
            "INSERT INTO session_campaign_entities "
            "(session_id, entity_id, position) VALUES (?, ?, ?)",
            (session_id, entity_id, position),
        )
        position += 1


def x__insert_campaign_entities__mutmut_14(
    conn: sqlite3.Connection,
    session_id: str,
    selected_ids: list[str],
) -> None:
    seen: set[str] = set()
    position = 0
    for entity_id in selected_ids:
        if entity_id in seen:
            continue
        seen.add(entity_id)
        exists = conn.execute("SELECT 1 FROM WORLD_ENTITIES WHERE ID = ?", (entity_id,)).fetchone()
        if exists is None:
            raise KeyError(entity_id)
        conn.execute(
            "INSERT INTO session_campaign_entities "
            "(session_id, entity_id, position) VALUES (?, ?, ?)",
            (session_id, entity_id, position),
        )
        position += 1


def x__insert_campaign_entities__mutmut_15(
    conn: sqlite3.Connection,
    session_id: str,
    selected_ids: list[str],
) -> None:
    seen: set[str] = set()
    position = 0
    for entity_id in selected_ids:
        if entity_id in seen:
            continue
        seen.add(entity_id)
        exists = conn.execute("SELECT 1 FROM world_entities WHERE id = ?", (entity_id,)).fetchone()
        if exists is not None:
            raise KeyError(entity_id)
        conn.execute(
            "INSERT INTO session_campaign_entities "
            "(session_id, entity_id, position) VALUES (?, ?, ?)",
            (session_id, entity_id, position),
        )
        position += 1


def x__insert_campaign_entities__mutmut_16(
    conn: sqlite3.Connection,
    session_id: str,
    selected_ids: list[str],
) -> None:
    seen: set[str] = set()
    position = 0
    for entity_id in selected_ids:
        if entity_id in seen:
            continue
        seen.add(entity_id)
        exists = conn.execute("SELECT 1 FROM world_entities WHERE id = ?", (entity_id,)).fetchone()
        if exists is None:
            raise KeyError(None)
        conn.execute(
            "INSERT INTO session_campaign_entities "
            "(session_id, entity_id, position) VALUES (?, ?, ?)",
            (session_id, entity_id, position),
        )
        position += 1


def x__insert_campaign_entities__mutmut_17(
    conn: sqlite3.Connection,
    session_id: str,
    selected_ids: list[str],
) -> None:
    seen: set[str] = set()
    position = 0
    for entity_id in selected_ids:
        if entity_id in seen:
            continue
        seen.add(entity_id)
        exists = conn.execute("SELECT 1 FROM world_entities WHERE id = ?", (entity_id,)).fetchone()
        if exists is None:
            raise KeyError(entity_id)
        conn.execute(
            None,
            (session_id, entity_id, position),
        )
        position += 1


def x__insert_campaign_entities__mutmut_18(
    conn: sqlite3.Connection,
    session_id: str,
    selected_ids: list[str],
) -> None:
    seen: set[str] = set()
    position = 0
    for entity_id in selected_ids:
        if entity_id in seen:
            continue
        seen.add(entity_id)
        exists = conn.execute("SELECT 1 FROM world_entities WHERE id = ?", (entity_id,)).fetchone()
        if exists is None:
            raise KeyError(entity_id)
        conn.execute(
            "INSERT INTO session_campaign_entities "
            "(session_id, entity_id, position) VALUES (?, ?, ?)",
            None,
        )
        position += 1


def x__insert_campaign_entities__mutmut_19(
    conn: sqlite3.Connection,
    session_id: str,
    selected_ids: list[str],
) -> None:
    seen: set[str] = set()
    position = 0
    for entity_id in selected_ids:
        if entity_id in seen:
            continue
        seen.add(entity_id)
        exists = conn.execute("SELECT 1 FROM world_entities WHERE id = ?", (entity_id,)).fetchone()
        if exists is None:
            raise KeyError(entity_id)
        conn.execute(
            (session_id, entity_id, position),
        )
        position += 1


def x__insert_campaign_entities__mutmut_20(
    conn: sqlite3.Connection,
    session_id: str,
    selected_ids: list[str],
) -> None:
    seen: set[str] = set()
    position = 0
    for entity_id in selected_ids:
        if entity_id in seen:
            continue
        seen.add(entity_id)
        exists = conn.execute("SELECT 1 FROM world_entities WHERE id = ?", (entity_id,)).fetchone()
        if exists is None:
            raise KeyError(entity_id)
        conn.execute(
            "INSERT INTO session_campaign_entities "
            "(session_id, entity_id, position) VALUES (?, ?, ?)",
            )
        position += 1


def x__insert_campaign_entities__mutmut_21(
    conn: sqlite3.Connection,
    session_id: str,
    selected_ids: list[str],
) -> None:
    seen: set[str] = set()
    position = 0
    for entity_id in selected_ids:
        if entity_id in seen:
            continue
        seen.add(entity_id)
        exists = conn.execute("SELECT 1 FROM world_entities WHERE id = ?", (entity_id,)).fetchone()
        if exists is None:
            raise KeyError(entity_id)
        conn.execute(
            "XXINSERT INTO session_campaign_entities XX"
            "(session_id, entity_id, position) VALUES (?, ?, ?)",
            (session_id, entity_id, position),
        )
        position += 1


def x__insert_campaign_entities__mutmut_22(
    conn: sqlite3.Connection,
    session_id: str,
    selected_ids: list[str],
) -> None:
    seen: set[str] = set()
    position = 0
    for entity_id in selected_ids:
        if entity_id in seen:
            continue
        seen.add(entity_id)
        exists = conn.execute("SELECT 1 FROM world_entities WHERE id = ?", (entity_id,)).fetchone()
        if exists is None:
            raise KeyError(entity_id)
        conn.execute(
            "insert into session_campaign_entities "
            "(session_id, entity_id, position) VALUES (?, ?, ?)",
            (session_id, entity_id, position),
        )
        position += 1


def x__insert_campaign_entities__mutmut_23(
    conn: sqlite3.Connection,
    session_id: str,
    selected_ids: list[str],
) -> None:
    seen: set[str] = set()
    position = 0
    for entity_id in selected_ids:
        if entity_id in seen:
            continue
        seen.add(entity_id)
        exists = conn.execute("SELECT 1 FROM world_entities WHERE id = ?", (entity_id,)).fetchone()
        if exists is None:
            raise KeyError(entity_id)
        conn.execute(
            "INSERT INTO SESSION_CAMPAIGN_ENTITIES "
            "(session_id, entity_id, position) VALUES (?, ?, ?)",
            (session_id, entity_id, position),
        )
        position += 1


def x__insert_campaign_entities__mutmut_24(
    conn: sqlite3.Connection,
    session_id: str,
    selected_ids: list[str],
) -> None:
    seen: set[str] = set()
    position = 0
    for entity_id in selected_ids:
        if entity_id in seen:
            continue
        seen.add(entity_id)
        exists = conn.execute("SELECT 1 FROM world_entities WHERE id = ?", (entity_id,)).fetchone()
        if exists is None:
            raise KeyError(entity_id)
        conn.execute(
            "INSERT INTO session_campaign_entities "
            "XX(session_id, entity_id, position) VALUES (?, ?, ?)XX",
            (session_id, entity_id, position),
        )
        position += 1


def x__insert_campaign_entities__mutmut_25(
    conn: sqlite3.Connection,
    session_id: str,
    selected_ids: list[str],
) -> None:
    seen: set[str] = set()
    position = 0
    for entity_id in selected_ids:
        if entity_id in seen:
            continue
        seen.add(entity_id)
        exists = conn.execute("SELECT 1 FROM world_entities WHERE id = ?", (entity_id,)).fetchone()
        if exists is None:
            raise KeyError(entity_id)
        conn.execute(
            "INSERT INTO session_campaign_entities "
            "(session_id, entity_id, position) values (?, ?, ?)",
            (session_id, entity_id, position),
        )
        position += 1


def x__insert_campaign_entities__mutmut_26(
    conn: sqlite3.Connection,
    session_id: str,
    selected_ids: list[str],
) -> None:
    seen: set[str] = set()
    position = 0
    for entity_id in selected_ids:
        if entity_id in seen:
            continue
        seen.add(entity_id)
        exists = conn.execute("SELECT 1 FROM world_entities WHERE id = ?", (entity_id,)).fetchone()
        if exists is None:
            raise KeyError(entity_id)
        conn.execute(
            "INSERT INTO session_campaign_entities "
            "(SESSION_ID, ENTITY_ID, POSITION) VALUES (?, ?, ?)",
            (session_id, entity_id, position),
        )
        position += 1


def x__insert_campaign_entities__mutmut_27(
    conn: sqlite3.Connection,
    session_id: str,
    selected_ids: list[str],
) -> None:
    seen: set[str] = set()
    position = 0
    for entity_id in selected_ids:
        if entity_id in seen:
            continue
        seen.add(entity_id)
        exists = conn.execute("SELECT 1 FROM world_entities WHERE id = ?", (entity_id,)).fetchone()
        if exists is None:
            raise KeyError(entity_id)
        conn.execute(
            "INSERT INTO session_campaign_entities "
            "(session_id, entity_id, position) VALUES (?, ?, ?)",
            (session_id, entity_id, position),
        )
        position = 1


def x__insert_campaign_entities__mutmut_28(
    conn: sqlite3.Connection,
    session_id: str,
    selected_ids: list[str],
) -> None:
    seen: set[str] = set()
    position = 0
    for entity_id in selected_ids:
        if entity_id in seen:
            continue
        seen.add(entity_id)
        exists = conn.execute("SELECT 1 FROM world_entities WHERE id = ?", (entity_id,)).fetchone()
        if exists is None:
            raise KeyError(entity_id)
        conn.execute(
            "INSERT INTO session_campaign_entities "
            "(session_id, entity_id, position) VALUES (?, ?, ?)",
            (session_id, entity_id, position),
        )
        position -= 1


def x__insert_campaign_entities__mutmut_29(
    conn: sqlite3.Connection,
    session_id: str,
    selected_ids: list[str],
) -> None:
    seen: set[str] = set()
    position = 0
    for entity_id in selected_ids:
        if entity_id in seen:
            continue
        seen.add(entity_id)
        exists = conn.execute("SELECT 1 FROM world_entities WHERE id = ?", (entity_id,)).fetchone()
        if exists is None:
            raise KeyError(entity_id)
        conn.execute(
            "INSERT INTO session_campaign_entities "
            "(session_id, entity_id, position) VALUES (?, ?, ?)",
            (session_id, entity_id, position),
        )
        position += 2

mutants_x__insert_campaign_entities__mutmut['_mutmut_orig'] = x__insert_campaign_entities__mutmut_orig # type: ignore # mutmut generated
mutants_x__insert_campaign_entities__mutmut['x__insert_campaign_entities__mutmut_1'] = x__insert_campaign_entities__mutmut_1 # type: ignore # mutmut generated
mutants_x__insert_campaign_entities__mutmut['x__insert_campaign_entities__mutmut_2'] = x__insert_campaign_entities__mutmut_2 # type: ignore # mutmut generated
mutants_x__insert_campaign_entities__mutmut['x__insert_campaign_entities__mutmut_3'] = x__insert_campaign_entities__mutmut_3 # type: ignore # mutmut generated
mutants_x__insert_campaign_entities__mutmut['x__insert_campaign_entities__mutmut_4'] = x__insert_campaign_entities__mutmut_4 # type: ignore # mutmut generated
mutants_x__insert_campaign_entities__mutmut['x__insert_campaign_entities__mutmut_5'] = x__insert_campaign_entities__mutmut_5 # type: ignore # mutmut generated
mutants_x__insert_campaign_entities__mutmut['x__insert_campaign_entities__mutmut_6'] = x__insert_campaign_entities__mutmut_6 # type: ignore # mutmut generated
mutants_x__insert_campaign_entities__mutmut['x__insert_campaign_entities__mutmut_7'] = x__insert_campaign_entities__mutmut_7 # type: ignore # mutmut generated
mutants_x__insert_campaign_entities__mutmut['x__insert_campaign_entities__mutmut_8'] = x__insert_campaign_entities__mutmut_8 # type: ignore # mutmut generated
mutants_x__insert_campaign_entities__mutmut['x__insert_campaign_entities__mutmut_9'] = x__insert_campaign_entities__mutmut_9 # type: ignore # mutmut generated
mutants_x__insert_campaign_entities__mutmut['x__insert_campaign_entities__mutmut_10'] = x__insert_campaign_entities__mutmut_10 # type: ignore # mutmut generated
mutants_x__insert_campaign_entities__mutmut['x__insert_campaign_entities__mutmut_11'] = x__insert_campaign_entities__mutmut_11 # type: ignore # mutmut generated
mutants_x__insert_campaign_entities__mutmut['x__insert_campaign_entities__mutmut_12'] = x__insert_campaign_entities__mutmut_12 # type: ignore # mutmut generated
mutants_x__insert_campaign_entities__mutmut['x__insert_campaign_entities__mutmut_13'] = x__insert_campaign_entities__mutmut_13 # type: ignore # mutmut generated
mutants_x__insert_campaign_entities__mutmut['x__insert_campaign_entities__mutmut_14'] = x__insert_campaign_entities__mutmut_14 # type: ignore # mutmut generated
mutants_x__insert_campaign_entities__mutmut['x__insert_campaign_entities__mutmut_15'] = x__insert_campaign_entities__mutmut_15 # type: ignore # mutmut generated
mutants_x__insert_campaign_entities__mutmut['x__insert_campaign_entities__mutmut_16'] = x__insert_campaign_entities__mutmut_16 # type: ignore # mutmut generated
mutants_x__insert_campaign_entities__mutmut['x__insert_campaign_entities__mutmut_17'] = x__insert_campaign_entities__mutmut_17 # type: ignore # mutmut generated
mutants_x__insert_campaign_entities__mutmut['x__insert_campaign_entities__mutmut_18'] = x__insert_campaign_entities__mutmut_18 # type: ignore # mutmut generated
mutants_x__insert_campaign_entities__mutmut['x__insert_campaign_entities__mutmut_19'] = x__insert_campaign_entities__mutmut_19 # type: ignore # mutmut generated
mutants_x__insert_campaign_entities__mutmut['x__insert_campaign_entities__mutmut_20'] = x__insert_campaign_entities__mutmut_20 # type: ignore # mutmut generated
mutants_x__insert_campaign_entities__mutmut['x__insert_campaign_entities__mutmut_21'] = x__insert_campaign_entities__mutmut_21 # type: ignore # mutmut generated
mutants_x__insert_campaign_entities__mutmut['x__insert_campaign_entities__mutmut_22'] = x__insert_campaign_entities__mutmut_22 # type: ignore # mutmut generated
mutants_x__insert_campaign_entities__mutmut['x__insert_campaign_entities__mutmut_23'] = x__insert_campaign_entities__mutmut_23 # type: ignore # mutmut generated
mutants_x__insert_campaign_entities__mutmut['x__insert_campaign_entities__mutmut_24'] = x__insert_campaign_entities__mutmut_24 # type: ignore # mutmut generated
mutants_x__insert_campaign_entities__mutmut['x__insert_campaign_entities__mutmut_25'] = x__insert_campaign_entities__mutmut_25 # type: ignore # mutmut generated
mutants_x__insert_campaign_entities__mutmut['x__insert_campaign_entities__mutmut_26'] = x__insert_campaign_entities__mutmut_26 # type: ignore # mutmut generated
mutants_x__insert_campaign_entities__mutmut['x__insert_campaign_entities__mutmut_27'] = x__insert_campaign_entities__mutmut_27 # type: ignore # mutmut generated
mutants_x__insert_campaign_entities__mutmut['x__insert_campaign_entities__mutmut_28'] = x__insert_campaign_entities__mutmut_28 # type: ignore # mutmut generated
mutants_x__insert_campaign_entities__mutmut['x__insert_campaign_entities__mutmut_29'] = x__insert_campaign_entities__mutmut_29 # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁ__init____mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_session__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_encounter__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁsave_encounter__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_character__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁsave_mutation_result__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁlist_mutation_audit__mutmut: MutantDict = {}  # type: ignore # mutmut generated


class SqliteSessionRepo:
    """SQLite-backed repository for sessions, campaign setup, state, and audits."""

    @_mutmut_mutated(mutants_xǁSqliteSessionRepoǁ__init____mutmut)
    def __init__(self, db: SqliteDatabase) -> None:
        self._db = db

    def xǁSqliteSessionRepoǁ__init____mutmut_orig(self, db: SqliteDatabase) -> None:
        self._db = db

    def xǁSqliteSessionRepoǁ__init____mutmut_1(self, db: SqliteDatabase) -> None:
        self._db = None

    @_mutmut_mutated(mutants_xǁSqliteSessionRepoǁget_session__mutmut)
    def get_session(self, session_id: str) -> list[dict[str, Any]] | None:
        with self._db.read() as conn:
            exists = conn.execute("SELECT 1 FROM sessions WHERE id = ?", (session_id,)).fetchone()
            if exists is None:
                return None
            rows = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? ORDER BY seq",
                (session_id,),
            ).fetchall()
            return [message_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁget_session__mutmut_orig(self, session_id: str) -> list[dict[str, Any]] | None:
        with self._db.read() as conn:
            exists = conn.execute("SELECT 1 FROM sessions WHERE id = ?", (session_id,)).fetchone()
            if exists is None:
                return None
            rows = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? ORDER BY seq",
                (session_id,),
            ).fetchall()
            return [message_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁget_session__mutmut_1(self, session_id: str) -> list[dict[str, Any]] | None:
        with self._db.read() as conn:
            exists = None
            if exists is None:
                return None
            rows = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? ORDER BY seq",
                (session_id,),
            ).fetchall()
            return [message_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁget_session__mutmut_2(self, session_id: str) -> list[dict[str, Any]] | None:
        with self._db.read() as conn:
            exists = conn.execute(None, (session_id,)).fetchone()
            if exists is None:
                return None
            rows = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? ORDER BY seq",
                (session_id,),
            ).fetchall()
            return [message_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁget_session__mutmut_3(self, session_id: str) -> list[dict[str, Any]] | None:
        with self._db.read() as conn:
            exists = conn.execute("SELECT 1 FROM sessions WHERE id = ?", None).fetchone()
            if exists is None:
                return None
            rows = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? ORDER BY seq",
                (session_id,),
            ).fetchall()
            return [message_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁget_session__mutmut_4(self, session_id: str) -> list[dict[str, Any]] | None:
        with self._db.read() as conn:
            exists = conn.execute((session_id,)).fetchone()
            if exists is None:
                return None
            rows = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? ORDER BY seq",
                (session_id,),
            ).fetchall()
            return [message_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁget_session__mutmut_5(self, session_id: str) -> list[dict[str, Any]] | None:
        with self._db.read() as conn:
            exists = conn.execute("SELECT 1 FROM sessions WHERE id = ?", ).fetchone()
            if exists is None:
                return None
            rows = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? ORDER BY seq",
                (session_id,),
            ).fetchall()
            return [message_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁget_session__mutmut_6(self, session_id: str) -> list[dict[str, Any]] | None:
        with self._db.read() as conn:
            exists = conn.execute("XXSELECT 1 FROM sessions WHERE id = ?XX", (session_id,)).fetchone()
            if exists is None:
                return None
            rows = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? ORDER BY seq",
                (session_id,),
            ).fetchall()
            return [message_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁget_session__mutmut_7(self, session_id: str) -> list[dict[str, Any]] | None:
        with self._db.read() as conn:
            exists = conn.execute("select 1 from sessions where id = ?", (session_id,)).fetchone()
            if exists is None:
                return None
            rows = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? ORDER BY seq",
                (session_id,),
            ).fetchall()
            return [message_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁget_session__mutmut_8(self, session_id: str) -> list[dict[str, Any]] | None:
        with self._db.read() as conn:
            exists = conn.execute("SELECT 1 FROM SESSIONS WHERE ID = ?", (session_id,)).fetchone()
            if exists is None:
                return None
            rows = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? ORDER BY seq",
                (session_id,),
            ).fetchall()
            return [message_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁget_session__mutmut_9(self, session_id: str) -> list[dict[str, Any]] | None:
        with self._db.read() as conn:
            exists = conn.execute("SELECT 1 FROM sessions WHERE id = ?", (session_id,)).fetchone()
            if exists is not None:
                return None
            rows = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? ORDER BY seq",
                (session_id,),
            ).fetchall()
            return [message_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁget_session__mutmut_10(self, session_id: str) -> list[dict[str, Any]] | None:
        with self._db.read() as conn:
            exists = conn.execute("SELECT 1 FROM sessions WHERE id = ?", (session_id,)).fetchone()
            if exists is None:
                return None
            rows = None
            return [message_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁget_session__mutmut_11(self, session_id: str) -> list[dict[str, Any]] | None:
        with self._db.read() as conn:
            exists = conn.execute("SELECT 1 FROM sessions WHERE id = ?", (session_id,)).fetchone()
            if exists is None:
                return None
            rows = conn.execute(
                None,
                (session_id,),
            ).fetchall()
            return [message_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁget_session__mutmut_12(self, session_id: str) -> list[dict[str, Any]] | None:
        with self._db.read() as conn:
            exists = conn.execute("SELECT 1 FROM sessions WHERE id = ?", (session_id,)).fetchone()
            if exists is None:
                return None
            rows = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? ORDER BY seq",
                None,
            ).fetchall()
            return [message_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁget_session__mutmut_13(self, session_id: str) -> list[dict[str, Any]] | None:
        with self._db.read() as conn:
            exists = conn.execute("SELECT 1 FROM sessions WHERE id = ?", (session_id,)).fetchone()
            if exists is None:
                return None
            rows = conn.execute(
                (session_id,),
            ).fetchall()
            return [message_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁget_session__mutmut_14(self, session_id: str) -> list[dict[str, Any]] | None:
        with self._db.read() as conn:
            exists = conn.execute("SELECT 1 FROM sessions WHERE id = ?", (session_id,)).fetchone()
            if exists is None:
                return None
            rows = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? ORDER BY seq",
                ).fetchall()
            return [message_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁget_session__mutmut_15(self, session_id: str) -> list[dict[str, Any]] | None:
        with self._db.read() as conn:
            exists = conn.execute("SELECT 1 FROM sessions WHERE id = ?", (session_id,)).fetchone()
            if exists is None:
                return None
            rows = conn.execute(
                "XXSELECT * FROM messages WHERE session_id = ? ORDER BY seqXX",
                (session_id,),
            ).fetchall()
            return [message_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁget_session__mutmut_16(self, session_id: str) -> list[dict[str, Any]] | None:
        with self._db.read() as conn:
            exists = conn.execute("SELECT 1 FROM sessions WHERE id = ?", (session_id,)).fetchone()
            if exists is None:
                return None
            rows = conn.execute(
                "select * from messages where session_id = ? order by seq",
                (session_id,),
            ).fetchall()
            return [message_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁget_session__mutmut_17(self, session_id: str) -> list[dict[str, Any]] | None:
        with self._db.read() as conn:
            exists = conn.execute("SELECT 1 FROM sessions WHERE id = ?", (session_id,)).fetchone()
            if exists is None:
                return None
            rows = conn.execute(
                "SELECT * FROM MESSAGES WHERE SESSION_ID = ? ORDER BY SEQ",
                (session_id,),
            ).fetchall()
            return [message_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁget_session__mutmut_18(self, session_id: str) -> list[dict[str, Any]] | None:
        with self._db.read() as conn:
            exists = conn.execute("SELECT 1 FROM sessions WHERE id = ?", (session_id,)).fetchone()
            if exists is None:
                return None
            rows = conn.execute(
                "SELECT * FROM messages WHERE session_id = ? ORDER BY seq",
                (session_id,),
            ).fetchall()
            return [message_from_row(None) for row in rows]

    @_mutmut_mutated(mutants_xǁSqliteSessionRepoǁcreate_session__mutmut)
    def create_session(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else prepare_character(character)[1]
        prompt = None if campaign_setup is None else campaign_setup["prompt"]
        selected_ids = None if campaign_setup is None else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                "INSERT INTO sessions (id, created_at, character, campaign_prompt) "
                "VALUES (?, ?, ?, ?)",
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(conn, session_id, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_orig(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else prepare_character(character)[1]
        prompt = None if campaign_setup is None else campaign_setup["prompt"]
        selected_ids = None if campaign_setup is None else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                "INSERT INTO sessions (id, created_at, character, campaign_prompt) "
                "VALUES (?, ?, ?, ?)",
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(conn, session_id, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_1(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None
        prompt = None if campaign_setup is None else campaign_setup["prompt"]
        selected_ids = None if campaign_setup is None else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                "INSERT INTO sessions (id, created_at, character, campaign_prompt) "
                "VALUES (?, ?, ?, ?)",
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(conn, session_id, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_2(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if (character is None) and False else prepare_character(character)[1]
        prompt = None if campaign_setup is None else campaign_setup["prompt"]
        selected_ids = None if campaign_setup is None else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                "INSERT INTO sessions (id, created_at, character, campaign_prompt) "
                "VALUES (?, ?, ?, ?)",
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(conn, session_id, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_3(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if (character is None) or True else prepare_character(character)[1]
        prompt = None if campaign_setup is None else campaign_setup["prompt"]
        selected_ids = None if campaign_setup is None else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                "INSERT INTO sessions (id, created_at, character, campaign_prompt) "
                "VALUES (?, ?, ?, ?)",
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(conn, session_id, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_4(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is not None else prepare_character(character)[1]
        prompt = None if campaign_setup is None else campaign_setup["prompt"]
        selected_ids = None if campaign_setup is None else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                "INSERT INTO sessions (id, created_at, character, campaign_prompt) "
                "VALUES (?, ?, ?, ?)",
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(conn, session_id, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_5(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else prepare_character(None)[1]
        prompt = None if campaign_setup is None else campaign_setup["prompt"]
        selected_ids = None if campaign_setup is None else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                "INSERT INTO sessions (id, created_at, character, campaign_prompt) "
                "VALUES (?, ?, ?, ?)",
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(conn, session_id, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_6(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else prepare_character(character)[2]
        prompt = None if campaign_setup is None else campaign_setup["prompt"]
        selected_ids = None if campaign_setup is None else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                "INSERT INTO sessions (id, created_at, character, campaign_prompt) "
                "VALUES (?, ?, ?, ?)",
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(conn, session_id, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_7(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else prepare_character(character)[1]
        prompt = None
        selected_ids = None if campaign_setup is None else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                "INSERT INTO sessions (id, created_at, character, campaign_prompt) "
                "VALUES (?, ?, ?, ?)",
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(conn, session_id, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_8(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else prepare_character(character)[1]
        prompt = None if (campaign_setup is None) and False else campaign_setup["prompt"]
        selected_ids = None if campaign_setup is None else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                "INSERT INTO sessions (id, created_at, character, campaign_prompt) "
                "VALUES (?, ?, ?, ?)",
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(conn, session_id, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_9(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else prepare_character(character)[1]
        prompt = None if (campaign_setup is None) or True else campaign_setup["prompt"]
        selected_ids = None if campaign_setup is None else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                "INSERT INTO sessions (id, created_at, character, campaign_prompt) "
                "VALUES (?, ?, ?, ?)",
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(conn, session_id, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_10(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else prepare_character(character)[1]
        prompt = None if campaign_setup is not None else campaign_setup["prompt"]
        selected_ids = None if campaign_setup is None else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                "INSERT INTO sessions (id, created_at, character, campaign_prompt) "
                "VALUES (?, ?, ?, ?)",
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(conn, session_id, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_11(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else prepare_character(character)[1]
        prompt = None if campaign_setup is None else campaign_setup["XXpromptXX"]
        selected_ids = None if campaign_setup is None else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                "INSERT INTO sessions (id, created_at, character, campaign_prompt) "
                "VALUES (?, ?, ?, ?)",
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(conn, session_id, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_12(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else prepare_character(character)[1]
        prompt = None if campaign_setup is None else campaign_setup["PROMPT"]
        selected_ids = None if campaign_setup is None else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                "INSERT INTO sessions (id, created_at, character, campaign_prompt) "
                "VALUES (?, ?, ?, ?)",
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(conn, session_id, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_13(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else prepare_character(character)[1]
        prompt = None if campaign_setup is None else campaign_setup["prompt"]
        selected_ids = None
        with self._db.transaction() as conn:
            conn.execute(
                "INSERT INTO sessions (id, created_at, character, campaign_prompt) "
                "VALUES (?, ?, ?, ?)",
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(conn, session_id, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_14(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else prepare_character(character)[1]
        prompt = None if campaign_setup is None else campaign_setup["prompt"]
        selected_ids = None if (campaign_setup is None) and False else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                "INSERT INTO sessions (id, created_at, character, campaign_prompt) "
                "VALUES (?, ?, ?, ?)",
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(conn, session_id, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_15(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else prepare_character(character)[1]
        prompt = None if campaign_setup is None else campaign_setup["prompt"]
        selected_ids = None if (campaign_setup is None) or True else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                "INSERT INTO sessions (id, created_at, character, campaign_prompt) "
                "VALUES (?, ?, ?, ?)",
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(conn, session_id, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_16(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else prepare_character(character)[1]
        prompt = None if campaign_setup is None else campaign_setup["prompt"]
        selected_ids = None if campaign_setup is not None else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                "INSERT INTO sessions (id, created_at, character, campaign_prompt) "
                "VALUES (?, ?, ?, ?)",
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(conn, session_id, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_17(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else prepare_character(character)[1]
        prompt = None if campaign_setup is None else campaign_setup["prompt"]
        selected_ids = None if campaign_setup is None else campaign_setup["XXselected_entity_idsXX"]
        with self._db.transaction() as conn:
            conn.execute(
                "INSERT INTO sessions (id, created_at, character, campaign_prompt) "
                "VALUES (?, ?, ?, ?)",
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(conn, session_id, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_18(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else prepare_character(character)[1]
        prompt = None if campaign_setup is None else campaign_setup["prompt"]
        selected_ids = None if campaign_setup is None else campaign_setup["SELECTED_ENTITY_IDS"]
        with self._db.transaction() as conn:
            conn.execute(
                "INSERT INTO sessions (id, created_at, character, campaign_prompt) "
                "VALUES (?, ?, ?, ?)",
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(conn, session_id, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_19(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else prepare_character(character)[1]
        prompt = None if campaign_setup is None else campaign_setup["prompt"]
        selected_ids = None if campaign_setup is None else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                None,
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(conn, session_id, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_20(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else prepare_character(character)[1]
        prompt = None if campaign_setup is None else campaign_setup["prompt"]
        selected_ids = None if campaign_setup is None else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                "INSERT INTO sessions (id, created_at, character, campaign_prompt) "
                "VALUES (?, ?, ?, ?)",
                None,
            )
            if selected_ids is not None:
                _insert_campaign_entities(conn, session_id, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_21(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else prepare_character(character)[1]
        prompt = None if campaign_setup is None else campaign_setup["prompt"]
        selected_ids = None if campaign_setup is None else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(conn, session_id, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_22(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else prepare_character(character)[1]
        prompt = None if campaign_setup is None else campaign_setup["prompt"]
        selected_ids = None if campaign_setup is None else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                "INSERT INTO sessions (id, created_at, character, campaign_prompt) "
                "VALUES (?, ?, ?, ?)",
                )
            if selected_ids is not None:
                _insert_campaign_entities(conn, session_id, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_23(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else prepare_character(character)[1]
        prompt = None if campaign_setup is None else campaign_setup["prompt"]
        selected_ids = None if campaign_setup is None else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                "XXINSERT INTO sessions (id, created_at, character, campaign_prompt) XX"
                "VALUES (?, ?, ?, ?)",
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(conn, session_id, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_24(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else prepare_character(character)[1]
        prompt = None if campaign_setup is None else campaign_setup["prompt"]
        selected_ids = None if campaign_setup is None else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                "insert into sessions (id, created_at, character, campaign_prompt) "
                "VALUES (?, ?, ?, ?)",
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(conn, session_id, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_25(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else prepare_character(character)[1]
        prompt = None if campaign_setup is None else campaign_setup["prompt"]
        selected_ids = None if campaign_setup is None else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                "INSERT INTO SESSIONS (ID, CREATED_AT, CHARACTER, CAMPAIGN_PROMPT) "
                "VALUES (?, ?, ?, ?)",
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(conn, session_id, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_26(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else prepare_character(character)[1]
        prompt = None if campaign_setup is None else campaign_setup["prompt"]
        selected_ids = None if campaign_setup is None else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                "INSERT INTO sessions (id, created_at, character, campaign_prompt) "
                "XXVALUES (?, ?, ?, ?)XX",
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(conn, session_id, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_27(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else prepare_character(character)[1]
        prompt = None if campaign_setup is None else campaign_setup["prompt"]
        selected_ids = None if campaign_setup is None else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                "INSERT INTO sessions (id, created_at, character, campaign_prompt) "
                "values (?, ?, ?, ?)",
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(conn, session_id, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_28(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else prepare_character(character)[1]
        prompt = None if campaign_setup is None else campaign_setup["prompt"]
        selected_ids = None if campaign_setup is None else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                "INSERT INTO sessions (id, created_at, character, campaign_prompt) "
                "VALUES (?, ?, ?, ?)",
                (session_id, datetime.now(None).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(conn, session_id, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_29(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else prepare_character(character)[1]
        prompt = None if campaign_setup is None else campaign_setup["prompt"]
        selected_ids = None if campaign_setup is None else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                "INSERT INTO sessions (id, created_at, character, campaign_prompt) "
                "VALUES (?, ?, ?, ?)",
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is None:
                _insert_campaign_entities(conn, session_id, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_30(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else prepare_character(character)[1]
        prompt = None if campaign_setup is None else campaign_setup["prompt"]
        selected_ids = None if campaign_setup is None else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                "INSERT INTO sessions (id, created_at, character, campaign_prompt) "
                "VALUES (?, ?, ?, ?)",
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(None, session_id, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_31(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else prepare_character(character)[1]
        prompt = None if campaign_setup is None else campaign_setup["prompt"]
        selected_ids = None if campaign_setup is None else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                "INSERT INTO sessions (id, created_at, character, campaign_prompt) "
                "VALUES (?, ?, ?, ?)",
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(conn, None, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_32(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else prepare_character(character)[1]
        prompt = None if campaign_setup is None else campaign_setup["prompt"]
        selected_ids = None if campaign_setup is None else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                "INSERT INTO sessions (id, created_at, character, campaign_prompt) "
                "VALUES (?, ?, ?, ?)",
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(conn, session_id, None)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_33(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else prepare_character(character)[1]
        prompt = None if campaign_setup is None else campaign_setup["prompt"]
        selected_ids = None if campaign_setup is None else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                "INSERT INTO sessions (id, created_at, character, campaign_prompt) "
                "VALUES (?, ?, ?, ?)",
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(session_id, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_34(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else prepare_character(character)[1]
        prompt = None if campaign_setup is None else campaign_setup["prompt"]
        selected_ids = None if campaign_setup is None else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                "INSERT INTO sessions (id, created_at, character, campaign_prompt) "
                "VALUES (?, ?, ?, ?)",
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(conn, selected_ids)

    def xǁSqliteSessionRepoǁcreate_session__mutmut_35(
        self,
        session_id: str,
        character: dict[str, Any] | None = None,
        campaign_setup: dict[str, Any] | None = None,
    ) -> None:
        character_text = None if character is None else prepare_character(character)[1]
        prompt = None if campaign_setup is None else campaign_setup["prompt"]
        selected_ids = None if campaign_setup is None else campaign_setup["selected_entity_ids"]
        with self._db.transaction() as conn:
            conn.execute(
                "INSERT INTO sessions (id, created_at, character, campaign_prompt) "
                "VALUES (?, ?, ?, ?)",
                (session_id, datetime.now(UTC).isoformat(), character_text, prompt),
            )
            if selected_ids is not None:
                _insert_campaign_entities(conn, session_id, )

    @_mutmut_mutated(mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut)
    def get_campaign_setup(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT campaign_prompt FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["campaign_prompt"] is None:
                return None
            links = conn.execute(
                "SELECT entity_id FROM session_campaign_entities "
                "WHERE session_id = ? ORDER BY position",
                (session_id,),
            ).fetchall()
            return {
                "prompt": row["campaign_prompt"],
                "selected_entity_ids": [link["entity_id"] for link in links],
            }

    def xǁSqliteSessionRepoǁget_campaign_setup__mutmut_orig(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT campaign_prompt FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["campaign_prompt"] is None:
                return None
            links = conn.execute(
                "SELECT entity_id FROM session_campaign_entities "
                "WHERE session_id = ? ORDER BY position",
                (session_id,),
            ).fetchall()
            return {
                "prompt": row["campaign_prompt"],
                "selected_entity_ids": [link["entity_id"] for link in links],
            }

    def xǁSqliteSessionRepoǁget_campaign_setup__mutmut_1(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = None
            if row is None:
                raise KeyError(session_id)
            if row["campaign_prompt"] is None:
                return None
            links = conn.execute(
                "SELECT entity_id FROM session_campaign_entities "
                "WHERE session_id = ? ORDER BY position",
                (session_id,),
            ).fetchall()
            return {
                "prompt": row["campaign_prompt"],
                "selected_entity_ids": [link["entity_id"] for link in links],
            }

    def xǁSqliteSessionRepoǁget_campaign_setup__mutmut_2(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                None, (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["campaign_prompt"] is None:
                return None
            links = conn.execute(
                "SELECT entity_id FROM session_campaign_entities "
                "WHERE session_id = ? ORDER BY position",
                (session_id,),
            ).fetchall()
            return {
                "prompt": row["campaign_prompt"],
                "selected_entity_ids": [link["entity_id"] for link in links],
            }

    def xǁSqliteSessionRepoǁget_campaign_setup__mutmut_3(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT campaign_prompt FROM sessions WHERE id = ?", None
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["campaign_prompt"] is None:
                return None
            links = conn.execute(
                "SELECT entity_id FROM session_campaign_entities "
                "WHERE session_id = ? ORDER BY position",
                (session_id,),
            ).fetchall()
            return {
                "prompt": row["campaign_prompt"],
                "selected_entity_ids": [link["entity_id"] for link in links],
            }

    def xǁSqliteSessionRepoǁget_campaign_setup__mutmut_4(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["campaign_prompt"] is None:
                return None
            links = conn.execute(
                "SELECT entity_id FROM session_campaign_entities "
                "WHERE session_id = ? ORDER BY position",
                (session_id,),
            ).fetchall()
            return {
                "prompt": row["campaign_prompt"],
                "selected_entity_ids": [link["entity_id"] for link in links],
            }

    def xǁSqliteSessionRepoǁget_campaign_setup__mutmut_5(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT campaign_prompt FROM sessions WHERE id = ?", ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["campaign_prompt"] is None:
                return None
            links = conn.execute(
                "SELECT entity_id FROM session_campaign_entities "
                "WHERE session_id = ? ORDER BY position",
                (session_id,),
            ).fetchall()
            return {
                "prompt": row["campaign_prompt"],
                "selected_entity_ids": [link["entity_id"] for link in links],
            }

    def xǁSqliteSessionRepoǁget_campaign_setup__mutmut_6(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "XXSELECT campaign_prompt FROM sessions WHERE id = ?XX", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["campaign_prompt"] is None:
                return None
            links = conn.execute(
                "SELECT entity_id FROM session_campaign_entities "
                "WHERE session_id = ? ORDER BY position",
                (session_id,),
            ).fetchall()
            return {
                "prompt": row["campaign_prompt"],
                "selected_entity_ids": [link["entity_id"] for link in links],
            }

    def xǁSqliteSessionRepoǁget_campaign_setup__mutmut_7(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "select campaign_prompt from sessions where id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["campaign_prompt"] is None:
                return None
            links = conn.execute(
                "SELECT entity_id FROM session_campaign_entities "
                "WHERE session_id = ? ORDER BY position",
                (session_id,),
            ).fetchall()
            return {
                "prompt": row["campaign_prompt"],
                "selected_entity_ids": [link["entity_id"] for link in links],
            }

    def xǁSqliteSessionRepoǁget_campaign_setup__mutmut_8(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT CAMPAIGN_PROMPT FROM SESSIONS WHERE ID = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["campaign_prompt"] is None:
                return None
            links = conn.execute(
                "SELECT entity_id FROM session_campaign_entities "
                "WHERE session_id = ? ORDER BY position",
                (session_id,),
            ).fetchall()
            return {
                "prompt": row["campaign_prompt"],
                "selected_entity_ids": [link["entity_id"] for link in links],
            }

    def xǁSqliteSessionRepoǁget_campaign_setup__mutmut_9(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT campaign_prompt FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is not None:
                raise KeyError(session_id)
            if row["campaign_prompt"] is None:
                return None
            links = conn.execute(
                "SELECT entity_id FROM session_campaign_entities "
                "WHERE session_id = ? ORDER BY position",
                (session_id,),
            ).fetchall()
            return {
                "prompt": row["campaign_prompt"],
                "selected_entity_ids": [link["entity_id"] for link in links],
            }

    def xǁSqliteSessionRepoǁget_campaign_setup__mutmut_10(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT campaign_prompt FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(None)
            if row["campaign_prompt"] is None:
                return None
            links = conn.execute(
                "SELECT entity_id FROM session_campaign_entities "
                "WHERE session_id = ? ORDER BY position",
                (session_id,),
            ).fetchall()
            return {
                "prompt": row["campaign_prompt"],
                "selected_entity_ids": [link["entity_id"] for link in links],
            }

    def xǁSqliteSessionRepoǁget_campaign_setup__mutmut_11(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT campaign_prompt FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["XXcampaign_promptXX"] is None:
                return None
            links = conn.execute(
                "SELECT entity_id FROM session_campaign_entities "
                "WHERE session_id = ? ORDER BY position",
                (session_id,),
            ).fetchall()
            return {
                "prompt": row["campaign_prompt"],
                "selected_entity_ids": [link["entity_id"] for link in links],
            }

    def xǁSqliteSessionRepoǁget_campaign_setup__mutmut_12(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT campaign_prompt FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["CAMPAIGN_PROMPT"] is None:
                return None
            links = conn.execute(
                "SELECT entity_id FROM session_campaign_entities "
                "WHERE session_id = ? ORDER BY position",
                (session_id,),
            ).fetchall()
            return {
                "prompt": row["campaign_prompt"],
                "selected_entity_ids": [link["entity_id"] for link in links],
            }

    def xǁSqliteSessionRepoǁget_campaign_setup__mutmut_13(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT campaign_prompt FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["campaign_prompt"] is not None:
                return None
            links = conn.execute(
                "SELECT entity_id FROM session_campaign_entities "
                "WHERE session_id = ? ORDER BY position",
                (session_id,),
            ).fetchall()
            return {
                "prompt": row["campaign_prompt"],
                "selected_entity_ids": [link["entity_id"] for link in links],
            }

    def xǁSqliteSessionRepoǁget_campaign_setup__mutmut_14(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT campaign_prompt FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["campaign_prompt"] is None:
                return None
            links = None
            return {
                "prompt": row["campaign_prompt"],
                "selected_entity_ids": [link["entity_id"] for link in links],
            }

    def xǁSqliteSessionRepoǁget_campaign_setup__mutmut_15(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT campaign_prompt FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["campaign_prompt"] is None:
                return None
            links = conn.execute(
                None,
                (session_id,),
            ).fetchall()
            return {
                "prompt": row["campaign_prompt"],
                "selected_entity_ids": [link["entity_id"] for link in links],
            }

    def xǁSqliteSessionRepoǁget_campaign_setup__mutmut_16(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT campaign_prompt FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["campaign_prompt"] is None:
                return None
            links = conn.execute(
                "SELECT entity_id FROM session_campaign_entities "
                "WHERE session_id = ? ORDER BY position",
                None,
            ).fetchall()
            return {
                "prompt": row["campaign_prompt"],
                "selected_entity_ids": [link["entity_id"] for link in links],
            }

    def xǁSqliteSessionRepoǁget_campaign_setup__mutmut_17(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT campaign_prompt FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["campaign_prompt"] is None:
                return None
            links = conn.execute(
                (session_id,),
            ).fetchall()
            return {
                "prompt": row["campaign_prompt"],
                "selected_entity_ids": [link["entity_id"] for link in links],
            }

    def xǁSqliteSessionRepoǁget_campaign_setup__mutmut_18(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT campaign_prompt FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["campaign_prompt"] is None:
                return None
            links = conn.execute(
                "SELECT entity_id FROM session_campaign_entities "
                "WHERE session_id = ? ORDER BY position",
                ).fetchall()
            return {
                "prompt": row["campaign_prompt"],
                "selected_entity_ids": [link["entity_id"] for link in links],
            }

    def xǁSqliteSessionRepoǁget_campaign_setup__mutmut_19(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT campaign_prompt FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["campaign_prompt"] is None:
                return None
            links = conn.execute(
                "XXSELECT entity_id FROM session_campaign_entities XX"
                "WHERE session_id = ? ORDER BY position",
                (session_id,),
            ).fetchall()
            return {
                "prompt": row["campaign_prompt"],
                "selected_entity_ids": [link["entity_id"] for link in links],
            }

    def xǁSqliteSessionRepoǁget_campaign_setup__mutmut_20(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT campaign_prompt FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["campaign_prompt"] is None:
                return None
            links = conn.execute(
                "select entity_id from session_campaign_entities "
                "WHERE session_id = ? ORDER BY position",
                (session_id,),
            ).fetchall()
            return {
                "prompt": row["campaign_prompt"],
                "selected_entity_ids": [link["entity_id"] for link in links],
            }

    def xǁSqliteSessionRepoǁget_campaign_setup__mutmut_21(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT campaign_prompt FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["campaign_prompt"] is None:
                return None
            links = conn.execute(
                "SELECT ENTITY_ID FROM SESSION_CAMPAIGN_ENTITIES "
                "WHERE session_id = ? ORDER BY position",
                (session_id,),
            ).fetchall()
            return {
                "prompt": row["campaign_prompt"],
                "selected_entity_ids": [link["entity_id"] for link in links],
            }

    def xǁSqliteSessionRepoǁget_campaign_setup__mutmut_22(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT campaign_prompt FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["campaign_prompt"] is None:
                return None
            links = conn.execute(
                "SELECT entity_id FROM session_campaign_entities "
                "XXWHERE session_id = ? ORDER BY positionXX",
                (session_id,),
            ).fetchall()
            return {
                "prompt": row["campaign_prompt"],
                "selected_entity_ids": [link["entity_id"] for link in links],
            }

    def xǁSqliteSessionRepoǁget_campaign_setup__mutmut_23(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT campaign_prompt FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["campaign_prompt"] is None:
                return None
            links = conn.execute(
                "SELECT entity_id FROM session_campaign_entities "
                "where session_id = ? order by position",
                (session_id,),
            ).fetchall()
            return {
                "prompt": row["campaign_prompt"],
                "selected_entity_ids": [link["entity_id"] for link in links],
            }

    def xǁSqliteSessionRepoǁget_campaign_setup__mutmut_24(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT campaign_prompt FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["campaign_prompt"] is None:
                return None
            links = conn.execute(
                "SELECT entity_id FROM session_campaign_entities "
                "WHERE SESSION_ID = ? ORDER BY POSITION",
                (session_id,),
            ).fetchall()
            return {
                "prompt": row["campaign_prompt"],
                "selected_entity_ids": [link["entity_id"] for link in links],
            }

    def xǁSqliteSessionRepoǁget_campaign_setup__mutmut_25(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT campaign_prompt FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["campaign_prompt"] is None:
                return None
            links = conn.execute(
                "SELECT entity_id FROM session_campaign_entities "
                "WHERE session_id = ? ORDER BY position",
                (session_id,),
            ).fetchall()
            return {
                "XXpromptXX": row["campaign_prompt"],
                "selected_entity_ids": [link["entity_id"] for link in links],
            }

    def xǁSqliteSessionRepoǁget_campaign_setup__mutmut_26(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT campaign_prompt FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["campaign_prompt"] is None:
                return None
            links = conn.execute(
                "SELECT entity_id FROM session_campaign_entities "
                "WHERE session_id = ? ORDER BY position",
                (session_id,),
            ).fetchall()
            return {
                "PROMPT": row["campaign_prompt"],
                "selected_entity_ids": [link["entity_id"] for link in links],
            }

    def xǁSqliteSessionRepoǁget_campaign_setup__mutmut_27(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT campaign_prompt FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["campaign_prompt"] is None:
                return None
            links = conn.execute(
                "SELECT entity_id FROM session_campaign_entities "
                "WHERE session_id = ? ORDER BY position",
                (session_id,),
            ).fetchall()
            return {
                "prompt": row["XXcampaign_promptXX"],
                "selected_entity_ids": [link["entity_id"] for link in links],
            }

    def xǁSqliteSessionRepoǁget_campaign_setup__mutmut_28(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT campaign_prompt FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["campaign_prompt"] is None:
                return None
            links = conn.execute(
                "SELECT entity_id FROM session_campaign_entities "
                "WHERE session_id = ? ORDER BY position",
                (session_id,),
            ).fetchall()
            return {
                "prompt": row["CAMPAIGN_PROMPT"],
                "selected_entity_ids": [link["entity_id"] for link in links],
            }

    def xǁSqliteSessionRepoǁget_campaign_setup__mutmut_29(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT campaign_prompt FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["campaign_prompt"] is None:
                return None
            links = conn.execute(
                "SELECT entity_id FROM session_campaign_entities "
                "WHERE session_id = ? ORDER BY position",
                (session_id,),
            ).fetchall()
            return {
                "prompt": row["campaign_prompt"],
                "XXselected_entity_idsXX": [link["entity_id"] for link in links],
            }

    def xǁSqliteSessionRepoǁget_campaign_setup__mutmut_30(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT campaign_prompt FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["campaign_prompt"] is None:
                return None
            links = conn.execute(
                "SELECT entity_id FROM session_campaign_entities "
                "WHERE session_id = ? ORDER BY position",
                (session_id,),
            ).fetchall()
            return {
                "prompt": row["campaign_prompt"],
                "SELECTED_ENTITY_IDS": [link["entity_id"] for link in links],
            }

    def xǁSqliteSessionRepoǁget_campaign_setup__mutmut_31(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT campaign_prompt FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["campaign_prompt"] is None:
                return None
            links = conn.execute(
                "SELECT entity_id FROM session_campaign_entities "
                "WHERE session_id = ? ORDER BY position",
                (session_id,),
            ).fetchall()
            return {
                "prompt": row["campaign_prompt"],
                "selected_entity_ids": [link["XXentity_idXX"] for link in links],
            }

    def xǁSqliteSessionRepoǁget_campaign_setup__mutmut_32(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT campaign_prompt FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            if row["campaign_prompt"] is None:
                return None
            links = conn.execute(
                "SELECT entity_id FROM session_campaign_entities "
                "WHERE session_id = ? ORDER BY position",
                (session_id,),
            ).fetchall()
            return {
                "prompt": row["campaign_prompt"],
                "selected_entity_ids": [link["ENTITY_ID"] for link in links],
            }

    @_mutmut_mutated(mutants_xǁSqliteSessionRepoǁget_encounter__mutmut)
    def get_encounter(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if row[0] is None else prepare_encounter(json.loads(row[0]))[0]

    def xǁSqliteSessionRepoǁget_encounter__mutmut_orig(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if row[0] is None else prepare_encounter(json.loads(row[0]))[0]

    def xǁSqliteSessionRepoǁget_encounter__mutmut_1(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = None
            if row is None:
                raise KeyError(session_id)
            return None if row[0] is None else prepare_encounter(json.loads(row[0]))[0]

    def xǁSqliteSessionRepoǁget_encounter__mutmut_2(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                None,
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if row[0] is None else prepare_encounter(json.loads(row[0]))[0]

    def xǁSqliteSessionRepoǁget_encounter__mutmut_3(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT encounter FROM sessions WHERE id = ?",
                None,
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if row[0] is None else prepare_encounter(json.loads(row[0]))[0]

    def xǁSqliteSessionRepoǁget_encounter__mutmut_4(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if row[0] is None else prepare_encounter(json.loads(row[0]))[0]

    def xǁSqliteSessionRepoǁget_encounter__mutmut_5(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT encounter FROM sessions WHERE id = ?",
                ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if row[0] is None else prepare_encounter(json.loads(row[0]))[0]

    def xǁSqliteSessionRepoǁget_encounter__mutmut_6(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "XXSELECT encounter FROM sessions WHERE id = ?XX",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if row[0] is None else prepare_encounter(json.loads(row[0]))[0]

    def xǁSqliteSessionRepoǁget_encounter__mutmut_7(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "select encounter from sessions where id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if row[0] is None else prepare_encounter(json.loads(row[0]))[0]

    def xǁSqliteSessionRepoǁget_encounter__mutmut_8(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT ENCOUNTER FROM SESSIONS WHERE ID = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if row[0] is None else prepare_encounter(json.loads(row[0]))[0]

    def xǁSqliteSessionRepoǁget_encounter__mutmut_9(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is not None:
                raise KeyError(session_id)
            return None if row[0] is None else prepare_encounter(json.loads(row[0]))[0]

    def xǁSqliteSessionRepoǁget_encounter__mutmut_10(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(None)
            return None if row[0] is None else prepare_encounter(json.loads(row[0]))[0]

    def xǁSqliteSessionRepoǁget_encounter__mutmut_11(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if (row[0] is None) and False else prepare_encounter(json.loads(row[0]))[0]

    def xǁSqliteSessionRepoǁget_encounter__mutmut_12(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if (row[0] is None) or True else prepare_encounter(json.loads(row[0]))[0]

    def xǁSqliteSessionRepoǁget_encounter__mutmut_13(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if row[1] is None else prepare_encounter(json.loads(row[0]))[0]

    def xǁSqliteSessionRepoǁget_encounter__mutmut_14(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if row[0] is not None else prepare_encounter(json.loads(row[0]))[0]

    def xǁSqliteSessionRepoǁget_encounter__mutmut_15(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if row[0] is None else prepare_encounter(None)[0]

    def xǁSqliteSessionRepoǁget_encounter__mutmut_16(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if row[0] is None else prepare_encounter(json.loads(None))[0]

    def xǁSqliteSessionRepoǁget_encounter__mutmut_17(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if row[0] is None else prepare_encounter(json.loads(row[1]))[0]

    def xǁSqliteSessionRepoǁget_encounter__mutmut_18(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if row[0] is None else prepare_encounter(json.loads(row[0]))[1]

    @_mutmut_mutated(mutants_xǁSqliteSessionRepoǁsave_encounter__mutmut)
    def save_encounter(
        self,
        session_id: str,
        encounter: dict[str, Any] | None,
    ) -> dict[str, Any] | None:
        encounter_data, encounter_text = prepare_encounter(encounter)
        with self._db.transaction() as conn:
            cursor = conn.execute(
                "UPDATE sessions SET encounter = ? WHERE id = ?",
                (encounter_text, session_id),
            )
            if cursor.rowcount == 0:
                raise KeyError(session_id)
        return deepcopy_json(encounter_data)

    def xǁSqliteSessionRepoǁsave_encounter__mutmut_orig(
        self,
        session_id: str,
        encounter: dict[str, Any] | None,
    ) -> dict[str, Any] | None:
        encounter_data, encounter_text = prepare_encounter(encounter)
        with self._db.transaction() as conn:
            cursor = conn.execute(
                "UPDATE sessions SET encounter = ? WHERE id = ?",
                (encounter_text, session_id),
            )
            if cursor.rowcount == 0:
                raise KeyError(session_id)
        return deepcopy_json(encounter_data)

    def xǁSqliteSessionRepoǁsave_encounter__mutmut_1(
        self,
        session_id: str,
        encounter: dict[str, Any] | None,
    ) -> dict[str, Any] | None:
        encounter_data, encounter_text = None
        with self._db.transaction() as conn:
            cursor = conn.execute(
                "UPDATE sessions SET encounter = ? WHERE id = ?",
                (encounter_text, session_id),
            )
            if cursor.rowcount == 0:
                raise KeyError(session_id)
        return deepcopy_json(encounter_data)

    def xǁSqliteSessionRepoǁsave_encounter__mutmut_2(
        self,
        session_id: str,
        encounter: dict[str, Any] | None,
    ) -> dict[str, Any] | None:
        encounter_data, encounter_text = prepare_encounter(None)
        with self._db.transaction() as conn:
            cursor = conn.execute(
                "UPDATE sessions SET encounter = ? WHERE id = ?",
                (encounter_text, session_id),
            )
            if cursor.rowcount == 0:
                raise KeyError(session_id)
        return deepcopy_json(encounter_data)

    def xǁSqliteSessionRepoǁsave_encounter__mutmut_3(
        self,
        session_id: str,
        encounter: dict[str, Any] | None,
    ) -> dict[str, Any] | None:
        encounter_data, encounter_text = prepare_encounter(encounter)
        with self._db.transaction() as conn:
            cursor = None
            if cursor.rowcount == 0:
                raise KeyError(session_id)
        return deepcopy_json(encounter_data)

    def xǁSqliteSessionRepoǁsave_encounter__mutmut_4(
        self,
        session_id: str,
        encounter: dict[str, Any] | None,
    ) -> dict[str, Any] | None:
        encounter_data, encounter_text = prepare_encounter(encounter)
        with self._db.transaction() as conn:
            cursor = conn.execute(
                None,
                (encounter_text, session_id),
            )
            if cursor.rowcount == 0:
                raise KeyError(session_id)
        return deepcopy_json(encounter_data)

    def xǁSqliteSessionRepoǁsave_encounter__mutmut_5(
        self,
        session_id: str,
        encounter: dict[str, Any] | None,
    ) -> dict[str, Any] | None:
        encounter_data, encounter_text = prepare_encounter(encounter)
        with self._db.transaction() as conn:
            cursor = conn.execute(
                "UPDATE sessions SET encounter = ? WHERE id = ?",
                None,
            )
            if cursor.rowcount == 0:
                raise KeyError(session_id)
        return deepcopy_json(encounter_data)

    def xǁSqliteSessionRepoǁsave_encounter__mutmut_6(
        self,
        session_id: str,
        encounter: dict[str, Any] | None,
    ) -> dict[str, Any] | None:
        encounter_data, encounter_text = prepare_encounter(encounter)
        with self._db.transaction() as conn:
            cursor = conn.execute(
                (encounter_text, session_id),
            )
            if cursor.rowcount == 0:
                raise KeyError(session_id)
        return deepcopy_json(encounter_data)

    def xǁSqliteSessionRepoǁsave_encounter__mutmut_7(
        self,
        session_id: str,
        encounter: dict[str, Any] | None,
    ) -> dict[str, Any] | None:
        encounter_data, encounter_text = prepare_encounter(encounter)
        with self._db.transaction() as conn:
            cursor = conn.execute(
                "UPDATE sessions SET encounter = ? WHERE id = ?",
                )
            if cursor.rowcount == 0:
                raise KeyError(session_id)
        return deepcopy_json(encounter_data)

    def xǁSqliteSessionRepoǁsave_encounter__mutmut_8(
        self,
        session_id: str,
        encounter: dict[str, Any] | None,
    ) -> dict[str, Any] | None:
        encounter_data, encounter_text = prepare_encounter(encounter)
        with self._db.transaction() as conn:
            cursor = conn.execute(
                "XXUPDATE sessions SET encounter = ? WHERE id = ?XX",
                (encounter_text, session_id),
            )
            if cursor.rowcount == 0:
                raise KeyError(session_id)
        return deepcopy_json(encounter_data)

    def xǁSqliteSessionRepoǁsave_encounter__mutmut_9(
        self,
        session_id: str,
        encounter: dict[str, Any] | None,
    ) -> dict[str, Any] | None:
        encounter_data, encounter_text = prepare_encounter(encounter)
        with self._db.transaction() as conn:
            cursor = conn.execute(
                "update sessions set encounter = ? where id = ?",
                (encounter_text, session_id),
            )
            if cursor.rowcount == 0:
                raise KeyError(session_id)
        return deepcopy_json(encounter_data)

    def xǁSqliteSessionRepoǁsave_encounter__mutmut_10(
        self,
        session_id: str,
        encounter: dict[str, Any] | None,
    ) -> dict[str, Any] | None:
        encounter_data, encounter_text = prepare_encounter(encounter)
        with self._db.transaction() as conn:
            cursor = conn.execute(
                "UPDATE SESSIONS SET ENCOUNTER = ? WHERE ID = ?",
                (encounter_text, session_id),
            )
            if cursor.rowcount == 0:
                raise KeyError(session_id)
        return deepcopy_json(encounter_data)

    def xǁSqliteSessionRepoǁsave_encounter__mutmut_11(
        self,
        session_id: str,
        encounter: dict[str, Any] | None,
    ) -> dict[str, Any] | None:
        encounter_data, encounter_text = prepare_encounter(encounter)
        with self._db.transaction() as conn:
            cursor = conn.execute(
                "UPDATE sessions SET encounter = ? WHERE id = ?",
                (encounter_text, session_id),
            )
            if cursor.rowcount != 0:
                raise KeyError(session_id)
        return deepcopy_json(encounter_data)

    def xǁSqliteSessionRepoǁsave_encounter__mutmut_12(
        self,
        session_id: str,
        encounter: dict[str, Any] | None,
    ) -> dict[str, Any] | None:
        encounter_data, encounter_text = prepare_encounter(encounter)
        with self._db.transaction() as conn:
            cursor = conn.execute(
                "UPDATE sessions SET encounter = ? WHERE id = ?",
                (encounter_text, session_id),
            )
            if cursor.rowcount == 1:
                raise KeyError(session_id)
        return deepcopy_json(encounter_data)

    def xǁSqliteSessionRepoǁsave_encounter__mutmut_13(
        self,
        session_id: str,
        encounter: dict[str, Any] | None,
    ) -> dict[str, Any] | None:
        encounter_data, encounter_text = prepare_encounter(encounter)
        with self._db.transaction() as conn:
            cursor = conn.execute(
                "UPDATE sessions SET encounter = ? WHERE id = ?",
                (encounter_text, session_id),
            )
            if cursor.rowcount == 0:
                raise KeyError(None)
        return deepcopy_json(encounter_data)

    def xǁSqliteSessionRepoǁsave_encounter__mutmut_14(
        self,
        session_id: str,
        encounter: dict[str, Any] | None,
    ) -> dict[str, Any] | None:
        encounter_data, encounter_text = prepare_encounter(encounter)
        with self._db.transaction() as conn:
            cursor = conn.execute(
                "UPDATE sessions SET encounter = ? WHERE id = ?",
                (encounter_text, session_id),
            )
            if cursor.rowcount == 0:
                raise KeyError(session_id)
        return deepcopy_json(None)

    @_mutmut_mutated(mutants_xǁSqliteSessionRepoǁget_character__mutmut)
    def get_character(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT character FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if row[0] is None else prepare_character(json.loads(row[0]))[0]

    def xǁSqliteSessionRepoǁget_character__mutmut_orig(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT character FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if row[0] is None else prepare_character(json.loads(row[0]))[0]

    def xǁSqliteSessionRepoǁget_character__mutmut_1(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = None
            if row is None:
                raise KeyError(session_id)
            return None if row[0] is None else prepare_character(json.loads(row[0]))[0]

    def xǁSqliteSessionRepoǁget_character__mutmut_2(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                None, (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if row[0] is None else prepare_character(json.loads(row[0]))[0]

    def xǁSqliteSessionRepoǁget_character__mutmut_3(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT character FROM sessions WHERE id = ?", None
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if row[0] is None else prepare_character(json.loads(row[0]))[0]

    def xǁSqliteSessionRepoǁget_character__mutmut_4(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if row[0] is None else prepare_character(json.loads(row[0]))[0]

    def xǁSqliteSessionRepoǁget_character__mutmut_5(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT character FROM sessions WHERE id = ?", ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if row[0] is None else prepare_character(json.loads(row[0]))[0]

    def xǁSqliteSessionRepoǁget_character__mutmut_6(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "XXSELECT character FROM sessions WHERE id = ?XX", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if row[0] is None else prepare_character(json.loads(row[0]))[0]

    def xǁSqliteSessionRepoǁget_character__mutmut_7(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "select character from sessions where id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if row[0] is None else prepare_character(json.loads(row[0]))[0]

    def xǁSqliteSessionRepoǁget_character__mutmut_8(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT CHARACTER FROM SESSIONS WHERE ID = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if row[0] is None else prepare_character(json.loads(row[0]))[0]

    def xǁSqliteSessionRepoǁget_character__mutmut_9(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT character FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is not None:
                raise KeyError(session_id)
            return None if row[0] is None else prepare_character(json.loads(row[0]))[0]

    def xǁSqliteSessionRepoǁget_character__mutmut_10(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT character FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(None)
            return None if row[0] is None else prepare_character(json.loads(row[0]))[0]

    def xǁSqliteSessionRepoǁget_character__mutmut_11(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT character FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if (row[0] is None) and False else prepare_character(json.loads(row[0]))[0]

    def xǁSqliteSessionRepoǁget_character__mutmut_12(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT character FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if (row[0] is None) or True else prepare_character(json.loads(row[0]))[0]

    def xǁSqliteSessionRepoǁget_character__mutmut_13(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT character FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if row[1] is None else prepare_character(json.loads(row[0]))[0]

    def xǁSqliteSessionRepoǁget_character__mutmut_14(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT character FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if row[0] is not None else prepare_character(json.loads(row[0]))[0]

    def xǁSqliteSessionRepoǁget_character__mutmut_15(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT character FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if row[0] is None else prepare_character(None)[0]

    def xǁSqliteSessionRepoǁget_character__mutmut_16(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT character FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if row[0] is None else prepare_character(json.loads(None))[0]

    def xǁSqliteSessionRepoǁget_character__mutmut_17(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT character FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if row[0] is None else prepare_character(json.loads(row[1]))[0]

    def xǁSqliteSessionRepoǁget_character__mutmut_18(self, session_id: str) -> dict[str, Any] | None:
        with self._db.read() as conn:
            row = conn.execute(
                "SELECT character FROM sessions WHERE id = ?", (session_id,)
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            return None if row[0] is None else prepare_character(json.loads(row[0]))[1]

    @_mutmut_mutated(mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut)
    def commit_mutation(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_orig(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_1(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = None
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_2(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            None,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_3(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=None,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_4(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=None,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_5(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=None,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_6(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_7(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_8(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_9(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_10(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = None
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_11(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                None,
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_12(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                None,
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_13(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_14(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_15(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "XXSELECT character, encounter FROM sessions WHERE id = ?XX",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_16(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "select character, encounter from sessions where id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_17(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT CHARACTER, ENCOUNTER FROM SESSIONS WHERE ID = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_18(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is not None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_19(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(None)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_20(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_21(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if (row["character"] is None) and False else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_22(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if (row["character"] is None) or True else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_23(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["XXcharacterXX"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_24(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["CHARACTER"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_25(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is not None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_26(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(None)
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_27(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["XXcharacterXX"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_28(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["CHARACTER"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_29(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_30(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if (row["encounter"] is None) and False else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_31(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if (row["encounter"] is None) or True else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_32(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["XXencounterXX"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_33(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["ENCOUNTER"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_34(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is not None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_35(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(None)
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_36(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["XXencounterXX"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_37(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["ENCOUNTER"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_38(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(None, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_39(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, None, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_40(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, None)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_41(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_42(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_43(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, )
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_44(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(None, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_45(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, None, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_46(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, None)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_47(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_48(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_49(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, )
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_50(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                None,
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_51(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                None,
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_52(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_53(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_54(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "XXINSERT INTO mutation_audit XX"
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_55(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "insert into mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_56(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO MUTATION_AUDIT "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_57(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "XX(id, timestamp, source, command, session_id, target_type, target_id, XX"
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_58(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(ID, TIMESTAMP, SOURCE, COMMAND, SESSION_ID, TARGET_TYPE, TARGET_ID, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_59(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "XXoutcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)XX",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_60(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) values (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_61(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "OUTCOME, REASON) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_62(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["XXsourceXX"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_63(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["SOURCE"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_64(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["XXcommandXX"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_65(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["COMMAND"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_66(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["XXtarget_typeXX"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_67(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["TARGET_TYPE"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_68(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["XXtarget_idXX"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_69(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["TARGET_ID"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_70(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["XXoutcomeXX"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_71(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["OUTCOME"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_72(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["XXreasonXX"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_73(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["REASON"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_74(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "XXcharacterXX": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_75(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "CHARACTER": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_76(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if (req.character_supplied) and False
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_77(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if (req.character_supplied) or True
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_78(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(None)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_79(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(None)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_80(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "XXencounterXX": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_81(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "ENCOUNTER": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_82(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if (req.encounter_supplied) and False
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_83(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if (req.encounter_supplied) or True
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_84(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(None)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_85(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(None)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_86(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "XXauditXX": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_87(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "AUDIT": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_88(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "XXidXX": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_89(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "ID": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_90(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "XXtimestampXX": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_91(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "TIMESTAMP": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_92(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "XXsourceXX": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_93(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "SOURCE": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_94(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["XXsourceXX"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_95(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["SOURCE"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_96(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "XXcommandXX": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_97(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "COMMAND": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_98(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["XXcommandXX"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_99(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["COMMAND"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_100(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "XXsession_idXX": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_101(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "SESSION_ID": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_102(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "XXtarget_typeXX": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_103(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "TARGET_TYPE": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_104(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["XXtarget_typeXX"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_105(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["TARGET_TYPE"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_106(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "XXtarget_idXX": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_107(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "TARGET_ID": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_108(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["XXtarget_idXX"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_109(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["TARGET_ID"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_110(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "XXoutcomeXX": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_111(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "OUTCOME": req.audit["outcome"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_112(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["XXoutcomeXX"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_113(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["OUTCOME"],
                "reason": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_114(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "XXreasonXX": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_115(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "REASON": req.audit["reason"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_116(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["XXreasonXX"],
            },
        }

    def xǁSqliteSessionRepoǁcommit_mutation__mutmut_117(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        req = _prepare_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )
        with self._db.transaction() as conn:
            row = conn.execute(
                "SELECT character, encounter FROM sessions WHERE id = ?",
                (session_id,),
            ).fetchone()
            if row is None:
                raise KeyError(session_id)
            existing_character = None if row["character"] is None else json.loads(row["character"])
            existing_encounter = None if row["encounter"] is None else json.loads(row["encounter"])
            _validate_mutation_targets(req, existing_character, existing_encounter)
            _apply_session_target_updates(conn, session_id, req)
            conn.execute(
                "INSERT INTO mutation_audit "
                "(id, timestamp, source, command, session_id, target_type, target_id, "
                "outcome, reason) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    req.audit_id,
                    req.timestamp.isoformat(),
                    req.audit["source"],
                    req.audit["command"],
                    session_id,
                    req.audit["target_type"],
                    req.audit["target_id"],
                    req.audit["outcome"],
                    req.audit["reason"],
                ),
            )

        return {
            "character": (
                deepcopy_json(req.character_data)
                if req.character_supplied
                else deepcopy_json(existing_character)
            ),
            "encounter": (
                deepcopy_json(req.encounter_data)
                if req.encounter_supplied
                else deepcopy_json(existing_encounter)
            ),
            "audit": {
                "id": req.audit_id,
                "timestamp": req.timestamp,
                "source": req.audit["source"],
                "command": req.audit["command"],
                "session_id": session_id,
                "target_type": req.audit["target_type"],
                "target_id": req.audit["target_id"],
                "outcome": req.audit["outcome"],
                "reason": req.audit["REASON"],
            },
        }

    @_mutmut_mutated(mutants_xǁSqliteSessionRepoǁsave_mutation_result__mutmut)
    def save_mutation_result(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        return self.commit_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )

    def xǁSqliteSessionRepoǁsave_mutation_result__mutmut_orig(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        return self.commit_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=audit,
        )

    def xǁSqliteSessionRepoǁsave_mutation_result__mutmut_1(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        return self.commit_mutation(
            None,
            character=character,
            encounter=encounter,
            audit=audit,
        )

    def xǁSqliteSessionRepoǁsave_mutation_result__mutmut_2(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        return self.commit_mutation(
            session_id,
            character=None,
            encounter=encounter,
            audit=audit,
        )

    def xǁSqliteSessionRepoǁsave_mutation_result__mutmut_3(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        return self.commit_mutation(
            session_id,
            character=character,
            encounter=None,
            audit=audit,
        )

    def xǁSqliteSessionRepoǁsave_mutation_result__mutmut_4(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        return self.commit_mutation(
            session_id,
            character=character,
            encounter=encounter,
            audit=None,
        )

    def xǁSqliteSessionRepoǁsave_mutation_result__mutmut_5(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        return self.commit_mutation(
            character=character,
            encounter=encounter,
            audit=audit,
        )

    def xǁSqliteSessionRepoǁsave_mutation_result__mutmut_6(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        return self.commit_mutation(
            session_id,
            encounter=encounter,
            audit=audit,
        )

    def xǁSqliteSessionRepoǁsave_mutation_result__mutmut_7(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        return self.commit_mutation(
            session_id,
            character=character,
            audit=audit,
        )

    def xǁSqliteSessionRepoǁsave_mutation_result__mutmut_8(
        self,
        session_id: str,
        *,
        character: dict[str, Any] | None | object = MUTATION_UNSET,
        encounter: dict[str, Any] | None | object = MUTATION_UNSET,
        audit: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        return self.commit_mutation(
            session_id,
            character=character,
            encounter=encounter,
            )

    @_mutmut_mutated(mutants_xǁSqliteSessionRepoǁlist_mutation_audit__mutmut)
    def list_mutation_audit(self, session_id: str, limit: int = 100) -> list[dict[str, Any]]:
        if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 1000:
            raise ValueError("mutation audit limit must be between 1 and 1000")
        with self._db.read() as conn:
            self._db.require_session(session_id)
            rows = conn.execute(
                "SELECT * FROM mutation_audit WHERE session_id = ? "
                "ORDER BY timestamp DESC, id ASC LIMIT ?",
                (session_id, limit),
            ).fetchall()
            return [audit_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_orig(self, session_id: str, limit: int = 100) -> list[dict[str, Any]]:
        if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 1000:
            raise ValueError("mutation audit limit must be between 1 and 1000")
        with self._db.read() as conn:
            self._db.require_session(session_id)
            rows = conn.execute(
                "SELECT * FROM mutation_audit WHERE session_id = ? "
                "ORDER BY timestamp DESC, id ASC LIMIT ?",
                (session_id, limit),
            ).fetchall()
            return [audit_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_1(self, session_id: str, limit: int = 101) -> list[dict[str, Any]]:
        if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 1000:
            raise ValueError("mutation audit limit must be between 1 and 1000")
        with self._db.read() as conn:
            self._db.require_session(session_id)
            rows = conn.execute(
                "SELECT * FROM mutation_audit WHERE session_id = ? "
                "ORDER BY timestamp DESC, id ASC LIMIT ?",
                (session_id, limit),
            ).fetchall()
            return [audit_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_2(self, session_id: str, limit: int = 100) -> list[dict[str, Any]]:
        if not isinstance(limit, int) or isinstance(limit, bool) and not 1 <= limit <= 1000:
            raise ValueError("mutation audit limit must be between 1 and 1000")
        with self._db.read() as conn:
            self._db.require_session(session_id)
            rows = conn.execute(
                "SELECT * FROM mutation_audit WHERE session_id = ? "
                "ORDER BY timestamp DESC, id ASC LIMIT ?",
                (session_id, limit),
            ).fetchall()
            return [audit_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_3(self, session_id: str, limit: int = 100) -> list[dict[str, Any]]:
        if not isinstance(limit, int) and isinstance(limit, bool) or not 1 <= limit <= 1000:
            raise ValueError("mutation audit limit must be between 1 and 1000")
        with self._db.read() as conn:
            self._db.require_session(session_id)
            rows = conn.execute(
                "SELECT * FROM mutation_audit WHERE session_id = ? "
                "ORDER BY timestamp DESC, id ASC LIMIT ?",
                (session_id, limit),
            ).fetchall()
            return [audit_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_4(self, session_id: str, limit: int = 100) -> list[dict[str, Any]]:
        if isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 1000:
            raise ValueError("mutation audit limit must be between 1 and 1000")
        with self._db.read() as conn:
            self._db.require_session(session_id)
            rows = conn.execute(
                "SELECT * FROM mutation_audit WHERE session_id = ? "
                "ORDER BY timestamp DESC, id ASC LIMIT ?",
                (session_id, limit),
            ).fetchall()
            return [audit_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_5(self, session_id: str, limit: int = 100) -> list[dict[str, Any]]:
        if not isinstance(limit, int) or isinstance(limit, bool) or 1 <= limit <= 1000:
            raise ValueError("mutation audit limit must be between 1 and 1000")
        with self._db.read() as conn:
            self._db.require_session(session_id)
            rows = conn.execute(
                "SELECT * FROM mutation_audit WHERE session_id = ? "
                "ORDER BY timestamp DESC, id ASC LIMIT ?",
                (session_id, limit),
            ).fetchall()
            return [audit_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_6(self, session_id: str, limit: int = 100) -> list[dict[str, Any]]:
        if not isinstance(limit, int) or isinstance(limit, bool) or not 2 <= limit <= 1000:
            raise ValueError("mutation audit limit must be between 1 and 1000")
        with self._db.read() as conn:
            self._db.require_session(session_id)
            rows = conn.execute(
                "SELECT * FROM mutation_audit WHERE session_id = ? "
                "ORDER BY timestamp DESC, id ASC LIMIT ?",
                (session_id, limit),
            ).fetchall()
            return [audit_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_7(self, session_id: str, limit: int = 100) -> list[dict[str, Any]]:
        if not isinstance(limit, int) or isinstance(limit, bool) or not 1 < limit <= 1000:
            raise ValueError("mutation audit limit must be between 1 and 1000")
        with self._db.read() as conn:
            self._db.require_session(session_id)
            rows = conn.execute(
                "SELECT * FROM mutation_audit WHERE session_id = ? "
                "ORDER BY timestamp DESC, id ASC LIMIT ?",
                (session_id, limit),
            ).fetchall()
            return [audit_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_8(self, session_id: str, limit: int = 100) -> list[dict[str, Any]]:
        if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit < 1000:
            raise ValueError("mutation audit limit must be between 1 and 1000")
        with self._db.read() as conn:
            self._db.require_session(session_id)
            rows = conn.execute(
                "SELECT * FROM mutation_audit WHERE session_id = ? "
                "ORDER BY timestamp DESC, id ASC LIMIT ?",
                (session_id, limit),
            ).fetchall()
            return [audit_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_9(self, session_id: str, limit: int = 100) -> list[dict[str, Any]]:
        if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 1001:
            raise ValueError("mutation audit limit must be between 1 and 1000")
        with self._db.read() as conn:
            self._db.require_session(session_id)
            rows = conn.execute(
                "SELECT * FROM mutation_audit WHERE session_id = ? "
                "ORDER BY timestamp DESC, id ASC LIMIT ?",
                (session_id, limit),
            ).fetchall()
            return [audit_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_10(self, session_id: str, limit: int = 100) -> list[dict[str, Any]]:
        if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 1000:
            raise ValueError(None)
        with self._db.read() as conn:
            self._db.require_session(session_id)
            rows = conn.execute(
                "SELECT * FROM mutation_audit WHERE session_id = ? "
                "ORDER BY timestamp DESC, id ASC LIMIT ?",
                (session_id, limit),
            ).fetchall()
            return [audit_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_11(self, session_id: str, limit: int = 100) -> list[dict[str, Any]]:
        if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 1000:
            raise ValueError("XXmutation audit limit must be between 1 and 1000XX")
        with self._db.read() as conn:
            self._db.require_session(session_id)
            rows = conn.execute(
                "SELECT * FROM mutation_audit WHERE session_id = ? "
                "ORDER BY timestamp DESC, id ASC LIMIT ?",
                (session_id, limit),
            ).fetchall()
            return [audit_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_12(self, session_id: str, limit: int = 100) -> list[dict[str, Any]]:
        if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 1000:
            raise ValueError("MUTATION AUDIT LIMIT MUST BE BETWEEN 1 AND 1000")
        with self._db.read() as conn:
            self._db.require_session(session_id)
            rows = conn.execute(
                "SELECT * FROM mutation_audit WHERE session_id = ? "
                "ORDER BY timestamp DESC, id ASC LIMIT ?",
                (session_id, limit),
            ).fetchall()
            return [audit_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_13(self, session_id: str, limit: int = 100) -> list[dict[str, Any]]:
        if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 1000:
            raise ValueError("mutation audit limit must be between 1 and 1000")
        with self._db.read() as conn:
            self._db.require_session(None)
            rows = conn.execute(
                "SELECT * FROM mutation_audit WHERE session_id = ? "
                "ORDER BY timestamp DESC, id ASC LIMIT ?",
                (session_id, limit),
            ).fetchall()
            return [audit_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_14(self, session_id: str, limit: int = 100) -> list[dict[str, Any]]:
        if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 1000:
            raise ValueError("mutation audit limit must be between 1 and 1000")
        with self._db.read() as conn:
            self._db.require_session(session_id)
            rows = None
            return [audit_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_15(self, session_id: str, limit: int = 100) -> list[dict[str, Any]]:
        if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 1000:
            raise ValueError("mutation audit limit must be between 1 and 1000")
        with self._db.read() as conn:
            self._db.require_session(session_id)
            rows = conn.execute(
                None,
                (session_id, limit),
            ).fetchall()
            return [audit_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_16(self, session_id: str, limit: int = 100) -> list[dict[str, Any]]:
        if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 1000:
            raise ValueError("mutation audit limit must be between 1 and 1000")
        with self._db.read() as conn:
            self._db.require_session(session_id)
            rows = conn.execute(
                "SELECT * FROM mutation_audit WHERE session_id = ? "
                "ORDER BY timestamp DESC, id ASC LIMIT ?",
                None,
            ).fetchall()
            return [audit_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_17(self, session_id: str, limit: int = 100) -> list[dict[str, Any]]:
        if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 1000:
            raise ValueError("mutation audit limit must be between 1 and 1000")
        with self._db.read() as conn:
            self._db.require_session(session_id)
            rows = conn.execute(
                (session_id, limit),
            ).fetchall()
            return [audit_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_18(self, session_id: str, limit: int = 100) -> list[dict[str, Any]]:
        if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 1000:
            raise ValueError("mutation audit limit must be between 1 and 1000")
        with self._db.read() as conn:
            self._db.require_session(session_id)
            rows = conn.execute(
                "SELECT * FROM mutation_audit WHERE session_id = ? "
                "ORDER BY timestamp DESC, id ASC LIMIT ?",
                ).fetchall()
            return [audit_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_19(self, session_id: str, limit: int = 100) -> list[dict[str, Any]]:
        if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 1000:
            raise ValueError("mutation audit limit must be between 1 and 1000")
        with self._db.read() as conn:
            self._db.require_session(session_id)
            rows = conn.execute(
                "XXSELECT * FROM mutation_audit WHERE session_id = ? XX"
                "ORDER BY timestamp DESC, id ASC LIMIT ?",
                (session_id, limit),
            ).fetchall()
            return [audit_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_20(self, session_id: str, limit: int = 100) -> list[dict[str, Any]]:
        if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 1000:
            raise ValueError("mutation audit limit must be between 1 and 1000")
        with self._db.read() as conn:
            self._db.require_session(session_id)
            rows = conn.execute(
                "select * from mutation_audit where session_id = ? "
                "ORDER BY timestamp DESC, id ASC LIMIT ?",
                (session_id, limit),
            ).fetchall()
            return [audit_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_21(self, session_id: str, limit: int = 100) -> list[dict[str, Any]]:
        if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 1000:
            raise ValueError("mutation audit limit must be between 1 and 1000")
        with self._db.read() as conn:
            self._db.require_session(session_id)
            rows = conn.execute(
                "SELECT * FROM MUTATION_AUDIT WHERE SESSION_ID = ? "
                "ORDER BY timestamp DESC, id ASC LIMIT ?",
                (session_id, limit),
            ).fetchall()
            return [audit_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_22(self, session_id: str, limit: int = 100) -> list[dict[str, Any]]:
        if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 1000:
            raise ValueError("mutation audit limit must be between 1 and 1000")
        with self._db.read() as conn:
            self._db.require_session(session_id)
            rows = conn.execute(
                "SELECT * FROM mutation_audit WHERE session_id = ? "
                "XXORDER BY timestamp DESC, id ASC LIMIT ?XX",
                (session_id, limit),
            ).fetchall()
            return [audit_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_23(self, session_id: str, limit: int = 100) -> list[dict[str, Any]]:
        if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 1000:
            raise ValueError("mutation audit limit must be between 1 and 1000")
        with self._db.read() as conn:
            self._db.require_session(session_id)
            rows = conn.execute(
                "SELECT * FROM mutation_audit WHERE session_id = ? "
                "order by timestamp desc, id asc limit ?",
                (session_id, limit),
            ).fetchall()
            return [audit_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_24(self, session_id: str, limit: int = 100) -> list[dict[str, Any]]:
        if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 1000:
            raise ValueError("mutation audit limit must be between 1 and 1000")
        with self._db.read() as conn:
            self._db.require_session(session_id)
            rows = conn.execute(
                "SELECT * FROM mutation_audit WHERE session_id = ? "
                "ORDER BY TIMESTAMP DESC, ID ASC LIMIT ?",
                (session_id, limit),
            ).fetchall()
            return [audit_from_row(row) for row in rows]

    def xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_25(self, session_id: str, limit: int = 100) -> list[dict[str, Any]]:
        if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 1000:
            raise ValueError("mutation audit limit must be between 1 and 1000")
        with self._db.read() as conn:
            self._db.require_session(session_id)
            rows = conn.execute(
                "SELECT * FROM mutation_audit WHERE session_id = ? "
                "ORDER BY timestamp DESC, id ASC LIMIT ?",
                (session_id, limit),
            ).fetchall()
            return [audit_from_row(None) for row in rows]

mutants_xǁSqliteSessionRepoǁ__init____mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁ__init____mutmut_orig') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁ__init____mutmut['xǁSqliteSessionRepoǁ__init____mutmut_1'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁ__init____mutmut_1') # type: ignore # mutmut generated

mutants_xǁSqliteSessionRepoǁget_session__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_session__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_session__mutmut['xǁSqliteSessionRepoǁget_session__mutmut_1'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_session__mutmut_1') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_session__mutmut['xǁSqliteSessionRepoǁget_session__mutmut_2'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_session__mutmut_2') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_session__mutmut['xǁSqliteSessionRepoǁget_session__mutmut_3'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_session__mutmut_3') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_session__mutmut['xǁSqliteSessionRepoǁget_session__mutmut_4'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_session__mutmut_4') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_session__mutmut['xǁSqliteSessionRepoǁget_session__mutmut_5'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_session__mutmut_5') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_session__mutmut['xǁSqliteSessionRepoǁget_session__mutmut_6'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_session__mutmut_6') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_session__mutmut['xǁSqliteSessionRepoǁget_session__mutmut_7'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_session__mutmut_7') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_session__mutmut['xǁSqliteSessionRepoǁget_session__mutmut_8'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_session__mutmut_8') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_session__mutmut['xǁSqliteSessionRepoǁget_session__mutmut_9'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_session__mutmut_9') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_session__mutmut['xǁSqliteSessionRepoǁget_session__mutmut_10'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_session__mutmut_10') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_session__mutmut['xǁSqliteSessionRepoǁget_session__mutmut_11'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_session__mutmut_11') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_session__mutmut['xǁSqliteSessionRepoǁget_session__mutmut_12'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_session__mutmut_12') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_session__mutmut['xǁSqliteSessionRepoǁget_session__mutmut_13'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_session__mutmut_13') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_session__mutmut['xǁSqliteSessionRepoǁget_session__mutmut_14'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_session__mutmut_14') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_session__mutmut['xǁSqliteSessionRepoǁget_session__mutmut_15'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_session__mutmut_15') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_session__mutmut['xǁSqliteSessionRepoǁget_session__mutmut_16'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_session__mutmut_16') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_session__mutmut['xǁSqliteSessionRepoǁget_session__mutmut_17'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_session__mutmut_17') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_session__mutmut['xǁSqliteSessionRepoǁget_session__mutmut_18'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_session__mutmut_18') # type: ignore # mutmut generated

mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_1'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_1') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_2'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_2') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_3'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_3') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_4'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_4') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_5'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_5') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_6'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_6') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_7'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_7') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_8'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_8') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_9'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_9') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_10'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_10') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_11'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_11') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_12'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_12') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_13'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_13') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_14'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_14') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_15'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_15') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_16'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_16') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_17'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_17') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_18'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_18') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_19'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_19') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_20'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_20') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_21'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_21') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_22'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_22') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_23'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_23') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_24'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_24') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_25'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_25') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_26'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_26') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_27'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_27') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_28'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_28') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_29'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_29') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_30'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_30') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_31'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_31') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_32'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_32') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_33'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_33') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_34'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_34') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcreate_session__mutmut['xǁSqliteSessionRepoǁcreate_session__mutmut_35'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcreate_session__mutmut_35') # type: ignore # mutmut generated

mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_campaign_setup__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut['xǁSqliteSessionRepoǁget_campaign_setup__mutmut_1'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_campaign_setup__mutmut_1') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut['xǁSqliteSessionRepoǁget_campaign_setup__mutmut_2'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_campaign_setup__mutmut_2') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut['xǁSqliteSessionRepoǁget_campaign_setup__mutmut_3'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_campaign_setup__mutmut_3') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut['xǁSqliteSessionRepoǁget_campaign_setup__mutmut_4'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_campaign_setup__mutmut_4') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut['xǁSqliteSessionRepoǁget_campaign_setup__mutmut_5'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_campaign_setup__mutmut_5') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut['xǁSqliteSessionRepoǁget_campaign_setup__mutmut_6'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_campaign_setup__mutmut_6') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut['xǁSqliteSessionRepoǁget_campaign_setup__mutmut_7'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_campaign_setup__mutmut_7') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut['xǁSqliteSessionRepoǁget_campaign_setup__mutmut_8'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_campaign_setup__mutmut_8') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut['xǁSqliteSessionRepoǁget_campaign_setup__mutmut_9'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_campaign_setup__mutmut_9') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut['xǁSqliteSessionRepoǁget_campaign_setup__mutmut_10'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_campaign_setup__mutmut_10') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut['xǁSqliteSessionRepoǁget_campaign_setup__mutmut_11'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_campaign_setup__mutmut_11') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut['xǁSqliteSessionRepoǁget_campaign_setup__mutmut_12'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_campaign_setup__mutmut_12') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut['xǁSqliteSessionRepoǁget_campaign_setup__mutmut_13'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_campaign_setup__mutmut_13') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut['xǁSqliteSessionRepoǁget_campaign_setup__mutmut_14'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_campaign_setup__mutmut_14') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut['xǁSqliteSessionRepoǁget_campaign_setup__mutmut_15'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_campaign_setup__mutmut_15') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut['xǁSqliteSessionRepoǁget_campaign_setup__mutmut_16'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_campaign_setup__mutmut_16') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut['xǁSqliteSessionRepoǁget_campaign_setup__mutmut_17'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_campaign_setup__mutmut_17') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut['xǁSqliteSessionRepoǁget_campaign_setup__mutmut_18'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_campaign_setup__mutmut_18') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut['xǁSqliteSessionRepoǁget_campaign_setup__mutmut_19'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_campaign_setup__mutmut_19') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut['xǁSqliteSessionRepoǁget_campaign_setup__mutmut_20'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_campaign_setup__mutmut_20') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut['xǁSqliteSessionRepoǁget_campaign_setup__mutmut_21'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_campaign_setup__mutmut_21') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut['xǁSqliteSessionRepoǁget_campaign_setup__mutmut_22'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_campaign_setup__mutmut_22') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut['xǁSqliteSessionRepoǁget_campaign_setup__mutmut_23'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_campaign_setup__mutmut_23') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut['xǁSqliteSessionRepoǁget_campaign_setup__mutmut_24'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_campaign_setup__mutmut_24') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut['xǁSqliteSessionRepoǁget_campaign_setup__mutmut_25'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_campaign_setup__mutmut_25') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut['xǁSqliteSessionRepoǁget_campaign_setup__mutmut_26'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_campaign_setup__mutmut_26') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut['xǁSqliteSessionRepoǁget_campaign_setup__mutmut_27'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_campaign_setup__mutmut_27') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut['xǁSqliteSessionRepoǁget_campaign_setup__mutmut_28'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_campaign_setup__mutmut_28') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut['xǁSqliteSessionRepoǁget_campaign_setup__mutmut_29'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_campaign_setup__mutmut_29') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut['xǁSqliteSessionRepoǁget_campaign_setup__mutmut_30'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_campaign_setup__mutmut_30') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut['xǁSqliteSessionRepoǁget_campaign_setup__mutmut_31'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_campaign_setup__mutmut_31') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_campaign_setup__mutmut['xǁSqliteSessionRepoǁget_campaign_setup__mutmut_32'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_campaign_setup__mutmut_32') # type: ignore # mutmut generated

mutants_xǁSqliteSessionRepoǁget_encounter__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_encounter__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_encounter__mutmut['xǁSqliteSessionRepoǁget_encounter__mutmut_1'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_encounter__mutmut_1') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_encounter__mutmut['xǁSqliteSessionRepoǁget_encounter__mutmut_2'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_encounter__mutmut_2') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_encounter__mutmut['xǁSqliteSessionRepoǁget_encounter__mutmut_3'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_encounter__mutmut_3') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_encounter__mutmut['xǁSqliteSessionRepoǁget_encounter__mutmut_4'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_encounter__mutmut_4') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_encounter__mutmut['xǁSqliteSessionRepoǁget_encounter__mutmut_5'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_encounter__mutmut_5') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_encounter__mutmut['xǁSqliteSessionRepoǁget_encounter__mutmut_6'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_encounter__mutmut_6') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_encounter__mutmut['xǁSqliteSessionRepoǁget_encounter__mutmut_7'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_encounter__mutmut_7') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_encounter__mutmut['xǁSqliteSessionRepoǁget_encounter__mutmut_8'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_encounter__mutmut_8') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_encounter__mutmut['xǁSqliteSessionRepoǁget_encounter__mutmut_9'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_encounter__mutmut_9') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_encounter__mutmut['xǁSqliteSessionRepoǁget_encounter__mutmut_10'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_encounter__mutmut_10') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_encounter__mutmut['xǁSqliteSessionRepoǁget_encounter__mutmut_11'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_encounter__mutmut_11') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_encounter__mutmut['xǁSqliteSessionRepoǁget_encounter__mutmut_12'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_encounter__mutmut_12') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_encounter__mutmut['xǁSqliteSessionRepoǁget_encounter__mutmut_13'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_encounter__mutmut_13') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_encounter__mutmut['xǁSqliteSessionRepoǁget_encounter__mutmut_14'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_encounter__mutmut_14') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_encounter__mutmut['xǁSqliteSessionRepoǁget_encounter__mutmut_15'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_encounter__mutmut_15') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_encounter__mutmut['xǁSqliteSessionRepoǁget_encounter__mutmut_16'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_encounter__mutmut_16') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_encounter__mutmut['xǁSqliteSessionRepoǁget_encounter__mutmut_17'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_encounter__mutmut_17') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_encounter__mutmut['xǁSqliteSessionRepoǁget_encounter__mutmut_18'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_encounter__mutmut_18') # type: ignore # mutmut generated

mutants_xǁSqliteSessionRepoǁsave_encounter__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁsave_encounter__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁsave_encounter__mutmut['xǁSqliteSessionRepoǁsave_encounter__mutmut_1'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁsave_encounter__mutmut_1') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁsave_encounter__mutmut['xǁSqliteSessionRepoǁsave_encounter__mutmut_2'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁsave_encounter__mutmut_2') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁsave_encounter__mutmut['xǁSqliteSessionRepoǁsave_encounter__mutmut_3'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁsave_encounter__mutmut_3') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁsave_encounter__mutmut['xǁSqliteSessionRepoǁsave_encounter__mutmut_4'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁsave_encounter__mutmut_4') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁsave_encounter__mutmut['xǁSqliteSessionRepoǁsave_encounter__mutmut_5'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁsave_encounter__mutmut_5') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁsave_encounter__mutmut['xǁSqliteSessionRepoǁsave_encounter__mutmut_6'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁsave_encounter__mutmut_6') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁsave_encounter__mutmut['xǁSqliteSessionRepoǁsave_encounter__mutmut_7'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁsave_encounter__mutmut_7') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁsave_encounter__mutmut['xǁSqliteSessionRepoǁsave_encounter__mutmut_8'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁsave_encounter__mutmut_8') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁsave_encounter__mutmut['xǁSqliteSessionRepoǁsave_encounter__mutmut_9'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁsave_encounter__mutmut_9') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁsave_encounter__mutmut['xǁSqliteSessionRepoǁsave_encounter__mutmut_10'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁsave_encounter__mutmut_10') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁsave_encounter__mutmut['xǁSqliteSessionRepoǁsave_encounter__mutmut_11'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁsave_encounter__mutmut_11') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁsave_encounter__mutmut['xǁSqliteSessionRepoǁsave_encounter__mutmut_12'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁsave_encounter__mutmut_12') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁsave_encounter__mutmut['xǁSqliteSessionRepoǁsave_encounter__mutmut_13'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁsave_encounter__mutmut_13') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁsave_encounter__mutmut['xǁSqliteSessionRepoǁsave_encounter__mutmut_14'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁsave_encounter__mutmut_14') # type: ignore # mutmut generated

mutants_xǁSqliteSessionRepoǁget_character__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_character__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_character__mutmut['xǁSqliteSessionRepoǁget_character__mutmut_1'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_character__mutmut_1') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_character__mutmut['xǁSqliteSessionRepoǁget_character__mutmut_2'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_character__mutmut_2') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_character__mutmut['xǁSqliteSessionRepoǁget_character__mutmut_3'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_character__mutmut_3') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_character__mutmut['xǁSqliteSessionRepoǁget_character__mutmut_4'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_character__mutmut_4') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_character__mutmut['xǁSqliteSessionRepoǁget_character__mutmut_5'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_character__mutmut_5') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_character__mutmut['xǁSqliteSessionRepoǁget_character__mutmut_6'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_character__mutmut_6') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_character__mutmut['xǁSqliteSessionRepoǁget_character__mutmut_7'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_character__mutmut_7') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_character__mutmut['xǁSqliteSessionRepoǁget_character__mutmut_8'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_character__mutmut_8') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_character__mutmut['xǁSqliteSessionRepoǁget_character__mutmut_9'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_character__mutmut_9') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_character__mutmut['xǁSqliteSessionRepoǁget_character__mutmut_10'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_character__mutmut_10') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_character__mutmut['xǁSqliteSessionRepoǁget_character__mutmut_11'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_character__mutmut_11') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_character__mutmut['xǁSqliteSessionRepoǁget_character__mutmut_12'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_character__mutmut_12') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_character__mutmut['xǁSqliteSessionRepoǁget_character__mutmut_13'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_character__mutmut_13') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_character__mutmut['xǁSqliteSessionRepoǁget_character__mutmut_14'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_character__mutmut_14') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_character__mutmut['xǁSqliteSessionRepoǁget_character__mutmut_15'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_character__mutmut_15') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_character__mutmut['xǁSqliteSessionRepoǁget_character__mutmut_16'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_character__mutmut_16') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_character__mutmut['xǁSqliteSessionRepoǁget_character__mutmut_17'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_character__mutmut_17') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁget_character__mutmut['xǁSqliteSessionRepoǁget_character__mutmut_18'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁget_character__mutmut_18') # type: ignore # mutmut generated

mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_1'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_1') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_2'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_2') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_3'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_3') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_4'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_4') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_5'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_5') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_6'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_6') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_7'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_7') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_8'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_8') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_9'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_9') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_10'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_10') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_11'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_11') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_12'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_12') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_13'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_13') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_14'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_14') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_15'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_15') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_16'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_16') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_17'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_17') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_18'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_18') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_19'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_19') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_20'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_20') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_21'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_21') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_22'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_22') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_23'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_23') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_24'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_24') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_25'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_25') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_26'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_26') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_27'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_27') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_28'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_28') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_29'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_29') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_30'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_30') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_31'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_31') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_32'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_32') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_33'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_33') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_34'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_34') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_35'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_35') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_36'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_36') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_37'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_37') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_38'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_38') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_39'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_39') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_40'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_40') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_41'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_41') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_42'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_42') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_43'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_43') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_44'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_44') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_45'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_45') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_46'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_46') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_47'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_47') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_48'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_48') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_49'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_49') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_50'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_50') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_51'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_51') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_52'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_52') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_53'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_53') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_54'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_54') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_55'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_55') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_56'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_56') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_57'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_57') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_58'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_58') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_59'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_59') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_60'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_60') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_61'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_61') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_62'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_62') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_63'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_63') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_64'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_64') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_65'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_65') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_66'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_66') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_67'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_67') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_68'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_68') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_69'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_69') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_70'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_70') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_71'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_71') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_72'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_72') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_73'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_73') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_74'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_74') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_75'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_75') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_76'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_76') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_77'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_77') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_78'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_78') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_79'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_79') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_80'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_80') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_81'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_81') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_82'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_82') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_83'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_83') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_84'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_84') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_85'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_85') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_86'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_86') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_87'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_87') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_88'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_88') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_89'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_89') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_90'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_90') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_91'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_91') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_92'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_92') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_93'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_93') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_94'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_94') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_95'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_95') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_96'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_96') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_97'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_97') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_98'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_98') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_99'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_99') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_100'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_100') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_101'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_101') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_102'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_102') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_103'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_103') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_104'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_104') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_105'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_105') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_106'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_106') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_107'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_107') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_108'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_108') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_109'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_109') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_110'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_110') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_111'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_111') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_112'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_112') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_113'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_113') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_114'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_114') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_115'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_115') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_116'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_116') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁcommit_mutation__mutmut['xǁSqliteSessionRepoǁcommit_mutation__mutmut_117'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁcommit_mutation__mutmut_117') # type: ignore # mutmut generated

mutants_xǁSqliteSessionRepoǁsave_mutation_result__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁsave_mutation_result__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁsave_mutation_result__mutmut['xǁSqliteSessionRepoǁsave_mutation_result__mutmut_1'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁsave_mutation_result__mutmut_1') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁsave_mutation_result__mutmut['xǁSqliteSessionRepoǁsave_mutation_result__mutmut_2'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁsave_mutation_result__mutmut_2') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁsave_mutation_result__mutmut['xǁSqliteSessionRepoǁsave_mutation_result__mutmut_3'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁsave_mutation_result__mutmut_3') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁsave_mutation_result__mutmut['xǁSqliteSessionRepoǁsave_mutation_result__mutmut_4'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁsave_mutation_result__mutmut_4') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁsave_mutation_result__mutmut['xǁSqliteSessionRepoǁsave_mutation_result__mutmut_5'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁsave_mutation_result__mutmut_5') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁsave_mutation_result__mutmut['xǁSqliteSessionRepoǁsave_mutation_result__mutmut_6'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁsave_mutation_result__mutmut_6') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁsave_mutation_result__mutmut['xǁSqliteSessionRepoǁsave_mutation_result__mutmut_7'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁsave_mutation_result__mutmut_7') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁsave_mutation_result__mutmut['xǁSqliteSessionRepoǁsave_mutation_result__mutmut_8'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁsave_mutation_result__mutmut_8') # type: ignore # mutmut generated

mutants_xǁSqliteSessionRepoǁlist_mutation_audit__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁlist_mutation_audit__mutmut['xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_1'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_1') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁlist_mutation_audit__mutmut['xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_2'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_2') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁlist_mutation_audit__mutmut['xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_3'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_3') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁlist_mutation_audit__mutmut['xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_4'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_4') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁlist_mutation_audit__mutmut['xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_5'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_5') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁlist_mutation_audit__mutmut['xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_6'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_6') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁlist_mutation_audit__mutmut['xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_7'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_7') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁlist_mutation_audit__mutmut['xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_8'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_8') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁlist_mutation_audit__mutmut['xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_9'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_9') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁlist_mutation_audit__mutmut['xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_10'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_10') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁlist_mutation_audit__mutmut['xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_11'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_11') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁlist_mutation_audit__mutmut['xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_12'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_12') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁlist_mutation_audit__mutmut['xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_13'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_13') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁlist_mutation_audit__mutmut['xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_14'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_14') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁlist_mutation_audit__mutmut['xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_15'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_15') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁlist_mutation_audit__mutmut['xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_16'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_16') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁlist_mutation_audit__mutmut['xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_17'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_17') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁlist_mutation_audit__mutmut['xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_18'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_18') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁlist_mutation_audit__mutmut['xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_19'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_19') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁlist_mutation_audit__mutmut['xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_20'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_20') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁlist_mutation_audit__mutmut['xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_21'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_21') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁlist_mutation_audit__mutmut['xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_22'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_22') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁlist_mutation_audit__mutmut['xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_23'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_23') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁlist_mutation_audit__mutmut['xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_24'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_24') # type: ignore # mutmut generated
mutants_xǁSqliteSessionRepoǁlist_mutation_audit__mutmut['xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_25'] = _mutmut_get_class_attribute(SqliteSessionRepo, 'xǁSqliteSessionRepoǁlist_mutation_audit__mutmut_25') # type: ignore # mutmut generated

# app/services/tool_sdk_adapters.py
"""Concrete ToolServices adapters wrapping core services for app/intelligence/tools/."""

from __future__ import annotations

import math
from typing import Any

from app.config import get_settings

from app.intelligence.tools.sdk import (
    ToolError,
    ToolServices,
)
from app.intelligence.workflows import WorkflowSubmission
from app.reference.creature_lookup import CreatureLookupError, find_creature
from app.services.narration_service import (
    ExplicitNarrationFailed,
    NarrationServices,
    NarrationUnavailable,
    NoCommittedTurn,
)
from app.type_defs import InferenceRole


class _InferenceAdapter:
    def __init__(self, inference: Any) -> None:
        self._inference = inference

    def submit_workflow(
        self,
        workflow: str,
        input_data: dict[str, Any],
        *,
        message_id: str | None = None,
        role: InferenceRole = InferenceRole.ADJUDICATION,
    ) -> Any:
        return self._inference.submit_workflow(
            WorkflowSubmission(workflow=workflow, input=input_data),
            message_id=message_id,
            role=role,
        )

    def generate_text(
        self,
        prompt: str,
        *,
        role: InferenceRole,
        message_id: str | None = None,
    ) -> str:
        return self._inference.submit_workflow(
            WorkflowSubmission(
                workflow="plain_chat",
                input={"messages": [{"role": "user", "content": prompt}]},
            ),
            message_id=message_id,
            role=role,
        ).text

    def embed(self, text: str) -> list[float] | None:
        settings = get_settings()
        embedding_model = settings.ollama.embedding_model
        embedding_dimensions = settings.ollama.embedding_dimensions
        if not (embedding_model and text):
            return None
        embed_fn = getattr(self._inference, "embed", None)
        if not callable(embed_fn):
            return None
        try:
            candidate = embed_fn(text, model=embedding_model)
            if (
                isinstance(candidate, list)
                and all(
                    isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(float(v))
                    for v in candidate
                )
                and (embedding_dimensions is None or len(candidate) == embedding_dimensions)
            ):
                return [float(value) for value in candidate]
        except Exception:  # noqa: BLE001  # Embeddings are optional fail-soft enhancements.
            return None
        return None

    def expand_query(self, question: str) -> str | None:
        expand_fn = getattr(self._inference, "expand_query", None)
        if not callable(expand_fn):
            return None
        try:
            return expand_fn(question)
        except Exception:  # noqa: BLE001  # Query expansion is optional fail-soft.
            return None


class _NarrationAdapter:
    def narrate(
        self,
        args: str,
        *,
        context: dict[str, Any],
    ) -> dict[str, Any]:
        services = NarrationServices(context)
        try:
            if args.lower() == "last-turn":
                return services.narrate_last_turn()
            return services.narrate(args)
        except NarrationUnavailable:
            raise ToolError("Narration service is unavailable.") from None
        except NoCommittedTurn:
            raise ToolError("No committed turn is available.") from None
        except ExplicitNarrationFailed:
            raise ToolError("explicit narration failed") from None


class _ReferenceAdapter:
    def __init__(self, reference: dict[str, Any]) -> None:
        self._reference = reference

    def creatures(self) -> list[Any]:
        return list(self._reference.get("creatures") or [])

    def weapons(self) -> list[Any]:
        return list(self._reference.get("weapons") or [])

    def rules(self) -> list[Any]:
        return list(self._reference.get("rules") or [])

    def find_creature(self, name: str, edition: str | None = None) -> Any:
        query = f"{name} {edition}".strip() if edition else name
        try:
            return find_creature(query, self.creatures())
        except CreatureLookupError as exc:
            raise ToolError(str(exc)) from None



class _CombatAdapter:
    """Wraps action-economy and encounter-store combat preflight for /attack."""

    def __init__(self, context: dict[str, Any]) -> None:
        self._economy = context.get("action_economy")
        self._store = context.get("store")
        self._session_id = context.get("session_id")
        self._actor_id = context.get("actor_id")
        self._target_id = context.get("target_id")

    def preflight_attack(self, *, character: Any) -> str | None:
        if self._economy is None:
            return None
        if not isinstance(self._target_id, str) or not self._target_id:
            return None
        if not isinstance(self._session_id, str) or not self._session_id:
            raise ToolError("Session not found.")
        if self._store is None:
            return self._target_id
        encounter = self._store.get_encounter(self._session_id)
        if encounter is None:
            raise ToolError("Target not found.")
        actor_id = self._resolve_combat_actor(encounter, self._target_id)
        self._preview_attack_action(encounter, actor_id, character)
        return self._target_id

    def _resolve_combat_actor(self, encounter: dict[str, Any], target_id: str) -> str:
        if encounter.get("active") is not True:
            raise ToolError("Encounter is not active.")
        participants = encounter.get("participants") or []
        participant_ids = {participant.get("id") for participant in participants}
        if target_id not in participant_ids:
            raise ToolError("Target not found.")
        actor_id = self._actor_id
        if not isinstance(actor_id, str) or not actor_id:
            actor_id = encounter.get("active_participant_id")
        if not isinstance(actor_id, str) or not actor_id or actor_id not in participant_ids:
            raise ToolError("Actor not found.")
        return actor_id

    def _preview_attack_action(
        self,
        encounter: dict[str, Any],
        actor_id: str,
        character: Any,
    ) -> None:
        from app.models.encounter import EncounterState
        from app.schemas.action_economy import ActionEconomyPlan
        from app.services.action_economy.action_economy_transitions import ActionEconomyError

        encounter_model = EncounterState.model_validate(encounter)
        try:
            plan = ActionEconomyPlan(
                actor_id=actor_id,
                ruleset="5.5e",
                steps=[{"kind": "action", "action_id": "attack"}],
            )
            self._economy.preview(
                plan,
                encounter_model,
                character=character,
                resolve=False,
            )
        except (ActionEconomyError, KeyError, ValueError) as exc:
            raise ToolError(str(exc)) from exc


def build_tool_services(context: dict[str, Any]) -> ToolServices:
    """Build a ToolServices bundle from a server-assembled tool context dict."""
    inference = context.get("inference")
    reference = context.get("reference")
    return ToolServices(
        inference=_InferenceAdapter(inference) if inference is not None else None,
        narration=_NarrationAdapter(),
        reference=_ReferenceAdapter(reference if isinstance(reference, dict) else {}),
        combat=_CombatAdapter(context) if context.get("action_economy") is not None else None,
    )

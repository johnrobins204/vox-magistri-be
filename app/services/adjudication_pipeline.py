from __future__ import annotations

from typing import Literal

from pydantic import ValidationError

from app.config import PromptSettings
from app.intelligence.adjudication import (
    parse_adjudicator_output,
    parse_narrator_output,
)
from app.intelligence.prompt_builders import (
    NarratorVoiceParams,
    build_adjudication_narrator_prompt,
    build_adjudication_prompt,
)
from app.schemas.adjudication import (
    AdjudicationOutcome,
    AdjudicationState,
    NarratorOutcome,
)
from app.schemas.adjudication import (
    PipelineResult as SchemaPipelineResult,
)
from app.services.logger import get_logger
from app.type_defs import InferenceService

logger = get_logger(__name__)

Fallback = Literal["adjudicator", "narrator"]


class PipelineResult(SchemaPipelineResult):
    fallbacks: list[Fallback]

    @property
    def metadata(self) -> dict[str, object]:
        return {
            "adjudication": self.adjudication.model_dump(mode="json"),
            "fallbacks": list(self.fallbacks),
        }


class AdjudicationPipeline:
    def __init__(
        self,
        inference: InferenceService,
        enable_adjudication: bool = True,
        voice: NarratorVoiceParams | None = None,
        *,
        prompts: PromptSettings | None = None,
        narrator_voice: NarratorVoiceParams | None = None,
    ):
        if prompts is not None:
            enable_adjudication = bool(prompts.enable_adjudication)

        selected_voice = narrator_voice if narrator_voice is not None else voice
        if selected_voice is None and prompts is not None:
            dm_voice = prompts.dm_voice
            selected_voice = NarratorVoiceParams(
                tone=dm_voice.tone,
                dm_persona=dm_voice.persona,
                verbosity=prompts.verbosity_default,
                sensory_focus=dm_voice.sensory_focus,
                consequence_level=dm_voice.consequence_level,
            )
        self.inference = inference
        self.enable_adjudication = bool(enable_adjudication)
        self.voice = selected_voice

    def _default_voice(self) -> NarratorVoiceParams:
        voice = self.voice
        if isinstance(voice, NarratorVoiceParams):
            return voice
        if voice is not None:
            raise TypeError("voice must be a NarratorVoiceParams")
        return NarratorVoiceParams("neutral", "classic_dm", "normal", "balanced", "moderate")

    @staticmethod
    def _fallback_outcome(state: AdjudicationState) -> AdjudicationOutcome:
        targets: list[str] = []
        for evidence in state.action_evidence[:20]:
            if not isinstance(evidence, dict):
                continue
            for key in ("target_id", "target", "id"):
                value = evidence.get(key)
                if isinstance(value, str) and value and value not in targets:
                    targets.append(value)
                if len(targets) >= 20:
                    break
            if len(targets) >= 20:
                break

        roll_values = [
            evidence for evidence in state.action_evidence[:20] if isinstance(evidence, dict)
        ]
        for evidence in roll_values:
            value = evidence.get("value", evidence.get("roll"))
            dc = evidence.get("dc")
            if isinstance(value, int) and not isinstance(value, bool):
                if isinstance(dc, int) and not isinstance(dc, bool):
                    if value >= dc:
                        return AdjudicationOutcome(
                            outcome="success",
                            reason="Bounded evidence meets the action threshold.",
                            targets=targets,
                            consequences=[],
                            notes="Bounded action evidence resolved the roll.",
                        )
                    return AdjudicationOutcome(
                        outcome="fail",
                        reason="Bounded evidence does not meet the action threshold.",
                        targets=targets,
                        consequences=[],
                        notes="Bounded action evidence resolved the roll.",
                    )

        if roll_values:
            return AdjudicationOutcome(
                outcome="partial",
                reason="Bounded evidence is insufficient for a definitive adjudication.",
                targets=targets,
                consequences=[],
                notes="Only bounded fallback evidence was available.",
            )
        return AdjudicationOutcome(
            outcome="partial",
            reason="No bounded action evidence is available.",
            targets=targets,
            consequences=[],
            notes="Only bounded fallback evidence was available.",
        )

    @staticmethod
    def _fallback_narration(outcome: AdjudicationOutcome) -> NarratorOutcome:
        if outcome.outcome == "success":
            prefix = "Success"
        elif outcome.outcome == "fail":
            prefix = "Failure"
        else:
            prefix = "Partial"
        reason = outcome.reason.strip() if outcome.reason else "The action resolves."
        return NarratorOutcome(narration=f"{prefix}: {reason}")

    def run(
        self,
        state: AdjudicationState,
        voice: NarratorVoiceParams | None = None,
    ) -> PipelineResult:
        if not isinstance(state, AdjudicationState):
            raise TypeError("state must be an AdjudicationState")

        fallbacks: list[Fallback] = []
        player_intent = state.player_intent if isinstance(state.player_intent, dict) else {}
        narration_contract = player_intent.get("narration_contract")
        if self.enable_adjudication:
            try:
                adjudicator_text = self.inference.generate(build_adjudication_prompt(state))
                outcome = parse_adjudicator_output(adjudicator_text)
            except (
                RuntimeError,
                TimeoutError,
                ConnectionError,
                OSError,
                ValueError,
                ValidationError,
            ):
                logger.warning(
                    "adjudication_pipeline.fallback",
                    extra={"stage": "adjudicator", "fallback_count": 1},
                )
                fallbacks.append("adjudicator")
                outcome = self._fallback_outcome(state)
        else:
            fallbacks.append("adjudicator")
            outcome = self._fallback_outcome(state)

        selected_voice = voice if voice is not None else self._default_voice()
        if not isinstance(selected_voice, NarratorVoiceParams):
            raise TypeError("voice must be a NarratorVoiceParams")

        try:
            if narration_contract == "legacy":
                narration_state = state.model_copy(
                    update={
                        "player_intent": {
                            **player_intent,
                            "adjudicator_fallback": "adjudicator" in fallbacks,
                        }
                    }
                )
                narrator_text = self.inference.generate(
                    build_adjudication_narrator_prompt(outcome, narration_state, selected_voice)
                )
                try:
                    narrator = parse_narrator_output(narrator_text)
                except (ValueError, ValidationError):
                    if not isinstance(narrator_text, str) or not narrator_text.strip():
                        raise
                    narrator = NarratorOutcome(narration=narrator_text.strip())
            else:
                narrator_text = self.inference.generate(
                    build_adjudication_narrator_prompt(outcome, state, selected_voice)
                )
                narrator = parse_narrator_output(narrator_text)
        except (RuntimeError, TimeoutError, ConnectionError, OSError, ValueError, ValidationError):
            logger.warning(
                "adjudication_pipeline.fallback",
                extra={"stage": "narrator", "fallback_count": 1},
            )
            fallbacks.append("narrator")
            narrator = self._fallback_narration(outcome)

        return PipelineResult(
            adjudication=outcome.model_copy(deep=True),
            narrator=narrator.model_copy(deep=True),
            fallbacks=list(fallbacks),
        )


__all__ = ["AdjudicationPipeline", "PipelineResult"]

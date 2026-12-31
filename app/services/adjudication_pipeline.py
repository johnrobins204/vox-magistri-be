from __future__ import annotations

from collections.abc import Callable
from dataclasses import asdict
from typing import Literal, Protocol

from pydantic import BaseModel, ConfigDict, Field

from app.config import PromptSettings
from app.constants import BUDGETS
from app.intelligence.adjudication import (
    parse_adjudicator_output,
    parse_narrator_output,
)
from app.intelligence.prompts import (
    build_adjudication_narrator_prompt,
    build_adjudication_prompt,
)
from app.intelligence.voice_configs.voice_types import (
    VoiceFormat,
    VoiceParams,
    VoiceRole,
    VoiceStyle,
)
from app.intelligence.workflows.contracts import WorkflowSubmission
from app.schemas.adjudication import (
    AdjudicationOutcome,
    AdjudicationState,
    NarratorOutcome,
)
from app.schemas.adjudication import (
    PipelineResult as SchemaPipelineResult,
)
from app.services.logger import get_logger
from app.type_defs import InferenceRole, InferenceService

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


class _WorkflowContract(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)


class VoiceContract(_WorkflowContract):
    tone: str
    dm_persona: str
    verbosity: str
    sensory_focus: str
    consequence_level: str
    voice_prompt: str = ""
    role: VoiceRole | None = None
    style: VoiceStyle | None = None
    fmt: VoiceFormat | None = None
    forbidden: tuple[str, ...] = ()

    @classmethod
    def from_params(cls, value: VoiceParams) -> VoiceContract:
        return cls.model_validate(asdict(value))

    def to_params(self) -> VoiceParams:
        return VoiceParams(**self.model_dump())


class AdjudicationWorkflowInput(_WorkflowContract):
    state: AdjudicationState
    voice: VoiceContract
    enable_adjudication: bool = True


class AdjudicationStepOutput(_WorkflowContract):
    state: AdjudicationState
    voice: VoiceContract
    adjudication: AdjudicationOutcome
    fallbacks: list[Fallback] = Field(default_factory=list)


class WorkflowChatProvider(Protocol):
    def chat(
        self,
        messages: list[dict[str, str]],
        emit_token: Callable[[str], None],
        *,
        role: InferenceRole,
    ) -> str: ...


def _extract_evidence_targets(evidence_dicts: list[dict[str, object]]) -> list[str]:
    targets: list[str] = []
    for evidence in evidence_dicts:
        for key in ("target_id", "target", "id"):
            value = evidence.get(key)
            if isinstance(value, str) and value and value not in targets:
                targets.append(value)
            if len(targets) >= BUDGETS.max_adjudication_targets:
                return targets
    return targets


def _resolve_evidence_outcome(
    evidence_dicts: list[dict[str, object]],
    targets: list[str],
) -> AdjudicationOutcome:
    for evidence in evidence_dicts:
        value = evidence.get("value", evidence.get("roll"))
        dc = evidence.get("dc")
        valid_pair = (
            isinstance(value, int)
            and not isinstance(value, bool)
            and isinstance(dc, int)
            and not isinstance(dc, bool)
        )
        if valid_pair:
            passed = value >= dc
            return AdjudicationOutcome(
                outcome="success" if passed else "fail",
                reason=(
                    "Bounded evidence meets the action threshold."
                    if passed
                    else "Bounded evidence does not meet the action threshold."
                ),
                targets=targets,
                consequences=[],
                notes="Bounded action evidence resolved the roll.",
            )
    if evidence_dicts:
        return AdjudicationOutcome(
            outcome="partial",
            reason="Bounded evidence is insufficient for a definitive adjudication.",
            targets=targets,
            consequences=[],
            notes="Only bounded fallback evidence was available.",
        )
    return AdjudicationOutcome(
        outcome="partial",
        reason="No bounded roll or outcome evidence was available.",
        targets=targets,
        consequences=[],
        notes="Fallback adjudication produced no deterministic outcome.",
    )


def _fallback_outcome(state: AdjudicationState) -> AdjudicationOutcome:
    evidence_dicts = [
        evidence for evidence in state.action_evidence[:20] if isinstance(evidence, dict)
    ]
    targets = _extract_evidence_targets(evidence_dicts)
    return _resolve_evidence_outcome(evidence_dicts, targets)


def _fallback_narration(outcome: AdjudicationOutcome) -> NarratorOutcome:
    if outcome.outcome == "success":
        prefix = "Success"
    elif outcome.outcome == "fail":
        prefix = "Failure"
    else:
        prefix = "Partial"
    reason = outcome.reason.strip() if outcome.reason else "The action resolves."
    return NarratorOutcome(narration=f"{prefix}: {reason}")


def _adjudication_step(
    value: BaseModel,
    provider: WorkflowChatProvider,
    _emit_token: Callable[[str], None],
    role: InferenceRole,
) -> AdjudicationStepOutput:
    step_input = AdjudicationWorkflowInput.model_validate(value)
    if not step_input.enable_adjudication:
        return AdjudicationStepOutput(
            state=step_input.state,
            voice=step_input.voice,
            adjudication=_fallback_outcome(step_input.state),
            fallbacks=["adjudicator"],
        )
    text = provider.chat(
        [{"role": "user", "content": build_adjudication_prompt(step_input.state)}],
        lambda _token: None,
        role=role,
    )
    return AdjudicationStepOutput(
        state=step_input.state,
        voice=step_input.voice,
        adjudication=parse_adjudicator_output(text),
        fallbacks=[],
    )


def _adjudication_fallback(
    value: BaseModel,
    _error: Exception,
) -> AdjudicationStepOutput:
    step_input = AdjudicationWorkflowInput.model_validate(value)
    return AdjudicationStepOutput(
        state=step_input.state,
        voice=step_input.voice,
        adjudication=_fallback_outcome(step_input.state),
        fallbacks=["adjudicator"],
    )


def _narration_step(
    value: BaseModel,
    provider: WorkflowChatProvider,
    emit_token: Callable[[str], None],
    role: InferenceRole,
) -> PipelineResult:
    step_input = AdjudicationStepOutput.model_validate(value)
    state = step_input.state
    player_intent = state.player_intent if isinstance(state.player_intent, dict) else {}
    if player_intent.get("narration_contract") == "legacy":
        state = state.model_copy(
            update={
                "player_intent": {
                    **player_intent,
                    "adjudicator_fallback": "adjudicator" in step_input.fallbacks,
                }
            }
        )
    prompt = build_adjudication_narrator_prompt(
        step_input.adjudication,
        state,
        step_input.voice.to_params(),
    )
    text = provider.chat(
        [{"role": "user", "content": prompt}],
        lambda _token: None,
        role=role,
    )
    try:
        narrator = parse_narrator_output(text)
    except ValueError:
        if player_intent.get("narration_contract") != "legacy":
            raise
        if not isinstance(text, str) or not text.strip():
            raise
        narrator = NarratorOutcome(narration=text.strip())
    emit_token(narrator.narration)
    return PipelineResult(
        adjudication=step_input.adjudication.model_copy(deep=True),
        narrator=narrator.model_copy(deep=True),
        fallbacks=list(step_input.fallbacks),
    )


def _narration_fallback(
    value: BaseModel,
    _error: Exception,
) -> PipelineResult:
    step_input = AdjudicationStepOutput.model_validate(value)
    return PipelineResult(
        adjudication=step_input.adjudication.model_copy(deep=True),
        narrator=_fallback_narration(step_input.adjudication),
        fallbacks=[*step_input.fallbacks, "narrator"],
    )


class AdjudicationPipeline:
    def __init__(
        self,
        inference: InferenceService,
        enable_adjudication: bool = True,
        voice: VoiceParams | None = None,
        *,
        prompts: PromptSettings | None = None,
        narrator_voice: VoiceParams | None = None,
    ):
        if prompts is not None:
            enable_adjudication = bool(prompts.enable_adjudication)

        selected_voice = narrator_voice if narrator_voice is not None else voice
        if selected_voice is None and prompts is not None:
            dm_voice = prompts.dm_voice
            selected_voice = VoiceParams(
                tone=dm_voice.tone,
                dm_persona=dm_voice.persona,
                verbosity=prompts.verbosity_default,
                sensory_focus=dm_voice.sensory_focus,
                consequence_level=dm_voice.consequence_level,
            )
        self.inference = inference
        self.enable_adjudication = bool(enable_adjudication)
        self.voice = selected_voice
        self.message_id: str | None = None

    def _default_voice(self) -> VoiceParams:
        voice = self.voice
        if isinstance(voice, VoiceParams):
            return voice
        if voice is not None:
            raise TypeError("voice must be a VoiceParams")
        return VoiceParams("neutral", "classic_dm", "normal", "balanced", "moderate")

    def run(
        self,
        state: AdjudicationState,
        voice: VoiceParams | None = None,
    ) -> PipelineResult:
        if not isinstance(state, AdjudicationState):
            raise TypeError("state must be an AdjudicationState")

        selected_voice = voice if voice is not None else self._default_voice()
        if not isinstance(selected_voice, VoiceParams):
            raise TypeError("voice must be a VoiceParams")
        output = self.inference.submit_workflow(
            WorkflowSubmission(
                workflow="adjudication_narration",
                input=AdjudicationWorkflowInput(
                    state=state,
                    voice=VoiceContract.from_params(selected_voice),
                    enable_adjudication=self.enable_adjudication,
                ).model_dump(mode="json"),
            ),
            message_id=self.message_id,
        )
        result = PipelineResult.model_validate(output)
        for fallback in result.fallbacks:
            logger.warning(
                "adjudication_pipeline.fallback",
                extra={"stage": fallback, "fallback_count": 1},
            )
        return result.model_copy(deep=True)


__all__ = [
    "AdjudicationPipeline",
    "AdjudicationStepOutput",
    "AdjudicationWorkflowInput",
    "PipelineResult",
    "_adjudication_fallback",
    "_adjudication_step",
    "_narration_fallback",
    "_narration_step",
]

from __future__ import annotations

from typing import Literal

from pydantic import Field

from app.intelligence.adjudication import (
    parse_adjudicator_output,
    parse_narrator_output,
    proposed_character_mutations,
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
    ProposedCharacterConsequence,
)
from app.schemas.adjudication import (
    PipelineResult as SchemaPipelineResult,
)
from app.services.logger import get_logger

logger = get_logger(__name__)

Fallback = Literal["adjudicator", "narrator"]


class PipelineResult(SchemaPipelineResult):
    fallbacks: list[Fallback]
    proposed_character_consequences: list[ProposedCharacterConsequence] = Field(
        default_factory=list
    )
    proposed_character_mutations: list[dict[str, object]] = Field(default_factory=list)

    @property
    def metadata(self) -> dict[str, object]:
        return {
            "adjudication": self.adjudication.model_dump(mode="json"),
            "fallbacks": list(self.fallbacks),
            "proposed_character_consequences": [
                item.model_copy(deep=True).model_dump(mode="json")
                for item in self.proposed_character_consequences
            ],
            "proposed_character_mutations": [
                dict(item) for item in self.proposed_character_mutations
            ],
        }


class AdjudicationPipeline:
    def __init__(
        self,
        inference,
        enable_adjudication: bool | object = True,
        voice: NarratorVoiceParams | dict[str, str] | None = None,
        *,
        prompts=None,
        settings=None,
        narrator_voice=None,
    ):
        if prompts is None and settings is not None:
            prompts = getattr(settings, "prompts", settings)
        if hasattr(prompts, "enable_adjudication"):
            enable_adjudication = bool(prompts.enable_adjudication)
        elif isinstance(prompts, dict) and "enable_adjudication" in prompts:
            enable_adjudication = bool(prompts["enable_adjudication"])
        elif hasattr(enable_adjudication, "enable_adjudication"):
            enable_adjudication = bool(enable_adjudication.enable_adjudication)
        elif isinstance(enable_adjudication, dict):
            enable_adjudication = bool(enable_adjudication.get("enable_adjudication", True))

        selected_voice = narrator_voice if narrator_voice is not None else voice
        if selected_voice is None and prompts is not None:
            dm_voice = getattr(prompts, "dm_voice", None)
            if dm_voice is not None:
                selected_voice = dm_voice
        self.inference = inference
        self.enable_adjudication = bool(enable_adjudication)
        self.voice = selected_voice

    def _default_voice(self) -> NarratorVoiceParams:
        voice = self.voice
        if isinstance(voice, NarratorVoiceParams):
            return voice
        if isinstance(voice, dict):
            return NarratorVoiceParams(
                tone=str(voice.get("tone", "neutral")),
                dm_persona=str(voice.get("persona", voice.get("dm_persona", "classic_dm"))),
                verbosity=str(voice.get("verbosity", "normal")),
                sensory_focus=str(voice.get("sensory_focus", "balanced")),
                consequence_level=str(voice.get("consequence_level", "moderate")),
            )
        if voice is not None:
            return NarratorVoiceParams(
                tone=str(getattr(voice, "tone", "neutral")),
                dm_persona=str(
                    getattr(voice, "persona", getattr(voice, "dm_persona", "classic_dm"))
                ),
                verbosity=str(getattr(voice, "verbosity", "normal")),
                sensory_focus=str(getattr(voice, "sensory_focus", "balanced")),
                consequence_level=str(getattr(voice, "consequence_level", "moderate")),
            )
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
        voice: NarratorVoiceParams | dict[str, str] | None = None,
    ) -> PipelineResult:
        if not isinstance(state, AdjudicationState):
            raise TypeError("state must be an AdjudicationState")

        fallbacks: list[Fallback] = []
        if self.enable_adjudication:
            try:
                adjudicator_text = self.inference.generate(build_adjudication_prompt(state))
                outcome = parse_adjudicator_output(adjudicator_text)
            except Exception:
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
        if isinstance(selected_voice, dict):
            selected_voice = NarratorVoiceParams(
                tone=str(selected_voice.get("tone", "neutral")),
                dm_persona=str(
                    selected_voice.get("persona", selected_voice.get("dm_persona", "classic_dm"))
                ),
                verbosity=str(selected_voice.get("verbosity", "normal")),
                sensory_focus=str(selected_voice.get("sensory_focus", "balanced")),
                consequence_level=str(selected_voice.get("consequence_level", "moderate")),
            )

        try:
            narrator_text = self.inference.generate(
                build_adjudication_narrator_prompt(outcome, state, selected_voice)
            )
            narrator = parse_narrator_output(narrator_text)
        except Exception:
            logger.warning(
                "adjudication_pipeline.fallback",
                extra={"stage": "narrator", "fallback_count": 1},
            )
            fallbacks.append("narrator")
            narrator = self._fallback_narration(outcome)

        mutation_proposals = proposed_character_mutations(outcome)
        return PipelineResult(
            adjudication=outcome.model_copy(deep=True),
            narrator=narrator.model_copy(deep=True),
            fallbacks=list(fallbacks),
            proposed_character_consequences=[],
            proposed_character_mutations=mutation_proposals,
        )


__all__ = ["AdjudicationPipeline", "PipelineResult"]

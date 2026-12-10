from __future__ import annotations

import json
import re
from typing import Any

from app.intelligence.turn_plan import PlanningError, parse_turn_plan_output
from app.schemas.turn_plan import TurnPlanLookup, TurnPlanProposal
from app.services.logger import get_logger
from app.type_defs import InferenceService, ToolServiceProtocol

MAX_INTENT_CHARS = 4000
MAX_LOOKUP_CHARS = 2000
MAX_LOOKUP_QUERY_CHARS = 200
logger = get_logger(__name__)


class TurnPlanGuide:
    """Strict intent-to-draft-plan boundary; no store or mechanics access."""

    def __init__(
        self,
        inference: InferenceService | None,
        rules_lookup: ToolServiceProtocol | None = None,
    ) -> None:
        self.inference = inference
        self.rules_lookup = rules_lookup

    def plan(self, intent: str) -> TurnPlanProposal:
        if not isinstance(intent, str) or not intent.strip():
            return self._fallback("Intent is empty. Retry with a clear, bounded intent.")
        intent = intent.strip()
        if len(intent) > MAX_INTENT_CHARS:
            return self._fallback(
                "Intent is too long. Retry with a shorter intent of at most "
                f"{MAX_INTENT_CHARS} characters."
            )
        if self.inference is None:
            return self._fallback("Planner is unavailable. Retry with the model service restored.")

        lookup_markers: TurnPlanLookup | None = None
        lookup_query = self._approved_rules_query(intent)
        lookup_text = ""
        if lookup_query is not None and self.rules_lookup is not None:
            try:
                lookup = self._invoke_rules_lookup(lookup_query)
                lookup_text = lookup["text"]
                lookup_markers = TurnPlanLookup(
                    query=lookup_query,
                    text=lookup_text,
                    rule_ids=lookup["rule_ids"],
                )
            except Exception:
                logger.exception("turn plan rules lookup failed")
                return self._fallback(
                    "The rules lookup could not run. Retry the intent after the service is restored."
                )

        prompt = self._build_prompt(intent, lookup_text)
        try:
            output = self.inference.generate(prompt)
        except Exception:
            logger.exception("turn planner model failed")
            return self._fallback(
                "The planner model could not run. Retry the intent.",
                lookup=lookup_markers,
            )
        if not isinstance(output, str):
            return self._fallback(
                "The planner model returned an invalid response. Retry the intent.",
                lookup=lookup_markers,
            )

        try:
            proposal = parse_turn_plan_output(output)
        except PlanningError:
            logger.warning("turn planner model returned malformed output")
            return self._fallback(
                "The planner model returned an invalid plan. Retry the intent.",
                lookup=lookup_markers,
            )
        if lookup_markers is not None:
            return TurnPlanProposal(
                explanation=proposal.explanation,
                plan=proposal.plan,
                retryable=proposal.retryable,
                lookup=lookup_markers,
            )
        return proposal

    def _approved_rules_query(self, intent: str) -> str | None:
        match = re.match(r"^/rules(?:\s+|$)(.+)$", intent, re.DOTALL)
        if match is None:
            return None
        query = re.split(r"\s*(?:,|\band\b|\bthen\b)\s*", match.group(1).strip(), maxsplit=1)[0]
        query = query.strip()
        if not query:
            return None
        return query[:MAX_LOOKUP_QUERY_CHARS]

    def _invoke_rules_lookup(self, query: str) -> dict[str, Any]:
        if self.rules_lookup is None:
            raise TypeError("rules lookup is unavailable")
        result = self.rules_lookup.invoke("rules", query)

        if isinstance(result, str):
            text = result
            rule_ids: list[str] = []
        elif isinstance(result, dict):
            text = result.get("text")
            meta = result.get("meta")
            ids = meta.get("rule_ids") if isinstance(meta, dict) else None
            rule_ids = [str(value) for value in ids[:20]] if isinstance(ids, list) else []
        else:
            text = None
        if not isinstance(text, str):
            raise TypeError("rules lookup returned no text")
        return {
            "text": text.strip()[:MAX_LOOKUP_CHARS],
            "rule_ids": rule_ids,
        }

    def _build_prompt(self, intent: str, lookup_text: str) -> str:
        payload: dict[str, Any] = {
            "intent": intent[:MAX_INTENT_CHARS],
            "ruleset": "5.5e",
            "task": "Return exactly one fenced JSON object for TurnPlanProposal.",
            "plan_shape": {
                "actor_id": "player",
                "ruleset": "5.5e",
                "steps": [
                    "move|action|bonus|reaction|check|save|cast|resource|end-turn",
                ],
            },
        }
        if lookup_text:
            payload["rules_lookup"] = lookup_text[:MAX_LOOKUP_CHARS]
        return (
            "Create a bounded child turn plan. Do not compute costs, rolls, "
            "resource balances, or effects. Use only the accepted step kinds and "
            "5.5e ruleset. Rules lookup text is read-only context.\n"
            + json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
        )

    def _fallback(
        self,
        explanation: str,
        lookup: TurnPlanLookup | None = None,
    ) -> TurnPlanProposal:
        return TurnPlanProposal(
            explanation=explanation[:500],
            plan=None,
            retryable=True,
            lookup=lookup,
        )

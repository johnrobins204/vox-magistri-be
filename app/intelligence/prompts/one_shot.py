from __future__ import annotations

import json
import math
from collections.abc import Mapping, Sequence

from pydantic import BaseModel

from app.intelligence.voice_configs.voice_types import VoiceParams
from app.models.character import Character

_PROMPT_COLLECTION_LIMIT = 20
_PROMPT_SERIALIZATION_DEPTH = 8


def _mapping_payload(value: object, *, empty_on_invalid: bool) -> Mapping[object, object]:
    if isinstance(value, BaseModel):
        payload = value.model_dump(mode="json")
    elif isinstance(value, Mapping):
        payload = value
    elif empty_on_invalid:
        payload = {}
    else:
        payload = dict(value)  # type: ignore[arg-type]
    return payload


def _safe_prompt_json(value: object) -> str:
    def safe(item: object, depth: int, active: set[int]) -> object:
        if depth > _PROMPT_SERIALIZATION_DEPTH:
            return None
        if item is None or isinstance(item, str | bool | int):
            return item
        if isinstance(item, float):
            return item if math.isfinite(item) else None
        result: object = None
        if isinstance(item, Sequence) and not isinstance(item, str | bytes | bytearray):
            item_id = id(item)
            if item_id not in active:
                active.add(item_id)
                try:
                    result = [
                        safe(entry, depth + 1, active) for entry in item[:_PROMPT_COLLECTION_LIMIT]
                    ]
                finally:
                    active.remove(item_id)
        elif isinstance(item, Mapping):
            item_id = id(item)
            if item_id not in active:
                active.add(item_id)
                try:
                    entries = sorted(
                        ((key, entry) for key, entry in item.items() if isinstance(key, str)),
                        key=lambda pair: pair[0],
                    )[:_PROMPT_COLLECTION_LIMIT]
                    result = {key: safe(entry, depth + 1, active) for key, entry in entries}
                finally:
                    active.remove(item_id)
        return result

    return json.dumps(
        safe(value, 0, set()),
        allow_nan=False,
        separators=(",", ":"),
        sort_keys=True,
    )


def build_adjudication_prompt(state: object) -> str:
    """Build the strict fenced-JSON prompt for the adjudicator stage."""
    payload = _mapping_payload(state, empty_on_invalid=True)

    json_payload = _safe_prompt_json(payload)
    game_state = dict(payload)
    intent = game_state.pop("player_intent", {})
    if isinstance(intent, Mapping):
        game_state.update(
            {key: value for key, value in intent.items() if key != "narration_contract"}
        )
    if "prompt" in game_state:
        game_state["last_action"] = game_state.pop("prompt")
    schema = (
        '{"outcome":"success"|"fail"|"partial","reason":string,"targets":[string],'
        '"consequences":[{"type":string,"target":string|null,"value":number|null,'
        '"detail":string|null}],"notes":string|null}'
    )
    return "\n\n".join(
        [
            "SYSTEM: You are the mechanical adjudicator. Judge only bounded state and action evidence.",
            f"GAME_STATE:{_safe_prompt_json(game_state)}",
            f"ADJUDICATION_STATE:{json_payload}",
            "OUTPUT: Return exactly one fenced JSON object. No prose before or after.",
            "FENCE: ```json",
            "SCHEMA: " + schema,
            "CLOSED RULE: Do not add fields, mutate state, propose tools, or invent entities.",
        ]
    )


def build_adjudication_narrator_prompt(
    outcome: object,
    state: object,
    voice: VoiceParams,
) -> str:
    """Build the strict fenced-JSON prompt for the narrator stage."""
    outcome_payload = _mapping_payload(outcome, empty_on_invalid=False)
    state_payload = _mapping_payload(state, empty_on_invalid=False)
    voice_payload = {
        "tone": getattr(voice, "tone", "neutral"),
        "persona": getattr(voice, "dm_persona", "classic_dm"),
        "verbosity": getattr(voice, "verbosity", "normal"),
        "sensory_focus": getattr(voice, "sensory_focus", "balanced"),
        "consequence_level": getattr(voice, "consequence_level", "moderate"),
    }
    intent = state_payload.get("player_intent")
    intent = intent if isinstance(intent, Mapping) else {}
    raw_player_intent = state_payload.get("prompt")
    player_intent = raw_player_intent.strip() if isinstance(raw_player_intent, str) else ""
    mechanical_output = (
        "No mechanical adjudication required."
        if intent.get("adjudicator_fallback")
        else _safe_prompt_json(outcome_payload)
    )
    compatibility_lines = [
        f"MECHANICAL_OUTCOME:{mechanical_output}",
        f"PLAYER_INTENT:{player_intent or 'None'}",
    ]
    if intent.get("narration_contract") == "last-turn":
        canonical_context = intent.get("canonical_narrative")
        last_turn_context = {
            "committed_turn": (
                state_payload.get("committed_turn")
                if isinstance(state_payload.get("committed_turn"), Mapping)
                else {}
            ),
            "canonical_narrative": (
                canonical_context if isinstance(canonical_context, list) else []
            ),
        }
        compatibility_lines = [
            "COMMITTED_TURN_AND_CANON_CONTEXT:" + _safe_prompt_json(last_turn_context),
            f"VALIDATED_MECHANICAL_OUTCOME:{_safe_prompt_json(outcome_payload)}",
            f"PLAYER_INTENT:{player_intent or 'Narrate the latest committed turn.'}",
        ]
    return "\n\n".join(
        [
            "SYSTEM: You are the Dungeon Master narrator.",
            "VALIDATED_ADJUDICATION:" + _safe_prompt_json(outcome_payload),
            "BOUNDED_STATE:" + _safe_prompt_json(state_payload),
            "VOICE:" + _safe_prompt_json(voice_payload),
            *compatibility_lines,
            "OUTPUT: Return exactly one fenced JSON object containing only narration.",
            "FENCE: ```json",
            'SCHEMA: {"narration":string}',
            "CLOSED RULE: Use only the validated outcome and bounded state; do not decide mechanics.",
        ]
    )


def build_narrator_prompt(
    adjudicator_output: str, params: VoiceParams, player_intent: str | None = None
) -> str:
    """Build a compact narrator prompt from adjudicator output."""
    voice_block = (
        f"TONE:{params.tone}|PERSONA:{params.dm_persona}|VERBOSITY:{params.verbosity}|"
        f"SENSE:{params.sensory_focus}|CONSEQ:{params.consequence_level}"
    )
    example = (
        "EXAMPLE_IN: intent='I want to look around' | mechanical='You detect a hidden door to the north.'\n"
        "EXAMPLE_OUT: You notice a faint draft from the north wall; the stone there is slightly cooler, "
        "and a hairline seam runs vertical—someone has hidden a door here."
    )
    directives = (
        "DIRECTIVES:\n- Output a single narrative paragraph in second person; begin immediately.\n"
        "- Do not mention dice, mechanics, or preambles.\n- Use the voice parameters and match verbosity."
    )
    parts = [
        "SYS: You are an expert Dungeon Master. Translate mechanical outcomes into immediate D&D narration.",
        f"VOICE:{voice_block}",
        f"MECHANICAL_OUTCOME:{adjudicator_output.strip()}",
        f"PLAYER_INTENT:{(player_intent or '').strip() or 'None'}",
        example,
        directives,
    ]
    return "\n\n".join(parts)


RULES_DIRECTIVES_GROUNDED = "\n".join(
    [
        "DIRECTIVES:",
        "- Answer as a D&D rules referee in plain language, using the rules excerpts above.",
        "- Name the rule you rely on and give the answer first.",
        "- If the excerpts do not answer the question, say so instead of guessing.",
        "- Do not narrate, role-play or describe the scene.",
    ]
)

RULES_DIRECTIVES_TRAINING = "\n".join(
    [
        "DIRECTIVES:",
        "- Answer as a D&D 5e rules referee in plain language, from your general knowledge of the "
        "rules.",
        "- Give the answer first, then the rule name if you know it.",
        "- If you are not sure, say so instead of guessing.",
        "- Do not narrate, role-play or describe the scene.",
    ]
)

_RULES_EDITION_LABELS = {"5e": "SRD 5.1 (2014)", "5.5e": "SRD 5.2 (2024)"}


def build_rules_prompt(question: str, excerpts: Sequence[Mapping[str, str | None]]) -> str:
    """Build a one-shot grounded or training rules consultation prompt."""
    text_question = f"QUESTION: {question.strip()}"
    if not excerpts:
        return "\n\n".join([text_question, RULES_DIRECTIVES_TRAINING])
    blocks = []
    for index, excerpt in enumerate(excerpts, start=1):
        label = _RULES_EDITION_LABELS.get(excerpt["edition"] or "", "edition unknown")
        blocks.append(f"[{index}] {excerpt['name']} ({label})\n{excerpt['text']}")
    excerpts_block = "RULES EXCERPTS (SRD):\n\n" + "\n\n".join(blocks)
    return "\n\n".join([excerpts_block, text_question, RULES_DIRECTIVES_GROUNDED])


MONSTER_DIRECTIVES_TRAINING = "\n".join(
    [
        "DIRECTIVES:",
        "- Give a D&D 5e stat block for the monster above, in plain text, from your general "
        "knowledge: AC, HP, speed, ability scores, skills, senses, languages, CR, and its traits, "
        "actions, reactions and legendary actions where it has them.",
        "- If you do not know this monster, say so plainly instead of inventing a stat block.",
        "- Do not narrate, role-play or describe the scene.",
    ]
)


def build_monster_prompt(name: str) -> str:
    """Build a one-shot monster training prompt."""
    return f"MONSTER: {name.strip()}\n\n" + MONSTER_DIRECTIVES_TRAINING


def build_campaign_prompt_suggestion_prompt(
    brief: str | None,
    character: Character | None,
    entities: Sequence[Mapping[str, object]],
) -> str:
    """Build the closed campaign-prompt suggestion action."""
    sections = [
        "Write only a reusable campaign premise suitable for a campaign setup prompt.",
        "Do not create a session, choose a starting scene, or add an action.",
    ]
    if brief:
        sections.append(f"Brief:\n{brief.strip()}")
    if character is not None:
        typed_character = Character.model_validate(character)
        payload = typed_character.model_dump(mode="json", exclude_none=True)
        sections.append("Hero:\n" + _safe_prompt_json(payload))
    if entities:
        lines = []
        for entity in entities:
            line = (
                f"id={entity.get('id')}; kind={entity.get('kind')}; "
                f"name={entity.get('name')}; "
                f"aliases={json.dumps(entity.get('aliases') or [], ensure_ascii=False)}; "
                f"notes={entity.get('notes') or ''}; status={entity.get('status')}"
            )
            lines.append(line)
        sections.append("Selected canon entities (in input order):\n" + "\n".join(lines))
    sections.append(
        "Respond with one concise premise of at most 8,000 characters. "
        "Return only the premise text."
    )
    return "\n\n".join(sections)

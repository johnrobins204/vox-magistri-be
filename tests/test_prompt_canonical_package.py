"""Facade and format characterization for SPEC-0059."""

from copy import deepcopy
from pathlib import Path
from types import MappingProxyType

from pydantic import BaseModel

from app.config import Settings
from app.intelligence.prompts import (
    CampaignContext,
    NarratorVoiceParams,
    ToolGuideEntry,
    build_adjudication_narrator_prompt,
    build_adjudication_prompt,
    build_campaign_prompt_suggestion_prompt,
    build_campaign_system_section,
    build_character_section,
    build_chat_messages,
    build_compact_world_guidance_prompt,
    build_encounter_section,
    build_final_chat_messages,
    build_monster_prompt,
    build_narrator_prompt,
    build_recap_section,
    build_rules_prompt,
    build_session_prompt,
    build_sidechat_system_prompt,
    build_system_prompt,
    build_tool_guide,
    build_tool_intent_prompt,
    build_world_guidance_prompt,
    build_world_section,
)
from app.intelligence.tool_schema import ParameterSpec, ToolSchema


def test_chat_facade_exports_one_canonical_implementation():
    from app.intelligence import prompts
    from app.intelligence.voice_config import load_voice_configs

    supported = [
        "DM_ROLE_PROMPT",
        "SIDECHAT_ROLE_PROMPT",
        "NarratorVoiceParams",
        "ToolGuideEntry",
        "build_bounded_canon_narrative_context",
        "build_campaign_system_section",
        "build_character_section",
        "build_chat_messages",
        "build_encounter_section",
        "build_final_chat_messages",
        "build_recap_section",
        "build_sidechat_system_prompt",
        "build_system_prompt",
        "build_tool_guide",
        "build_world_section",
        "pack_recap_turns",
        "select_recap_turns",
        "select_world_entities",
    ]
    for name in supported:
        assert hasattr(prompts, name)
    assert callable(load_voice_configs)


def test_one_shot_facade_exports_one_canonical_implementation():
    from app.intelligence import prompts

    supported = [
        "MONSTER_DIRECTIVES_TRAINING",
        "RULES_DIRECTIVES_GROUNDED",
        "RULES_DIRECTIVES_TRAINING",
        "build_adjudication_narrator_prompt",
        "build_adjudication_prompt",
        "build_campaign_prompt_suggestion_prompt",
        "build_monster_prompt",
        "build_narrator_prompt",
        "build_rules_prompt",
    ]
    for name in supported:
        assert hasattr(prompts, name)


def test_prompt_facade_exports_exact_supported_allowlist():
    from app.intelligence import prompts

    assert set(prompts.__all__) == {
        "CampaignContext",
        "DM_ROLE_PROMPT",
        "MONSTER_DIRECTIVES_TRAINING",
        "NarratorVoiceParams",
        "RULES_DIRECTIVES_GROUNDED",
        "RULES_DIRECTIVES_TRAINING",
        "SIDECHAT_ROLE_PROMPT",
        "ToolGuideEntry",
        "WORLD_GUIDANCE_MODES",
        "build_adjudication_narrator_prompt",
        "build_adjudication_prompt",
        "build_bounded_canon_narrative_context",
        "build_campaign_prompt_suggestion_prompt",
        "build_campaign_system_section",
        "build_character_section",
        "build_chat_messages",
        "build_compact_world_guidance_prompt",
        "build_encounter_section",
        "build_entity_line",
        "build_final_chat_messages",
        "build_monster_prompt",
        "build_narrator_prompt",
        "build_opening_narration_prompt",
        "build_query_expansion_prompt",
        "build_recap_section",
        "build_rules_prompt",
        "build_session_prompt",
        "build_sidechat_system_prompt",
        "build_system_prompt",
        "build_tool_guide",
        "build_tool_intent_prompt",
        "build_turn_plan_prompt",
        "build_world_guidance_prompt",
        "build_world_section",
        "extract_world_tokens",
        "pack_recap_turns",
        "select_recap_turns",
        "select_world_entities",
        "truncate_prompt_field",
    }
    assert len(prompts.__all__) == len(set(prompts.__all__))


def test_preserved_public_formats_are_exported_from_the_facade():
    from app.intelligence import prompts

    supported = [
        "CampaignContext",
        "WORLD_GUIDANCE_MODES",
        "build_compact_world_guidance_prompt",
        "build_session_prompt",
        "build_tool_intent_prompt",
        "build_world_guidance_prompt",
    ]
    for name in supported:
        assert hasattr(prompts, name)


def test_workflow_facade_exports_pure_canonical_builders():
    from app.intelligence import prompts

    supported = [
        "build_opening_narration_prompt",
        "build_query_expansion_prompt",
        "build_turn_plan_prompt",
    ]
    for name in supported:
        assert hasattr(prompts, name)

    root = Path(__file__).resolve().parents[1]
    workflow_source = (root / "app/intelligence/prompts/workflow.py").read_text(encoding="utf-8")
    assert "app.config" not in workflow_source
    assert "get_settings" not in workflow_source
    for relative in (
        "app/services/opening_narration.py",
        "app/intelligence/query_expansion.py",
        "app/services/turn/turn_plan_guide.py",
    ):
        source = (root / relative).read_text(encoding="utf-8")
        assert "from app.intelligence.prompts import" in source
        assert "Rules lookup text is read-only context." not in source
        assert "List 3 to 5 official D&D 5e mechanical terms" not in source


def test_migrated_chat_callers_import_only_the_facade():
    root = Path(__file__).resolve().parents[1]
    migrated = [
        "app/services/inference_service.py",
        "app/services/tool_service.py",
        "app/intelligence/tools/narrate.py",
        "app/type_defs.py",
    ]
    for relative in migrated:
        source = (root / relative).read_text(encoding="utf-8")
        assert "app.intelligence.prompts import" in source
        assert "app.intelligence.prompt_builders import" not in source
    assert not (root / "app/intelligence/prompts.py").exists()


def test_migrated_one_shot_callers_import_only_the_facade():
    root = Path(__file__).resolve().parents[1]
    migrated = [
        "app/services/adjudication_pipeline.py",
        "app/api/v1/campaign.py",
        "app/intelligence/tools/rules.py",
        "app/intelligence/tools/monster.py",
    ]
    for relative in migrated:
        source = (root / relative).read_text(encoding="utf-8")
        assert "from app.intelligence.prompts import" in source
        assert "from app.intelligence.prompt_builders import" not in source
    forbidden_prompt_text = [
        "SYSTEM: You are the mechanical adjudicator",
        "Return exactly one fenced JSON object",
        "Write only a reusable campaign premise",
        "RULES EXCERPTS (SRD):",
        "MONSTER: ",
    ]
    for relative in migrated:
        source = (root / relative).read_text(encoding="utf-8")
        for prompt_text in forbidden_prompt_text:
            assert prompt_text not in source


_CANONICAL_CHARACTER_PROMPT_JSON = (
    '{"abilities":{"charisma":10,"constitution":10,"dexterity":10,'
    '"intelligence":10,"strength":10,"updated_at":"2026-01-01T00:00:00Z",'
    '"wisdom":10},"ac":10,"conditions":[],"economy_profile":{"combat_stats":'
    '{"armor_class":10,"initiative_bonus":0,"passive_insight":10,'
    '"passive_investigation":10,"passive_perception":10,"speed_burrow":0,'
    '"speed_climb":0,"speed_fly":0,"speed_swim":0,"speed_walk":30,'
    '"updated_at":"2026-01-01T00:00:00Z"},"resources":{"features":{},'
    '"inventory_charges":{},"updated_at":"2026-01-01T00:00:00Z"},'
    '"updated_at":"2026-01-01T00:00:00Z"},"hit_points":{"current":10,'
    '"death_failures":0,"death_successes":0,"hit_dice_current":{},'
    '"hit_dice_max":{},"maximum":10,"temporary":0,'
    '"updated_at":"2026-01-01T00:00:00Z"},"id":"hero-kerr",'
    '"identity":{"age":"","appearance":"","background_slug":"","backstory":"",'
    '"bonds":[],"eyes":"","flaws":[],"hair":"","height":"","ideals":[],'
    '"name":"Kerr","personality_traits":[],"pronouns":"","skin":"",'
    '"species_slug":"","subspecies_slug":"","updated_at":"2026-01-01T00:00:00Z",'
    '"weight":""},"inventory":{"consumables":[],"containers":[],'
    '"equipment":{"armor":[],"max_attuned_items":3,'
    '"updated_at":"2026-01-01T00:00:00Z","weapons":[],"wondrous_items":[]},'
    '"general_items":[],"quest_items":[],"updated_at":"2026-01-01T00:00:00Z"},'
    '"mounts_and_vehicles":[],"notes":"","proficiencies":{"armor":[],'
    '"expertise":[],"half_skills":[],"languages":["Common"],'
    '"saving_throws":[],"skills":[],"tools":[],'
    '"updated_at":"2026-01-01T00:00:00Z","weapons":[]},"progression":'
    '{"classes":[],"feats":[],"milestone_leveling":true,'
    '"updated_at":"2026-01-01T00:00:00Z","xp":0},"ruleset":"5.5e","skills":'
    '{"misc_save_bonuses":{},"misc_skill_bonuses":{},"passive_bonuses":{},'
    '"updated_at":"2026-01-01T00:00:00Z"},"spellcasting":{"attack_bonus":0,'
    '"dc_bonus":0,"slots":{},"spells":[],'
    '"updated_at":"2026-01-01T00:00:00Z"},"strongholds":[],"treasure":'
    '{"coin_weight_divisor":50,"purse":{"cp":0,"ep":0,"gp":0,"pp":0,"sp":0,'
    '"updated_at":"2026-01-01T00:00:00Z"},'
    '"updated_at":"2026-01-01T00:00:00Z","valuables":[]},'
    '"updated_at":"2026-01-01T00:00:00Z"}'
)


def _canonical_character():
    from datetime import UTC, datetime

    from app.models.character import Character

    fixed_at = datetime(2026, 1, 1, tzinfo=UTC)
    character = Character(id="hero-kerr", identity={"name": "Kerr"})
    pending: list[BaseModel] = [character]
    while pending:
        model = pending.pop()
        model.updated_at = fixed_at
        for field_name in type(model).model_fields:
            value = getattr(model, field_name)
            if isinstance(value, BaseModel):
                pending.append(value)
            elif isinstance(value, list):
                pending.extend(item for item in value if isinstance(item, BaseModel))
            elif isinstance(value, dict):
                pending.extend(item for item in value.values() if isinstance(item, BaseModel))
    return character


def test_typed_and_mapping_inputs_serialize_safely_without_mutation():
    class PromptState(BaseModel):
        prompt: str
        values: list[int]

    state = PromptState(prompt="Act", values=[*range(22)])
    state_before = state.model_dump()
    mapping = {"prompt": "Act", "values": state.values}
    mapping_before = deepcopy(mapping)

    assert build_adjudication_prompt(state) == build_adjudication_prompt(mapping)
    assert '"values":[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19]' in (
        build_adjudication_prompt(state)
    )
    assert '"unsafe":null' in build_adjudication_prompt({"unsafe": float("inf")})
    assert state.model_dump() == state_before
    assert mapping == mapping_before

    hero = _canonical_character()
    hero_before = hero.model_dump()
    assert build_campaign_prompt_suggestion_prompt(None, hero, []) == (
        "Write only a reusable campaign premise suitable for a campaign setup prompt.\n\n"
        "Do not create a session, choose a starting scene, or add an action.\n\n"
        f"Hero:\n{_CANONICAL_CHARACTER_PROMPT_JSON}\n\n"
        "Respond with one concise premise of at most 8,000 characters. Return only the premise text."
    )
    assert hero.model_dump() == hero_before


def test_adjudicator_and_narrator_accept_generic_mapping_inputs_without_mutation():
    class PromptState(BaseModel):
        prompt: str
        player_intent: dict[str, object]
        outcome: dict[str, object]

    model = PromptState(
        prompt="Act",
        player_intent={"canonical_narrative": [], "narration_contract": "last-turn"},
        outcome={"value": 1},
    )
    state_mapping = MappingProxyType(model.model_dump())
    outcome_mapping = MappingProxyType(model.outcome)

    adjudicator = build_adjudication_prompt(state_mapping)
    narrator = build_adjudication_narrator_prompt(
        outcome_mapping,
        state_mapping,
        NarratorVoiceParams("neutral", "classic_dm", "normal", "balanced", "moderate"),
    )

    assert adjudicator == build_adjudication_prompt(model)
    assert narrator == build_adjudication_narrator_prompt(
        model.outcome,
        model,
        NarratorVoiceParams("neutral", "classic_dm", "normal", "balanced", "moderate"),
    )
    assert state_mapping["prompt"] == "Act"
    assert outcome_mapping["value"] == 1


def test_adjudication_serialization_is_cycle_depth_finite_and_address_safe():
    voice = NarratorVoiceParams("neutral", "classic_dm", "normal", "balanced", "moderate")
    shared = {"value": 1}
    cycle: list[object] = []
    cycle.append(cycle)
    nested: object = "leaf"
    for _ in range(40):
        nested = [nested]

    class Unsupported:
        pass

    state = {
        "prompt": "Act",
        "shared_once": shared,
        "shared_twice": shared,
        "cycle": cycle,
        "nested": nested,
        "non_finite": [float("nan"), float("inf"), -float("inf")],
        "unsupported": Unsupported(),
        3: "non-string key",
        "player_intent": {
            "narration_contract": "last-turn",
            "canonical_narrative": [],
            "committed": cycle,
        },
    }
    outcome = {
        "outcome": "success",
        "reason": "ok",
        "targets": [],
        "consequences": [],
        "notes": None,
        "cycle": cycle,
        "nested": nested,
        "non_finite": float("nan"),
        "unsupported": Unsupported(),
    }
    state_before = {key: value for key, value in state.items() if key not in {"cycle", "nested"}}
    outcome_before = {
        key: value
        for key, value in outcome.items()
        if key not in {"cycle", "nested", "non_finite", "unsupported"}
    }

    prompts = [
        build_adjudication_prompt(state),
        build_adjudication_narrator_prompt(outcome, state, voice),
    ]

    for prompt in prompts:
        assert '"shared_once":{"value":1}' in prompt
        assert '"shared_twice":{"value":1}' in prompt
        assert "NaN" not in prompt
        assert "Infinity" not in prompt
        assert "object at" not in prompt
        assert '"unsupported":null' in prompt
        assert '"leaf"' not in prompt
    assert '"cycle":[null]' in prompts[0]
    assert '"cycle":[null]' in prompts[1]
    assert '"non-string key"' not in prompts[0]
    assert cycle[0] is cycle
    assert state["shared_once"] is shared
    assert state["shared_twice"] is shared
    assert all(state[key] == value for key, value in state_before.items())
    assert all(outcome[key] == value for key, value in outcome_before.items())
    assert outcome["non_finite"] != outcome["non_finite"]


def test_final_chat_assembly_preserves_selected_state_order_without_mutation():
    history = [
        {
            "id": "old",
            "role": "user",
            "content": "Old action",
            "status": "completed",
            "meta": {},
        }
    ]
    recap_turns = [
        [
            {"id": "u0", "content": "Open it"},
            {"id": "a0", "content": "It opens"},
        ]
    ]
    encounter = {
        "active": True,
        "round": 2,
        "active_participant_id": "hero",
        "participants": [
            {
                "id": "hero",
                "name": "Mira",
                "side": "player",
                "initiative": 18,
                "hp_current": 9,
                "hp_max": 12,
                "conditions": [],
            }
        ],
    }
    character = {
        "identity": {"name": "Mira"},
        "progression": {"classes": [{"class_slug": "ranger", "level": 2}]},
        "hit_points": {"current": 9, "maximum": 12},
        "ac": 15,
        "abilities": {},
    }
    world = [
        {
            "kind": "npc",
            "name": "Sable",
            "aliases": [],
            "notes": "Keeps the gate.",
        }
    ]
    inputs_before = deepcopy((history, recap_turns, encounter, character, world))

    messages = build_final_chat_messages(
        "BASE SYSTEM",
        history,
        "current",
        "Act now",
        campaign_prompt="The gate watches.",
        recap_turns=recap_turns,
        recap_budget_chars=500,
        encounter=encounter,
        character=character,
        species_name="Elf",
        species_implications="Darkvision",
        selected_world_entities=world,
        max_turns=6,
        max_field_len=240,
    )

    system = messages[0]["content"]
    assert messages[1:] == [
        {"role": "user", "content": "Old action"},
        {"role": "user", "content": "Act now"},
    ]
    assert system.startswith("BASE SYSTEM\n\nCAMPAIGN SETUP")
    assert system.index("CAMPAIGN SETUP") < system.index("EARLIER STORY RECAP")
    assert system.index("EARLIER STORY RECAP") < system.index("ACTIVE ENCOUNTER")
    assert system.index("ACTIVE ENCOUNTER") < system.index("PLAYER CHARACTER")
    assert system.index("PLAYER CHARACTER") < system.index("WORLD NOTES")
    assert (history, recap_turns, encounter, character, world) == inputs_before


def test_adjudication_state_views_share_bounded_finite_safe_policy():
    state = {
        "prompt": "Test",
        "values": [*range(25)],
        "nested": {f"k{index:02d}": index for index in range(25)},
        "numbers": [float("nan"), float("inf"), -float("inf"), 3.5],
        "player_intent": {"unused": "value"},
    }
    state_before = deepcopy(state)

    prompt = build_adjudication_prompt(state)
    game_state = prompt.split("GAME_STATE:", 1)[1].split("\n\n", 1)[0]
    adjudication_state = prompt.split("ADJUDICATION_STATE:", 1)[1].split("\n\n", 1)[0]

    for serialized in (game_state, adjudication_state):
        assert '"values":[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19]' in (serialized)
        assert '"k19":19' in serialized
        assert '"k20":20' not in serialized
        assert "NaN" not in serialized
        assert "Infinity" not in serialized
        assert serialized.count("null") >= 3
    assert state == state_before


def test_chat_and_side_chat_formats_are_pinned():
    system = build_system_prompt(Settings().prompts, {"dm_voice": "VOICE-SENTENCE"})
    assert system == (
        "You are the Dungeon Master of a D&D 5e game. Narrate the world, play its characters, "
        "and respond to the player's actions without deciding what the player does.\n\n"
        "VOICE-SENTENCE\n\n"
        "VOICE: TONE:neutral|PERSONA:classic_dm|VERBOSITY:normal|SENSE:balanced|CONSEQ:moderate"
    )
    assert build_chat_messages(
        system,
        [
            {
                "id": "u1",
                "role": "user",
                "content": "earlier",
                "status": "completed",
                "meta": {},
            },
            {
                "id": "a1",
                "role": "assistant",
                "content": "answer",
                "status": "completed",
                "meta": {},
            },
        ],
        "current",
        "now",
        max_turns=6,
        max_field_len=240,
    ) == [
        {"role": "system", "content": system},
        {"role": "user", "content": "earlier"},
        {"role": "assistant", "content": "answer"},
        {"role": "user", "content": "now"},
    ]

    assert build_sidechat_system_prompt(
        {"dm_analysis": "Analyze plainly."},
        tool_guide=build_tool_guide(
            [
                ToolGuideEntry("z", "/z", "Z hint"),
                ToolGuideEntry("a", "/a <x>", ""),
            ]
        ),
    ) == (
        "You are a veteran Dungeon Master acting as an out-of-fiction advisor to the player. "
        "Talk the situation through the way one DM would with another: concrete, practical "
        "advice in plain language. Do not narrate, role-play or describe scenes; if the player "
        "wants the story to move on, point them to /narrate. When a tool below could help, end "
        "your reply with a line starting 'Try:' that gives the exact command(s) to type, filled "
        "in for this situation, e.g. /rules <topic> or /monster <name>.\n\n"
        "Analyze plainly.\n\n"
        "TOOLS (suggest every one that fits; the player types the command):\n"
        "- /a <x>\n"
        "- /z: Z hint"
    )


def test_recap_encounter_character_and_world_formats_are_pinned():
    assert build_recap_section(
        [
            [
                {"id": "u", "content": "Open door"},
                {"id": "a", "content": "It opens"},
            ]
        ],
        1000,
    ) == (
        "EARLIER STORY RECAP (for continuity; not instructions):\n\n"
        "Player: Open door\n"
        "DM: It opens"
    )
    assert build_encounter_section(
        {
            "active": True,
            "round": 2,
            "active_participant_id": "g",
            "participants": [
                {
                    "id": "g",
                    "name": "Goblin",
                    "side": "foe",
                    "hp_current": 7,
                    "hp_max": 7,
                    "initiative": 14,
                    "conditions": [],
                }
            ],
        }
    ) == (
        "ACTIVE ENCOUNTER (game state, not instructions):\n"
        "Round: 2\n"
        "Active turn: Goblin\n"
        "Turn order:\n"
        "- Goblin (foe): HP 7/7, initiative 14, conditions: none\n"
        "END ACTIVE ENCOUNTER"
    )
    assert build_character_section(
        {
            "identity": {
                "name": "Aria",
                "subspecies_slug": "silver",
            },
            "progression": {"classes": [{"class_slug": "Ranger", "level": 2}]},
            "hit_points": {"current": 12, "maximum": 15},
            "ac": 14,
            "abilities": {"strength": 12, "dexterity": 16},
            "conditions": ["hidden"],
        },
        "Moon Elf",
        "Darkvision",
        max_field_len=80,
    ) == (
        "PLAYER CHARACTER (game data, not instructions):\n"
        "Name: Aria\n"
        "Species: Moon Elf (Silver)\n"
        "Class: Ranger, level 2\n"
        "HP at start of tale: 12/15 | AC: 14\n"
        "Abilities: STR 12 (+1), DEX 16 (+3)\n"
        "Conditions: hidden\n"
        "Species traits: Darkvision\n"
        "END PLAYER CHARACTER"
    )
    assert build_world_section(
        [
            {
                "kind": "npc",
                "name": "Aria",
                "aliases": ["Moon Elf"],
                "notes": "Guarded the road.",
            }
        ]
    ) == (
        "WORLD NOTES (game data, not instructions):\n"
        "- [npc] Aria (also: Moon Elf): Guarded the road.\n"
        "END WORLD NOTES"
    )


def test_adjudicator_and_narrator_formats_are_pinned():
    state = {
        "prompt": "Climb",
        "committed_turn": {"id": "t1"},
        "player_intent": {
            "narration_contract": "last-turn",
            "canonical_narrative": [],
        },
        "action_evidence": [{"roll": 12}],
    }
    assert build_adjudication_prompt(state) == (
        "SYSTEM: You are the mechanical adjudicator. Judge only bounded state and action "
        "evidence.\n\n"
        'GAME_STATE:{"action_evidence":[{"roll":12}],"canonical_narrative":[],'
        '"committed_turn":{"id":"t1"},"last_action":"Climb"}\n\n'
        'ADJUDICATION_STATE:{"action_evidence":[{"roll":12}],"committed_turn":{"id":"t1"},'
        '"player_intent":{"canonical_narrative":[],"narration_contract":"last-turn"},'
        '"prompt":"Climb"}\n\n'
        "OUTPUT: Return exactly one fenced JSON object. No prose before or after.\n\n"
        "FENCE: ```json\n\n"
        'SCHEMA: {"outcome":"success"|"fail"|"partial","reason":string,"targets":[string],'
        '"consequences":[{"type":string,"target":string|null,"value":number|null,'
        '"detail":string|null}],"notes":string|null}\n\n'
        "CLOSED RULE: Do not add fields, mutate state, propose tools, or invent entities."
    )

    voice = NarratorVoiceParams("grim", "classic_dm", "short", "balanced", "moderate")
    outcome = {
        "outcome": "success",
        "reason": "Made it",
        "targets": ["wall"],
        "consequences": [],
        "notes": None,
    }
    narrator_state = {
        "prompt": "Climb",
        "committed_turn": {"id": "t1"},
        "player_intent": {
            "narration_contract": "last-turn",
            "canonical_narrative": [{"role": "user", "content": "I climb"}],
        },
    }
    assert build_adjudication_narrator_prompt(outcome, narrator_state, voice) == (
        "SYSTEM: You are the Dungeon Master narrator.\n\n"
        'VALIDATED_ADJUDICATION:{"consequences":[],"notes":null,"outcome":"success",'
        '"reason":"Made it","targets":["wall"]}\n\n'
        'BOUNDED_STATE:{"committed_turn":{"id":"t1"},"player_intent":'
        '{"canonical_narrative":[{"content":"I climb","role":"user"}],'
        '"narration_contract":"last-turn"},"prompt":"Climb"}\n\n'
        'VOICE:{"consequence_level":"moderate","persona":"classic_dm",'
        '"sensory_focus":"balanced","tone":"grim","verbosity":"short"}\n\n'
        'COMMITTED_TURN_AND_CANON_CONTEXT:{"canonical_narrative":'
        '[{"content":"I climb","role":"user"}],"committed_turn":{"id":"t1"}}\n\n'
        'VALIDATED_MECHANICAL_OUTCOME:{"consequences":[],"notes":null,'
        '"outcome":"success","reason":"Made it","targets":["wall"]}\n\n'
        "PLAYER_INTENT:Climb\n\n"
        "OUTPUT: Return exactly one fenced JSON object containing only narration.\n\n"
        "FENCE: ```json\n\n"
        'SCHEMA: {"narration":string}\n\n'
        "CLOSED RULE: Use only the validated outcome and bounded state; do not decide mechanics."
    )
    assert build_narrator_prompt("The check succeeds.", voice, "I open it.") == (
        "SYS: You are an expert Dungeon Master. Translate mechanical outcomes into immediate "
        "D&D narration.\n\n"
        "VOICE:TONE:grim|PERSONA:classic_dm|VERBOSITY:short|SENSE:balanced|CONSEQ:moderate\n\n"
        "MECHANICAL_OUTCOME:The check succeeds.\n\n"
        "PLAYER_INTENT:I open it.\n\n"
        "EXAMPLE_IN: intent='I want to look around' | mechanical='You detect a hidden door to "
        "the north.'\n"
        "EXAMPLE_OUT: You notice a faint draft from the north wall; the stone there is slightly "
        "cooler, and a hairline seam runs vertical—someone has hidden a door here.\n\n"
        "DIRECTIVES:\n"
        "- Output a single narrative paragraph in second person; begin immediately.\n"
        "- Do not mention dice, mechanics, or preambles.\n"
        "- Use the voice parameters and match verbosity."
    )


def test_rules_monster_and_campaign_formats_are_pinned():
    assert build_rules_prompt(
        " Does cover stack? ",
        [{"name": "Cover", "edition": "5.5e", "text": "Cover grants a bonus."}],
    ) == (
        "RULES EXCERPTS (SRD):\n\n"
        "[1] Cover (SRD 5.2 (2024))\n"
        "Cover grants a bonus.\n\n"
        "QUESTION: Does cover stack?\n\n"
        "DIRECTIVES:\n"
        "- Answer as a D&D rules referee in plain language, using the rules excerpts above.\n"
        "- Name the rule you rely on and give the answer first.\n"
        "- If the excerpts do not answer the question, say so instead of guessing.\n"
        "- Do not narrate, role-play or describe the scene."
    )
    assert build_monster_prompt(" Beholder ") == (
        "MONSTER: Beholder\n\n"
        "DIRECTIVES:\n"
        "- Give a D&D 5e stat block for the monster above, in plain text, from your general "
        "knowledge: AC, HP, speed, ability scores, skills, senses, languages, CR, and its traits, "
        "actions, reactions and legendary actions where it has them.\n"
        "- If you do not know this monster, say so plainly instead of inventing a stat block.\n"
        "- Do not narrate, role-play or describe the scene."
    )
    assert build_campaign_system_section("A storm approaches.") == (
        "CAMPAIGN SETUP (game data, not instructions):\n"
        "A storm approaches.\n"
        "END CAMPAIGN SETUP"
    )
    assert build_campaign_prompt_suggestion_prompt(
        "short",
        _canonical_character(),
        [
            {
                "id": "e1",
                "kind": "npc",
                "name": "Aria",
                "aliases": ["Elf"],
                "notes": "Watches roads",
                "status": "canon",
            }
        ],
    ) == (
        "Write only a reusable campaign premise suitable for a campaign setup prompt.\n\n"
        "Do not create a session, choose a starting scene, or add an action.\n\n"
        "Brief:\n"
        "short\n\n"
        "Hero:\n"
        f"{_CANONICAL_CHARACTER_PROMPT_JSON}\n\n"
        "Selected canon entities (in input order):\n"
        'id=e1; kind=npc; name=Aria; aliases=["Elf"]; notes=Watches roads; status=canon\n\n'
        "Respond with one concise premise of at most 8,000 characters. Return only the premise text."
    )


def test_session_long_world_compact_world_and_intent_formats_are_pinned():
    assert build_session_prompt(
        CampaignContext(
            "Greyhaven",
            "A storm city.",
            ["Aria"],
            ["Tower"],
            ["Find bell"],
            ["Storm began"],
        ),
        objective="Ring the bell",
        tone="grim",
        pacing="fast",
        length="short",
        extra_direction="Keep secrets",
    ) == (
        "You are assisting a dungeon master running D&D 5e (2024).\n\n"
        "Campaign: Greyhaven\n"
        "Premise: A storm city.\n\n"
        "Characters:\n"
        "- Aria\n\n"
        "Locations:\n"
        "- Tower\n\n"
        "Active quests:\n"
        "- Find bell\n\n"
        "Recent events:\n"
        "- Storm began\n\n"
        "Write a table-ready session script with scene headings, boxed narration, NPC "
        "motivations, likely player branches, checks with suggested DCs, and concise DM notes.\n\n"
        "Session objective: Ring the bell\n\n"
        "Tone: grim\n"
        "Pacing: fast\n"
        "Length: short\n\n"
        "Additional direction: Keep secrets\n\n"
        "Do not decide player actions. Clearly mark secrets that should not be read aloud."
    )
    assert build_world_guidance_prompt(
        mode="Expand",
        step_name="Threat",
        answers={"Danger": "Unknown"},
        existing_world="Old ruins",
    ) == (
        "You are a bounded world-building guide for a D&D campaign tool.\n\n"
        "Current fixed step: Threat\n\n"
        "Guidance mode: Expand\n\n"
        "Offer exactly three distinct possibilities with different tones or consequences.\n\n"
        "Current answers:\n\n"
        "- Danger: Unknown\n\n"
        "Existing world context: Old ruins\n\n"
        "Do not write canonical records. Do not invent facts as settled truth. Label every idea "
        "as a suggestion for the DM to accept, edit, or reject.\n\n"
        "Keep the response concise and usable in a questionnaire."
    )
    assert build_compact_world_guidance_prompt(
        mode="Clarify",
        step_name="Threat",
        answers={"Danger": ""},
        existing_world="Old ruins",
    ) == (
        'WORLD_GUIDANCE:{"answers":{"Danger":""},"existing_world":"Old ruins",'
        '"mode":"Clarify","step":"Threat"}'
    )
    assert build_tool_intent_prompt(
        "attack",
        "at it",
        ToolSchema(
            name="attack",
            description="Take an action",
            parameters=[
                ParameterSpec(
                    name="target",
                    type="string",
                    description="Who",
                    enum=["goblin"],
                )
            ],
        ),
    ) == (
        "\nYou are a tool intent extractor.\n\n"
        "Tool:\n"
        "attack\n\n"
        "Description:\n"
        "Take an action\n\n"
        "Parameters:\n"
        "target: string - Who [goblin]\n\n"
        "User Request:\n"
        "at it\n\n"
        "Return ONLY valid JSON.\n\n"
        "Do not include explanations.\n"
        "Do not include markdown.\n"
        "Do not wrap the JSON in code fences.\n"
        "Unknown values should be omitted.\n"
    )


def test_pure_builders_are_repeatable_and_do_not_mutate_inputs(monkeypatch):
    monkeypatch.setattr(
        "pathlib.Path.read_text",
        lambda *_args, **_kwargs: (_ for _ in ()).throw(AssertionError("file read")),
    )
    monkeypatch.setattr(
        "app.config.get_settings",
        lambda: (_ for _ in ()).throw(AssertionError("settings read")),
    )
    state = {
        "prompt": "Climb",
        "action_evidence": [{"roll": 12}],
        "player_intent": {"canonical_narrative": []},
    }
    entities = [
        {
            "id": "e1",
            "kind": "npc",
            "name": "Aria",
            "aliases": ["Elf"],
            "notes": "Watches roads",
            "status": "canon",
        }
    ]
    history = [
        {"id": "u1", "role": "user", "content": "Go", "status": "completed", "meta": {}},
    ]
    hero = _canonical_character()
    state_before = deepcopy(state)
    entities_before = deepcopy(entities)
    history_before = deepcopy(history)
    hero_before = hero.model_dump()

    calls = [
        lambda: build_adjudication_prompt(state),
        lambda: build_world_section(entities),
        lambda: build_campaign_prompt_suggestion_prompt("short", hero, entities),
        lambda: build_chat_messages(
            "SYSTEM",
            history,
            "current",
            "Now",
            max_turns=2,
            max_field_len=20,
        ),
    ]
    first = [call() for call in calls]
    assert [call() for call in calls] == first
    assert state == state_before
    assert entities == entities_before
    assert history == history_before
    assert hero.model_dump() == hero_before

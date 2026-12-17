from copy import deepcopy


def attack_both_plan():
    return {
        "actor_id": "hero",
        "steps": [
            {
                "kind": "action",
                "action_id": "attack",
                "tool": "attack",
                "args": "sword vs 12",
                "target_id": "goblin-1",
                "target_ids": ["goblin-1", "goblin-2"],
            }
        ],
    }


def turn_encounter_document(*, encounter_id="encounter-1"):
    return deepcopy(
        {
            "id": encounter_id,
            "active": True,
            "round": 1,
            "active_participant_id": "hero",
            "participants": [
                {
                    "id": "hero",
                    "name": "Hero",
                    "side": "player",
                    "initiative": 10,
                    "hp_current": 10,
                    "hp_max": 10,
                    "conditions": [],
                    "character_link": True,
                    "order": 0,
                    "npc_profile": None,
                }
            ],
            "ruleset": "5.5e",
            "actor_economies": {
                "hero": {
                    "participant_id": "hero",
                    "ruleset": "5.5e",
                    "movement": {
                        "walk_remaining": 30,
                        "fly_remaining": 0,
                        "swim_remaining": 0,
                        "climb_remaining": 0,
                        "burrow_remaining": 0,
                    },
                    "finite": {
                        "action_remaining": 1,
                        "bonus_remaining": 1,
                        "reaction_remaining": 1,
                    },
                    "plan": {"total_steps": 0, "completed_steps": 0},
                }
            },
        }
    )

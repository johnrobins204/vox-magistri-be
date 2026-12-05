# services/build_services.py

from typing import Any

from app.config import get_settings
from app.reference.creatures import CREATURES_PATH, Creature
from app.reference.loader import load_entries
from app.reference.rules import RULES_PATH, Rule
from app.reference.species import load_species
from app.reference.weapons import WEAPONS_PATH, Weapon
from app.services.encounter_service import EncounterService
from app.services.game_mutation_service import GameMutationService
from app.services.game_mutation_workflow import GameMutationWorkflow
from app.services.inference_service import OllamaInferenceService
from app.services.tool_service import ToolService
from app.services.world_mining import catalog_stoplist


def build_services(repos: dict[str, Any], enable_tool_discovery: bool = True) -> dict[str, Any]:
    """
    Construct all runtime services used by the API layer.

    Order matters (ADR-0004 D1, ADR-0008 D2): the ToolService is built first, the reference
    catalog next so the worker can read species, then the inference service, which gets the
    ToolService so the worker can dispatch slash commands. Last, the inference service is
    added to the tool context.
    """

    session_store = repos.get("session")
    world_store = repos.get("world")

    settings = get_settings()

    tool_service = ToolService(
        default_context={"repos": repos},
        discover_on_init=enable_tool_discovery,
    )

    reference = {
        "species": load_species(),
        "weapons": load_entries(WEAPONS_PATH, Weapon, "weapons"),
        "rules": load_entries(RULES_PATH, Rule, "rules"),
        "creatures": load_entries(CREATURES_PATH, Creature, "creatures"),
    }

    inference = OllamaInferenceService(
        settings,
        tool_service=tool_service,
        species=reference["species"],
        world_store=world_store,
        mention_stoplist=catalog_stoplist(reference),
    )
    tool_service.default_context["inference"] = inference
    tool_service.default_context["reference"] = reference

    mutation = GameMutationService(session_store)
    mutation_workflow = GameMutationWorkflow(mutation, session_store)
    tool_service.default_context["mutation"] = mutation
    tool_service.default_context["mutation_workflow"] = mutation_workflow
    tool_service.default_context["store"] = session_store

    return {
        "session": session_store,
        "encounter": EncounterService(session_store),
        "tool": tool_service,
        "inference": inference,
        "reference": reference,
        "world": world_store,
        "mutation": mutation,
    }

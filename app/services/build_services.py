# services/build_services.py

from typing import Any

from app.config import get_settings
from app.reference.creatures import CREATURES_PATH, Creature
from app.reference.loader import load_entries
from app.reference.rules import RULES_PATH, Rule
from app.reference.species import load_species
from app.reference.weapons import WEAPONS_PATH, Weapon
from app.services.action_economy_service import ActionEconomyService
from app.services.adjudication_pipeline import AdjudicationPipeline
from app.services.encounter_service import EncounterService
from app.services.game_mutation_service import GameMutationService
from app.services.game_mutation_workflow import GameMutationWorkflow
from app.services.inference_service import OllamaInferenceService
from app.services.tool_service import ToolService
from app.services.turn_draft_service import TurnDraftService
from app.services.turn_plan_guide import TurnPlanGuide
from app.services.turn_workflow_service import TurnWorkflowService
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
    adjudication = AdjudicationPipeline(inference, prompts=settings.prompts)

    mutation = GameMutationService(session_store)
    mutation_workflow = GameMutationWorkflow(mutation, session_store)
    tool_service.default_context["mutation"] = mutation
    tool_service.default_context["mutation_workflow"] = mutation_workflow
    tool_service.default_context["store"] = session_store
    action_economy = ActionEconomyService(store=session_store)
    tool_service.default_context["action_economy"] = action_economy

    encounter_service = EncounterService(session_store)
    plan_guide = TurnPlanGuide(inference, rules_lookup=tool_service)
    draft = TurnDraftService(
        store=session_store,
        preview_collaborator=action_economy,
        plan_guide=plan_guide,
        tool_service=tool_service,
    )
    turn = TurnWorkflowService(
        tool_service,
        session_store,
        encounter_service,
        world_store,
        catalog_stoplist(reference),
        action_economy,
        draft_service=draft,
        pipeline=adjudication,
        plan_guide=plan_guide,
    )
    turn.draft_service = draft
    turn.draft = draft
    turn.turn_draft = draft

    return {
        "session": session_store,
        "encounter": encounter_service,
        "tool": tool_service,
        "inference": inference,
        "reference": reference,
        "world": world_store,
        "mutation": mutation,
        "turn": turn,
    }

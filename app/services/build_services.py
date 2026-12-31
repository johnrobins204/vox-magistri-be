# services/build_services.py

from typing import Any

from app.config import get_settings
from app.reference.catalogs import build_catalog_runtime
from app.reference.creature_narratives import build_creature_narrative_runtime
from app.services.action_economy.action_economy_service import ActionEconomyService
from app.services.encounter_service import EncounterService
from app.services.game_mutation_service import GameMutationService
from app.services.game_mutation_workflow import GameMutationWorkflow
from app.services.inference_service import OllamaInferenceService
from app.services.tool_service import ToolService
from app.services.turn.turn_draft_service import TurnDraftService
from app.services.turn.turn_interview_service import TurnInterviewService
from app.services.turn.turn_plan_guide import TurnPlanGuide
from app.services.turn.turn_workflow_service import TurnWorkflowService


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

    reference = build_catalog_runtime()
    reference_narratives = build_creature_narrative_runtime()

    species_stoplist = {s.name for s in reference["species"]}
    inference = OllamaInferenceService(
        settings,
        tool_service=tool_service,
        world_store=world_store,
        mention_stoplist=species_stoplist,
    )
    tool_service.default_context["inference"] = inference
    tool_service.default_context["reference"] = reference
    mutation = GameMutationService(session_store)
    mutation_workflow = GameMutationWorkflow(mutation, session_store)
    tool_service.default_context["mutation"] = mutation
    tool_service.default_context["mutation_workflow"] = mutation_workflow
    tool_service.default_context["store"] = session_store
    action_economy = ActionEconomyService(store=session_store)
    tool_service.default_context["action_economy"] = action_economy

    encounter_service = EncounterService(session_store)
    plan_guide = TurnPlanGuide(inference, rules_lookup=tool_service)
    draft_service = TurnDraftService(
        store=session_store,
        preview_collaborator=action_economy,
        plan_guide=plan_guide,
        tool_service=tool_service,
    )
    turn = TurnWorkflowService(
        tool_service,
        session_store,
        action_economy=action_economy,
    )
    turn_interview = TurnInterviewService(session_store, inference)

    return {
        "session": session_store,
        "encounter": encounter_service,
        "tool": tool_service,
        "inference": inference,
        "reference": reference,
        "reference_narratives": reference_narratives,
        "world": world_store,
        "mutation": mutation,
        "turn": turn,
        "turn_draft": draft_service,
        "turn_interview": turn_interview,
    }

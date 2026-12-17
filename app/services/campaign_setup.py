"""Campaign setup helpers (SPEC-0039 WP-2)."""

from app.constants import BUDGETS
from app.type_defs import WorldStore


def resolve_campaign_entities(store: WorldStore, ids: list[str]) -> list[dict]:
    """Resolve fresh canon rows in input order, rejecting duplicates and non-canon rows."""
    if len(set(ids)) != len(ids):
        raise ValueError("selected_entity_ids must contain unique items")
    if len(ids) > BUDGETS.max_campaign_setup_ids:
        raise ValueError("selected_entity_ids must contain at most 12 items")

    entities = []
    for entity_id in ids:
        try:
            entity = store.get_entity(entity_id)
        except KeyError:
            raise ValueError("Unknown selected entity") from None
        if entity.get("status") != "canon":
            raise ValueError("Selected entity is not canon")
        entities.append(entity)
    return entities

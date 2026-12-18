# api/v1/reference.py
from fastapi import APIRouter, Depends, HTTPException, Query, Request

from app.deps import get_reference, get_reference_narratives
from app.reference.catalogs import CatalogRuntime, CatalogRuntimeError
from app.reference.creature_narratives import (
    CreatureNarrativeRuntime,
    CreatureNarrativeRuntimeError,
)
from app.schemas.v1 import (
    CreatureNarrativeResp,
    ReferenceCatalogInventoryResp,
    ReferenceCatalogPageResp,
    ReferenceCatalogReconciliationResp,
)
from app.services.logger import get_logger

router = APIRouter(prefix="/api/v1/reference", tags=["reference"])
logger = get_logger(__name__)


def _runtime(reference) -> CatalogRuntime:
    if not isinstance(reference, CatalogRuntime):
        logger.error("catalog.unavailable", extra={"reason": "service_missing"})
        raise HTTPException(status_code=503, detail="Reference catalog unavailable")
    return reference


def _narrative_runtime(reference_narratives) -> CreatureNarrativeRuntime:
    if not isinstance(reference_narratives, CreatureNarrativeRuntime):
        logger.error(
            "creature_narrative.read_failed",
            extra={"creature_id": None, "reason": "service_missing"},
        )
        raise HTTPException(status_code=503, detail="Creature narrative catalog unavailable")
    return reference_narratives


@router.get("/inventory", response_model=ReferenceCatalogInventoryResp)
def catalog_inventory(reference=Depends(get_reference)):
    return _runtime(reference).inventory


@router.get("/reconciliation", response_model=ReferenceCatalogReconciliationResp)
def catalog_reconciliation(reference=Depends(get_reference)):
    return _runtime(reference).reconciliation


@router.get(
    "/creatures/{id}/narrative",
    response_model=CreatureNarrativeResp,
    responses={404: {"description": "Creature not found"}, 503: {"description": "Catalog error"}},
)
def get_creature_narrative(
    id: str,
    request: Request,
    reference_narratives=Depends(get_reference_narratives),
):
    runtime = _narrative_runtime(reference_narratives)
    try:
        result = runtime.read(id)
    except CreatureNarrativeRuntimeError as exc:
        raise HTTPException(
            status_code=503, detail=f"Creature narrative catalog unavailable: {exc}"
        ) from exc
    if result is None:
        raise HTTPException(status_code=404, detail=f"Creature narrative not found: {id}")
    return CreatureNarrativeResp.model_validate(
        {**result, "debug_enabled": request.app.state.debug_enabled}
    )


@router.get("/{dataset}", response_model=ReferenceCatalogPageResp)
def list_catalog_dataset(
    dataset: str,
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=50, ge=1, le=200),
    reference=Depends(get_reference),
):
    runtime = _runtime(reference)
    try:
        return runtime.page(dataset, page, page_size)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except CatalogRuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc

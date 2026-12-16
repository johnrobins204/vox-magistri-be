# api/v1/reference.py
from fastapi import APIRouter, Depends, HTTPException

from app.deps import get_reference
from app.schemas.v1 import (
    BackgroundListResp,
    ClassesListResp,
    CreatureListResp,
    RuleListResp,
    SpeciesListResp,
    WeaponListResp,
)

router = APIRouter(prefix="/api/v1/reference", tags=["reference"])


@router.get("/backgrounds", response_model=BackgroundListResp)
def list_backgrounds(reference=Depends(get_reference)):
    if not reference or reference.get("backgrounds") is None:
        raise HTTPException(status_code=503, detail="Reference data unavailable")
    return {"backgrounds": reference["backgrounds"]}


@router.get("/classes", response_model=ClassesListResp)
def list_classes(reference=Depends(get_reference)):
    if not reference or reference.get("classes") is None:
        raise HTTPException(status_code=503, detail="Reference data unavailable")
    return {"classes": reference["classes"]}


@router.get("/species", response_model=SpeciesListResp)
def list_species(reference=Depends(get_reference)):
    if reference is None:
        raise HTTPException(status_code=503, detail="Reference data unavailable")
    return {"species": reference["species"]}


@router.get("/weapons", response_model=WeaponListResp)
def list_weapons(reference=Depends(get_reference)):
    if not reference or reference.get("weapons") is None:
        raise HTTPException(status_code=503, detail="Reference data unavailable")
    return {"weapons": reference["weapons"]}


@router.get("/rules", response_model=RuleListResp)
def list_rules(reference=Depends(get_reference)):
    if not reference or reference.get("rules") is None:
        raise HTTPException(status_code=503, detail="Reference data unavailable")
    return {"rules": reference["rules"]}


@router.get("/creatures", response_model=CreatureListResp)
def list_creatures(reference=Depends(get_reference)):
    if not reference or reference.get("creatures") is None:
        raise HTTPException(status_code=503, detail="Reference data unavailable")
    return {"creatures": reference["creatures"]}

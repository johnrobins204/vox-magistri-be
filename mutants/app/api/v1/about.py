from fastapi import APIRouter

from app.metadata import get_about_metadata
from app.schemas.v1 import AboutMetadata

router = APIRouter(prefix="/api/v1", tags=["about"])


@router.get("/about", response_model=AboutMetadata)
def get_about() -> dict:
    return get_about_metadata()

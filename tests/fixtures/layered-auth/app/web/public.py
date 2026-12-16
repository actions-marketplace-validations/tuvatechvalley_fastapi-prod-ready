"""Visitor routes: mounted behind a service key in main.py (no per-route auth)."""

from fastapi import APIRouter, Depends

router = APIRouter(prefix="/public")


# DECOY: protected by `include_router(..., dependencies=guarded)`.
@router.get("/sites/{site_id}", response_model=dict)
def public_site(site_id: int) -> dict[str, int]:
    return {"id": site_id}


def current_site(site_id: int) -> dict[str, int]:
    return {"id": site_id}


# DECOY: router-level auth; `{site_id}` is resolved by a dependency, not the handler.
@router.get("/sites/{site_id}/menu", response_model=dict)
def public_menu(site: dict = Depends(current_site)) -> dict[str, int]:
    return site

"""Auth dependencies whose names carry no `user` / `auth` word."""

from collections.abc import Callable
from dataclasses import dataclass
from typing import Annotated

from fastapi import Depends, Header, HTTPException

OWNER_ONLY = "owner"


@dataclass
class SiteAccess:
    site_id: int
    account_id: int


def require_service_key(x_service_key: Annotated[str | None, Header()] = None) -> None:
    if x_service_key != "from-env":
        raise HTTPException(401)


def site(scope: str) -> Callable[..., SiteAccess]:
    def dependency(site_id: int) -> SiteAccess:
        return SiteAccess(site_id=site_id, account_id=1)

    return dependency


def member() -> SiteAccess:
    return SiteAccess(site_id=0, account_id=1)


# DECOY: a dependency factory behind an Annotated alias is authentication.
Owner = Annotated[SiteAccess, Depends(site(OWNER_ONLY))]
Member = Annotated[SiteAccess, Depends(member)]

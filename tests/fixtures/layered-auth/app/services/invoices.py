"""Service layer: the caller's access scopes every lookup."""

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.security import SiteAccess


def build_where(access: SiteAccess) -> list[object]:
    return []


def load(access: SiteAccess, invoice_id: int) -> dict[str, int]:
    return {"site": access.site_id, "id": invoice_id}


def apply_discount(session: Session, access: SiteAccess, amount: int) -> None:
    # Crash regression: a bare call whose name ends in "where" has no `.value`.
    clauses = build_where(access)
    row = session.scalar(select(object).where(*clauses))
    if row is not None:
        row.balance = row.balance - amount
        session.commit()


class Editor:
    def __init__(self, access: SiteAccess) -> None:
        self.access = access

    def page(self, page_id: int) -> dict[str, int]:
        return {"site": self.access.site_id, "id": page_id}

"""Panel routes: per-route access aliases, ownership checked in the service layer."""

from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db import get_session
from app.security import Member, Owner
from app.services import invoices
from app.services.invoices import Editor

router = APIRouter(prefix="/panel")
Db = Annotated[Session, Depends(get_session)]


# DECOY: the alias authenticates; the service receives access + id together.
@router.get("/invoices/{invoice_id}", response_model=dict)
def get_invoice(access: Owner, invoice_id: int) -> dict[str, int]:
    return invoices.load(access, invoice_id)


# DECOY: an object built from the access context looks the id up.
@router.get("/pages/{page_id}", response_model=dict)
def get_page(access: Member, page_id: int) -> dict[str, int]:
    editor = Editor(access)
    return editor.page(page_id)


# PLANTED: authenticated, but the id goes straight to the database.
@router.get("/invoices/{invoice_id}/raw", response_model=dict)
def get_invoice_raw(access: Owner, invoice_id: int, db: Db) -> dict[str, object]:
    return {"row": db.get(dict, invoice_id)}


# DECOY: `{site_id}` is resolved by the Owner dependency, never by the handler.
@router.get("/sites/{site_id}/overview", response_model=dict)
def site_overview(access: Owner) -> dict[str, int]:
    return {"site": access.site_id}

"""DECOY: every interpolated SQL piece comes from constants or a validated name."""

import re

from sqlalchemy import text
from sqlalchemy.orm import Session

TABLES = ("billing_profiles", "invoices")
RESET_TABLES = ["sessions", "audit_events"]
LOCK_TIMEOUT = "2s"
CALL = re.compile(r"app_[a-z_]+\(\)")
SORTABLE = {"created_at", "name"}


def set_rls(session: Session, force: bool) -> None:
    for table in TABLES:
        session.execute(text(f"ALTER TABLE {table} FORCE ROW LEVEL SECURITY"))
    for table in ("price_bundles", "price_modules"):
        admin = "SELECT id FROM price_versions WHERE created_by IS NOT NULL"
        session.execute(text(f"DELETE FROM {table} WHERE version_id IN ({admin})"))
    session.execute(text(f"SET LOCAL lock_timeout = '{LOCK_TIMEOUT}'"))
    session.execute(text(f"TRUNCATE {', '.join(RESET_TABLES)}"))


def function_page(session: Session, call: str) -> int:
    if not CALL.fullmatch(call):
        raise ValueError(call)
    return int(session.scalar(text(f"SELECT count(*) FROM {call}")) or 0)


def sorted_rows(session: Session, column: str) -> list[object]:
    if column not in SORTABLE:
        raise ValueError(column)
    return list(session.execute(text("SELECT * FROM items ORDER BY %s" % column)))

"""PLANTED: a request value interpolated into SQL is still blocking."""

import re

from sqlalchemy import text
from sqlalchemy.orm import Session

REPORT_CALL = re.compile(r"app_[a-z_]+\(\)")


def find_by_name(session: Session, name: str) -> list[object]:
    return list(session.execute(text(f"SELECT * FROM customers WHERE name = '{name}'")))


def call_report(session: Session, call: str) -> object:
    # `match` anchors only the start: "app_x(); DROP TABLE t" passes it.
    if not REPORT_CALL.match(call):
        raise ValueError(call)
    return session.scalar(text(f"SELECT * FROM {call}"))

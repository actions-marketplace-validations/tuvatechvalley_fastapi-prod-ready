"""Event and error codes: the value repeats the member name, it is not a secret."""

from enum import StrEnum


class AuditAction(StrEnum):
    # DECOY: label values, not secrets.
    PASSWORD_CHANGED = "auth.password_changed"
    PASSWORD_RESET = "auth.password_reset"
    USER_PASSWORD_RESET_SENT = "user.password_reset_sent"


class ErrorCode(StrEnum):
    PASSWORD_TOO_SHORT = "PASSWORD_TOO_SHORT"


class LoginMethod(StrEnum):
    PASSWORD = "password"

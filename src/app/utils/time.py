from __future__ import annotations

from datetime import UTC, datetime


def utc_now() -> datetime:
    """Return the current UTC datetime as a timezone-aware object."""
    return datetime.now(UTC)

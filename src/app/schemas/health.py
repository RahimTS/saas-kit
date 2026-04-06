from __future__ import annotations

from pydantic import BaseModel


class HealthResponse(BaseModel):
    """Response schema for the liveness health endpoint."""

    status: str
    version: str


class ReadyResponse(BaseModel):
    """Response schema for the readiness health endpoint."""

    status: str
    checks: dict[str, str]

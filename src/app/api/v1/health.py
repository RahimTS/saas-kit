from __future__ import annotations

from fastapi import APIRouter
from sqlalchemy import text

from src.app.api.dependencies import DbSession
from src.app.core.config import settings
from src.app.schemas.health import HealthResponse, ReadyResponse

router = APIRouter(tags=["health"])


@router.get("/health", response_model=HealthResponse)
async def health() -> HealthResponse:
    """Liveness probe — confirms the application process is running.

    Returns:
        HealthResponse with status and current app version.
    """
    return HealthResponse(status="healthy", version=settings.APP_VERSION)


@router.get("/ready", response_model=ReadyResponse)
async def ready(session: DbSession) -> ReadyResponse:
    """Readiness probe — confirms the app can serve traffic (DB reachable).

    Args:
        session: Injected async database session.

    Returns:
        ReadyResponse with per-dependency check results.
    """
    try:
        await session.execute(text("SELECT 1"))
        db_status = "ok"
    except Exception:
        db_status = "error"

    return ReadyResponse(
        status="ready" if db_status == "ok" else "not ready",
        checks={"database": db_status},
    )

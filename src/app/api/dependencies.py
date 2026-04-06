from __future__ import annotations

from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.app.core.database import get_db

# Re-export get_db as a FastAPI dependency
DbSession = Annotated[AsyncSession, Depends(get_db)]


async def get_current_user() -> None:
    """Stub for current user dependency.

    Returns:
        None — JWT authentication is implemented in Phase 2.
    """
    # TODO: Phase 2 — implement JWT token validation and return User
    return None

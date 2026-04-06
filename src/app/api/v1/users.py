from __future__ import annotations

import uuid

from fastapi import APIRouter, HTTPException, status

from src.app.api.dependencies import DbSession
from src.app.core.exceptions import ConflictException, NotFoundException
from src.app.schemas.base import PaginatedResponse
from src.app.schemas.user import UserCreate, UserRead, UserUpdate
from src.app.services.user import UserService

router = APIRouter(tags=["users"])


@router.post("/", response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def create_user(data: UserCreate, session: DbSession) -> UserRead:
    """Create a new user."""
    try:
        return await UserService(session).create_user(data)
    except ConflictException as exc:
        raise HTTPException(status_code=409, detail=exc.detail) from exc


@router.get("/", response_model=PaginatedResponse[UserRead])
async def list_users(
    session: DbSession,
    page: int = 1,
    size: int = 20,
) -> PaginatedResponse[UserRead]:
    """List users with pagination."""
    users, total = await UserService(session).get_users(page=page, size=size)
    return PaginatedResponse(items=users, total=total, page=page, size=size)


@router.get("/{user_id}", response_model=UserRead)
async def get_user(user_id: uuid.UUID, session: DbSession) -> UserRead:
    """Get a single user by ID."""
    try:
        return await UserService(session).get_user(user_id)
    except NotFoundException as exc:
        raise HTTPException(status_code=404, detail=exc.detail) from exc


@router.put("/{user_id}", response_model=UserRead)
async def update_user(
    user_id: uuid.UUID,
    data: UserUpdate,
    session: DbSession,
) -> UserRead:
    """Update a user's fields."""
    try:
        return await UserService(session).update_user(user_id, data)
    except NotFoundException as exc:
        raise HTTPException(status_code=404, detail=exc.detail) from exc


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: uuid.UUID, session: DbSession) -> None:
    """Delete a user by ID."""
    try:
        await UserService(session).delete_user(user_id)
    except NotFoundException as exc:
        raise HTTPException(status_code=404, detail=exc.detail) from exc

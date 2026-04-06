from __future__ import annotations

import uuid

from pydantic import BaseModel, ConfigDict, EmailStr

from src.app.schemas.base import TimestampSchema


class UserCreate(BaseModel):
    """Schema for creating a new user."""

    email: EmailStr
    password: str
    full_name: str | None = None


class UserRead(TimestampSchema):
    """Schema for reading user data (response model)."""

    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    email: str
    full_name: str | None
    is_active: bool
    is_verified: bool
    role: str


class UserUpdate(BaseModel):
    """Schema for updating an existing user."""

    full_name: str | None = None
    email: EmailStr | None = None

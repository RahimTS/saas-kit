from __future__ import annotations

from datetime import datetime
from typing import Generic, TypeVar

from pydantic import BaseModel, ConfigDict

T = TypeVar("T")


class TimestampSchema(BaseModel):
    """Mixin schema providing created_at and updated_at fields."""

    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class PaginatedResponse(BaseModel, Generic[T]):
    """Generic paginated response wrapper.

    Attributes:
        items: List of items on the current page.
        total: Total number of items across all pages.
        page: Current page number (1-indexed).
        size: Number of items per page.
    """

    items: list[T]
    total: int
    page: int
    size: int

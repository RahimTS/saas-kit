from __future__ import annotations

import uuid
from typing import Generic, TypeVar

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.app.models.base import Base

ModelT = TypeVar("ModelT", bound=Base)


class BaseRepository(Generic[ModelT]):
    """Generic async CRUD repository.

    Subclasses set the model type via the Generic parameter.
    The session is provided per-request by the FastAPI dependency.

    Args:
        model: The SQLAlchemy model class this repository manages.
        session: An active async database session.
    """

    def __init__(self, model: type[ModelT], session: AsyncSession) -> None:
        self.model = model
        self.session = session

    async def get_by_id(self, id: uuid.UUID) -> ModelT | None:  # noqa: A002
        """Return the instance with the given primary key, or None."""
        result = await self.session.execute(
            select(self.model).where(self.model.id == id)  # type: ignore[attr-defined]
        )
        return result.scalar_one_or_none()

    async def get_all(self, offset: int = 0, limit: int = 20) -> list[ModelT]:
        """Return a paginated list of instances."""
        result = await self.session.execute(
            select(self.model).offset(offset).limit(limit)
        )
        return list(result.scalars().all())

    async def create(self, **kwargs: object) -> ModelT:
        """Create and persist a new instance.

        Args:
            **kwargs: Column values for the new instance.

        Returns:
            The newly created and refreshed instance.
        """
        instance = self.model(**kwargs)
        self.session.add(instance)
        await self.session.flush()
        await self.session.refresh(instance)
        return instance

    async def update(self, instance: ModelT, **kwargs: object) -> ModelT:
        """Update an existing instance with the provided values.

        Args:
            instance: The model instance to update.
            **kwargs: Column values to update.

        Returns:
            The updated and refreshed instance.
        """
        for key, value in kwargs.items():
            setattr(instance, key, value)
        self.session.add(instance)
        await self.session.flush()
        await self.session.refresh(instance)
        return instance

    async def delete(self, instance: ModelT) -> None:
        """Delete an instance from the database.

        Args:
            instance: The model instance to delete.
        """
        await self.session.delete(instance)
        await self.session.flush()

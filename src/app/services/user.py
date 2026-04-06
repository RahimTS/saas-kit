from __future__ import annotations

import uuid

from sqlalchemy.ext.asyncio import AsyncSession

from src.app.core.exceptions import ConflictException, NotFoundException
from src.app.repositories.user import UserRepository
from src.app.schemas.user import UserCreate, UserRead, UserUpdate


class UserService:
    """Business logic layer for user operations.

    Args:
        session: An active async database session.
    """

    def __init__(self, session: AsyncSession) -> None:
        self._repo = UserRepository(session)

    async def get_user(self, user_id: uuid.UUID) -> UserRead:
        """Return a user by ID.

        Args:
            user_id: The user's UUID primary key.

        Returns:
            UserRead schema populated from the database.

        Raises:
            NotFoundException: If no user exists with the given ID.
        """
        user = await self._repo.get_by_id(user_id)
        if user is None:
            raise NotFoundException(f"User {user_id} not found")
        return UserRead.model_validate(user)

    async def get_users(
        self, page: int = 1, size: int = 20
    ) -> tuple[list[UserRead], int]:
        """Return a paginated list of users.

        Args:
            page: 1-indexed page number.
            size: Number of items per page.

        Returns:
            A tuple of (list of UserRead, total count).
        """
        offset = (page - 1) * size
        users = await self._repo.get_all(offset=offset, limit=size)
        # Total count: for Phase 1, return len of fetched + offset as approximation
        # A proper COUNT query will be added when needed
        total = offset + len(users)
        return [UserRead.model_validate(u) for u in users], total

    async def create_user(self, data: UserCreate) -> UserRead:
        """Create a new user.

        Password hashing is stubbed for Phase 1; bcrypt is added in Phase 2.

        Args:
            data: Validated user creation data.

        Returns:
            UserRead schema of the created user.

        Raises:
            ConflictException: If a user with the given email already exists.
        """
        existing = await self._repo.get_by_email(data.email)
        if existing is not None:
            raise ConflictException(f"User with email {data.email} already exists")

        # TODO: Phase 2 — replace stub with bcrypt hash
        hashed_password = "hashed_" + data.password

        user = await self._repo.create(
            email=data.email,
            hashed_password=hashed_password,
            full_name=data.full_name,
        )
        return UserRead.model_validate(user)

    async def update_user(self, user_id: uuid.UUID, data: UserUpdate) -> UserRead:
        """Update an existing user's fields.

        Args:
            user_id: The user's UUID primary key.
            data: Fields to update (only non-None values are applied).

        Returns:
            UserRead schema of the updated user.

        Raises:
            NotFoundException: If no user exists with the given ID.
        """
        user = await self._repo.get_by_id(user_id)
        if user is None:
            raise NotFoundException(f"User {user_id} not found")

        updates = data.model_dump(exclude_none=True)
        if updates:
            user = await self._repo.update(user, **updates)
        return UserRead.model_validate(user)

    async def delete_user(self, user_id: uuid.UUID) -> None:
        """Delete a user by ID.

        Args:
            user_id: The user's UUID primary key.

        Raises:
            NotFoundException: If no user exists with the given ID.
        """
        user = await self._repo.get_by_id(user_id)
        if user is None:
            raise NotFoundException(f"User {user_id} not found")
        await self._repo.delete(user)

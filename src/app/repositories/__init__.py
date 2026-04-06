"""Data access repositories."""

from src.app.repositories.base import BaseRepository
from src.app.repositories.user import UserRepository

__all__ = ["BaseRepository", "UserRepository"]

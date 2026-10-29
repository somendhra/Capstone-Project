"""
User service - user management operations.
"""

import logging

from sqlalchemy.ext.asyncio import AsyncSession

from app.errors.handlers import NotFoundError
from app.repositories.user_repo import UserRepository
from app.schemas.auth import UserResponse

logger = logging.getLogger(__name__)


class UserService:
    """User management operations."""

    def __init__(self, session: AsyncSession):
        self.session = session
        self.user_repo = UserRepository(session)

    async def get_user(self, user_id: str) -> UserResponse:
        """Get user by ID."""
        user = await self.user_repo.get_by_id(user_id)
        if user is None:
            raise NotFoundError("User", user_id)

        first_lang = None
        prof_level = None
        if user.learner_metadata:
            first_lang = user.learner_metadata.first_language
            prof_level = user.learner_metadata.proficiency_level

        return UserResponse(
            id=user.id,
            email=user.email,
            full_name=user.full_name,
            role=user.role.value,
            is_active=user.is_active,
            first_language=first_lang,
            proficiency_level=prof_level,
        )

    async def get_total_users(self) -> int:
        """Get total user count."""
        return await self.user_repo.count()

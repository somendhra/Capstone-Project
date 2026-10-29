"""
Authentication service - handles registration, login, and token management.
"""

import logging

from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.password import hash_password, verify_password
from app.auth.jwt import create_access_token, create_refresh_token, decode_token
from app.errors.handlers import AuthenticationError, ConflictError, NotFoundError
from app.models.user import User, UserRole
from app.models.learner_metadata import LearnerMetadata
from app.repositories.user_repo import UserRepository
from app.schemas.auth import (
    LoginRequest,
    RegisterRequest,
    TokenResponse,
    UserResponse,
)

logger = logging.getLogger(__name__)


class AuthService:
    """Handles user authentication and registration."""

    def __init__(self, session: AsyncSession):
        self.session = session
        self.user_repo = UserRepository(session)

    async def register(self, request: RegisterRequest) -> UserResponse:
        """
        Register a new user.
        Raises ConflictError if email already exists.
        """
        # Check for existing email
        if await self.user_repo.email_exists(request.email):
            raise ConflictError(f"Email '{request.email}' is already registered")

        # Create user
        user = User(
            email=request.email,
            password_hash=hash_password(request.password),
            full_name=request.full_name,
            role=UserRole(request.role),
        )
        user = await self.user_repo.create(user)

        # Create learner metadata if provided
        if request.first_language or request.proficiency_level:
            metadata = LearnerMetadata(
                user_id=user.id,
                first_language=request.first_language,
                proficiency_level=request.proficiency_level,
            )
            self.session.add(metadata)
            await self.session.flush()

        logger.info("User registered: %s (%s)", user.email, user.role.value)

        return UserResponse(
            id=user.id,
            email=user.email,
            full_name=user.full_name,
            role=user.role.value,
            is_active=user.is_active,
            first_language=request.first_language,
            proficiency_level=request.proficiency_level,
        )

    async def login(self, request: LoginRequest) -> TokenResponse:
        """
        Authenticate user and return JWT tokens.
        Raises AuthenticationError if credentials are invalid.
        """
        user = await self.user_repo.get_by_email(request.email)

        if user is None or not verify_password(request.password, user.password_hash):
            raise AuthenticationError("Invalid email or password")

        if not user.is_active:
            raise AuthenticationError("Account is deactivated")

        # Create tokens
        token_data = {"sub": user.id, "email": user.email, "role": user.role.value}
        access_token = create_access_token(token_data)
        refresh_token = create_refresh_token(token_data)

        logger.info("User logged in: %s", user.email)

        return TokenResponse(
            access_token=access_token,
            refresh_token=refresh_token,
        )

    async def refresh(self, refresh_token: str) -> TokenResponse:
        """
        Refresh access token using a valid refresh token.
        """
        payload = decode_token(refresh_token)
        if payload is None or payload.get("type") != "refresh":
            raise AuthenticationError("Invalid refresh token")

        user_id = payload.get("sub")
        user = await self.user_repo.get_by_id(user_id)
        if user is None or not user.is_active:
            raise AuthenticationError("User not found or deactivated")

        token_data = {"sub": user.id, "email": user.email, "role": user.role.value}
        new_access = create_access_token(token_data)
        new_refresh = create_refresh_token(token_data)

        return TokenResponse(access_token=new_access, refresh_token=new_refresh)

    async def get_current_user(self, user_id: str) -> UserResponse:
        """Get user info by ID."""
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

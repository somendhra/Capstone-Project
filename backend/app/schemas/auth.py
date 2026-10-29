"""
Authentication schemas for registration, login, and token responses.
"""

from pydantic import BaseModel, EmailStr, Field


class RegisterRequest(BaseModel):
    """User registration request."""
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
    full_name: str = Field(min_length=1, max_length=255)
    role: str = Field(default="learner", pattern="^(learner|teacher|admin)$")
    first_language: str | None = Field(default=None, max_length=100)
    proficiency_level: str | None = Field(default=None, max_length=50)


class LoginRequest(BaseModel):
    """User login request."""
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    """JWT token response."""
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class RefreshRequest(BaseModel):
    """Token refresh request."""
    refresh_token: str


class UserResponse(BaseModel):
    """User info response (safe — no password hash)."""
    id: str
    email: str
    full_name: str
    role: str
    is_active: bool
    first_language: str | None = None
    proficiency_level: str | None = None

    model_config = {"from_attributes": True}

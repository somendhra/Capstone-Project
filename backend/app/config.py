"""
Application configuration loaded from environment variables.
Uses pydantic-settings for type-safe configuration with validation.
"""

from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables or .env file."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # ---- Application ----
    app_name: str = "writing-assessment"
    app_env: str = "development"
    app_debug: bool = True
    app_host: str = "0.0.0.0"
    app_port: int = 8000

    # ---- Database ----
    db_type: str = "sqlite"  # "sqlite" or "mysql"
    db_host: str = "localhost"
    db_port: int = 3306
    db_name: str = "writing_assessment"
    db_user: str = "root"
    db_password: str = ""
    db_echo: bool = False

    # ---- Authentication ----
    jwt_secret_key: str = "CHANGE_THIS_TO_A_RANDOM_SECRET_KEY_FOR_JWT_SECURITY_12345"
    jwt_algorithm: str = "HS256"
    jwt_access_token_expire_minutes: int = 30
    jwt_refresh_token_expire_days: int = 7

    # ---- Frontend ----
    frontend_url: str = "http://localhost:5173"
    cors_origins: str = "http://localhost:5173,http://localhost:3000,http://127.0.0.1:5173"

    # ---- ML ----
    ml_model_dir: str = "./artifacts/models"
    ml_max_sequence_length: int = 512
    ml_batch_size: int = 16
    ml_device: str = "cpu"

    # ---- Logging ----
    log_level: str = "INFO"
    log_format: str = "json"

    @property
    def database_url(self) -> str:
        """Construct async database connection URL."""
        if self.db_type == "mysql" and self.db_password:
            return (
                f"mysql+aiomysql://{self.db_user}:{self.db_password}"
                f"@{self.db_host}:{self.db_port}/{self.db_name}"
            )
        return "sqlite+aiosqlite:///./writing_assessment.db"

    @property
    def database_url_sync(self) -> str:
        """Construct sync database connection URL."""
        if self.db_type == "mysql" and self.db_password:
            return (
                f"mysql+pymysql://{self.db_user}:{self.db_password}"
                f"@{self.db_host}:{self.db_port}/{self.db_name}"
            )
        return "sqlite:///./writing_assessment.db"

    @property
    def cors_origin_list(self) -> list[str]:
        """Parse CORS origins from comma-separated string."""
        return [origin.strip() for origin in self.cors_origins.split(",")]


@lru_cache
def get_settings() -> Settings:
    """Get cached application settings instance."""
    return Settings()

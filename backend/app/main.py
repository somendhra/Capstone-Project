"""
Multi-Dimensional Writing Proficiency Assessment System
FastAPI Application Factory

This is the main entry point for the backend API server.
"""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.database.session import init_db, close_db
from app.errors.handlers import register_error_handlers

# API route imports
from app.api.auth import router as auth_router
from app.api.essays import router as essays_router
from app.api.assessments import router as assessments_router
from app.api.feedback import router as feedback_router
from app.api.teacher import router as teacher_router
from app.api.admin import router as admin_router
from app.api.health import router as health_router

settings = get_settings()

# Configure logging
logging.basicConfig(
    level=getattr(logging, settings.log_level.upper(), logging.INFO),
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan: startup and shutdown events."""
    # Startup
    logger.info("Starting %s (%s)", settings.app_name, settings.app_env)
    await init_db()
    logger.info("Database initialized")
    yield
    # Shutdown
    logger.info("Shutting down %s", settings.app_name)
    await close_db()


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""

    app = FastAPI(
        title="Writing Assessment API",
        description=(
            "Multi-Dimensional Writing Proficiency Assessment System. "
            "Assesses learner essays across multiple writing dimensions "
            "and provides dimension-specific actionable feedback."
        ),
        version="0.1.0",
        lifespan=lifespan,
        docs_url="/docs",
        redoc_url="/redoc",
    )

    # CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origin_list,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Register error handlers
    register_error_handlers(app)

    # Register API routes under /api/v1
    api_prefix = "/api/v1"
    app.include_router(auth_router, prefix=api_prefix)
    app.include_router(essays_router, prefix=api_prefix)
    app.include_router(assessments_router, prefix=api_prefix)
    app.include_router(feedback_router, prefix=api_prefix)
    app.include_router(teacher_router, prefix=api_prefix)
    app.include_router(admin_router, prefix=api_prefix)
    app.include_router(health_router, prefix=api_prefix)

    logger.info("Application created with %d routes", len(app.routes))

    return app


# Create the application instance
app = create_app()

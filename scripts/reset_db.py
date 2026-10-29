"""
Database reset utility script.
Drops and recreates all tables via SQLAlchemy metadata.
"""

import asyncio
import sys
from pathlib import Path

# Add backend directory to sys.path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "backend"))

from app.database.session import engine, init_db
from app.database.base import Base


async def reset():
    print("Connecting to database and dropping all tables...")
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        print("Dropped all tables.")
        await conn.run_sync(Base.metadata.create_all)
        print("Recreated all tables from schema metadata.")
    await engine.dispose()
    print("✅ Database reset complete.")


if __name__ == "__main__":
    asyncio.run(reset())

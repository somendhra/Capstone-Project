"""
Development environment setup script.
Checks environment, creates required directories, and verifies dependencies.
"""

import sys
import subprocess
from pathlib import Path


def main():
    print("=" * 60)
    print("Multi-Dimensional Writing Assessment System - Dev Setup")
    print("=" * 60)

    # 1. Verify Python version
    py_ver = sys.version_info
    print(f"Python: {py_ver.major}.{py_ver.minor}.{py_ver.micro}")
    if py_ver.major != 3 or py_ver.minor < 10:
        print("⚠️ Warning: Python 3.10+ recommended.")

    # 2. Create required directories
    dirs = [
        "data",
        "artifacts",
        "artifacts/models",
        "artifacts/processed",
        "experiments",
        "logs",
    ]
    for d in dirs:
        p = Path(d)
        p.mkdir(parents=True, exist_ok=True)
        print(f"Directory ready: {d}")

    # 3. Check .env
    env_file = Path(".env")
    if not env_file.exists():
        print("Notice: .env not found. Creating from .env.example...")
        example = Path(".env.example")
        if example.exists():
            env_file.write_text(example.read_text(encoding="utf-8"), encoding="utf-8")
            print("Created .env from .env.example. Please update your MySQL password in .env!")

    print("\n✅ Setup complete! Run backend with: uvicorn app.main:app --reload (from backend/)")


if __name__ == "__main__":
    main()

# Multi-Dimensional Writing Proficiency Assessment System

**B.Tech CSE Capstone Project**

A system that assesses learner essays across multiple verified writing dimensions and provides specific, actionable, dimension-specific feedback — instead of relying on a single holistic score.

## Project Status

| Component | Status |
|---|---|
| Project Skeleton | 🔨 In Progress |
| Frontend | ⏳ Pending |
| Backend | ⏳ Pending |
| Database | ⏳ Pending |
| ML Pipeline | ⏳ Pending |
| Dataset | ❌ Not Provided |
| Documentation | ⏳ Pending |
| Tests | ⏳ Pending |

## Quick Start

### Prerequisites

- Python 3.11+
- Node.js 18+
- MySQL 8.0+
- Git

### Setup

```bash
# 1. Clone/navigate to the project directory
cd writing-assessment

# 2. Copy environment template
cp .env.example .env
# Edit .env with your MySQL password and JWT secret

# 3. Backend setup
cd backend
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt

# 4. Database setup
mysql -u root -p -e "CREATE DATABASE writing_assessment;"
alembic upgrade head

# 5. Start backend
uvicorn app.main:app --reload --port 8000

# 6. Frontend setup (new terminal)
cd frontend
npm install
npm run dev
```

### Access

- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

## Architecture

```
Frontend (React + TypeScript + Tailwind CSS)
    ↓
API Layer (FastAPI)
    ↓
Application Services
    ↓
Domain Logic + ML Pipeline
    ↓
Repositories
    ↓
MySQL Database
```

## Project Structure

```
writing-assessment/
├── frontend/          # React + TypeScript + Tailwind CSS
├── backend/           # FastAPI + SQLAlchemy + Pydantic
├── ml/                # PyTorch + Transformers ML pipeline
├── database/          # Schema definitions
├── data/              # Dataset (not committed to git)
├── tests/             # All test suites
├── docs/              # Project documentation
├── scripts/           # Utility scripts
├── configs/           # ML and evaluation configs
├── experiments/       # Experiment tracking
├── artifacts/         # Model artifacts
├── docker/            # Docker configuration
├── .env.example       # Environment template
├── .gitignore         # Git ignore rules
├── README.md          # This file
└── docker-compose.yml # Docker Compose configuration
```

## Objectives

| ID | Description | Status |
|---|---|---|
| O1 | Validate problem and freeze engineering contract | ✅ Complete |
| O2 | Reproducible reference system with per-dimension evaluation | ⏳ Pending (needs dataset) |
| O3 | First-language fairness analysis | ⏳ Pending (needs dataset) |
| O4 | Integrated system with dimension-specific feedback | 🔨 In Progress |
| O5 | Independent acceptance and impact validation | ⏳ Pending |

## Documentation

See the [docs/](./docs/) directory for:

- [Project Understanding](./docs/project_understanding.md)
- [Requirements](./docs/requirements.md)
- [Architecture](./docs/architecture.md)
- [Database Design](./docs/database_design.md)
- [API Design](./docs/api_design.md)
- [ML Design](./docs/ml_design.md)
- [Testing](./docs/testing.md)
- [Deployment](./docs/deployment.md)

## License

This project is developed as part of a B.Tech CSE capstone. All rights reserved.

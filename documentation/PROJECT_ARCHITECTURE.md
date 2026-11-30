# Project Architecture

This architecture reflects the source code currently present. It does not show a trained ML service, queue, external dataset, or fairness-processing pipeline because none is implemented.

## Overall system architecture

See the editable source: [figures/overall_system_architecture.mmd](./figures/overall_system_architecture.mmd).

```mermaid
flowchart TD
    U[Browser / learner, teacher, admin]
    FE[React + TypeScript SPA]
    V[Vite dev server and /api proxy]
    API[FastAPI /api/v1]
    S[Application services]
    D[TextPreprocessor, PrototypeScorer, DimensionValidator, FeedbackGenerator]
    R[Repositories and SQLAlchemy ORM]
    DB[(SQLite default; MySQL option)]
    U --> FE --> V --> API --> S
    S --> D
    S --> R --> DB
    D --> S --> API --> V --> FE --> U
```

In development, Vite serves the frontend on port 5173 and proxies `/api` to FastAPI on port 8000. In the deployment configuration, Docker Compose describes MySQL, the backend container, and an Nginx frontend reverse proxy. The code default remains SQLite. Source: `frontend/vite.config.ts`, `frontend/src/services/api.ts`, `backend/app/main.py`, `backend/app/config.py`, `docker-compose.yml`, `docker/nginx.conf`.

## Component boundaries

| Component | Current responsibility | Evidence |
|---|---|---|
| React UI | Forms, session state, route guards, assessment/result/history and teacher/admin views | `frontend/src/` |
| API client | Axios calls under `/api/v1`, JWT attachment/refresh handling | `frontend/src/services/api.ts` |
| FastAPI routes | HTTP request/response boundary and dependency-based authentication/roles | `backend/app/api/`, `backend/app/main.py` |
| Services | Registration, essays, assessment orchestration, feedback retrieval, experiment/fairness retrieval | `backend/app/services/` |
| Domain | Text cleanup, heuristic score generation, range/confidence warnings, feedback templates | `backend/app/domain/` |
| Persistence | Async SQLAlchemy session, repositories, models and relationships | `backend/app/database/`, `backend/app/repositories/`, `backend/app/models/` |
| Database | SQLite local database; MySQL configuration/schema and Compose option | `backend/app/config.py`, `database/schema.sql`, `docker-compose.yml` |

## Implemented route groups

Routes are registered under `/api/v1` in `backend/app/main.py`:

- `/auth`: register, login, refresh, current-user lookup.
- `/essays`: submit and retrieve/list essays.
- `/assessments`: create and retrieve/list assessments.
- `/feedback`: retrieve feedback for an assessment.
- `/teacher`: review essays and associated assessments.
- `/admin`: system status, experiment registry, fairness report.
- `/health`: basic health response. The health payload currently reports database connected and ML model not trained.

## Data stores and model relationships

The main persisted relationships are User → Essays/Assessments; Essay → Assessments/ExpertRatings; Assessment → DimensionScores/FeedbackItems; ModelVersion → Assessments/Experiments; Experiment → EvaluationRuns; EvaluationRun → FairnessResults/CalibrationResults. These latter research/evaluation entities are modeled, but their database tables contain zero rows in the inspected snapshot.

## Architecture limitations

- Assessment is synchronous; no queue/worker is implemented.
- `ml/` source is missing even though the evaluation runner and backend Dockerfile refer to it.
- SQLite is the local default, but the backend requirements do not list `aiosqlite`.
- Existing routes/models do not implement the complete target six-dimension rubric and ownership checks should be verified before deployment.
- The database is initialized through SQLAlchemy `create_all`; no real Alembic revision is present.

## Related editable diagrams

See `figures/` for the overall architecture, workflow, data flow, use case, activity, sequence, and component diagrams.

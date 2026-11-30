# Implementation Details

## Languages, frameworks, and dependencies

| Layer | Technologies found in manifests/source |
|---|---|
| Backend | Python; FastAPI 0.115.12; Uvicorn 0.34.2; SQLAlchemy async 2.0.40; Alembic 1.15.2; Pydantic 2.11.3; pydantic-settings 2.9.1 |
| Auth | python-jose, passlib/bcrypt; JWT access/refresh tokens and password hashing |
| Data/ML dependencies listed | pandas 2.2.3, NumPy 2.2.6, scikit-learn 1.7.0, SciPy 1.15.3, PyTorch 2.10.0, Transformers 5.1.0 |
| Frontend | TypeScript/JavaScript; React 19.2.8; React Router 7.18.3; Axios 1.20.0; Recharts 3.10.1 |
| Frontend build/style | Vite 8.2.2; TypeScript ~6.0.2; Tailwind CSS 4.3.3; Oxlint 1.79.0 |
| Persistence/deploy | SQLite default, MySQL 8 Compose service, Dockerfiles and Nginx configuration |

Sources: [backend/requirements.txt](../backend/requirements.txt), [frontend/package.json](../frontend/package.json), [backend/app/config.py](../backend/app/config.py), [docker-compose.yml](../docker-compose.yml). A package listed as a dependency is not evidence that it is used in an active model implementation.

## Module-wise implementation table

| Module/file area | Responsibility | Current status |
|---|---|---|
| `frontend/src/pages/` | Welcome, login/register, submit essay, assessment result/history, teacher and admin views | Present; API-backed pages exist. |
| `frontend/src/components/` | Layout, form controls, score cards, radar visualization, feedback panels, guards | Present. |
| `frontend/src/context/AuthContext.tsx` | Login/register/logout and local token/user state | Present. |
| `frontend/src/services/` | REST client wrappers for auth, essay, assessment, admin routes | Present. |
| `backend/app/main.py` and `backend/app/api/` | FastAPI app factory and route registration | Present. |
| `backend/app/auth/` | JWT token handling, password hashing, role dependencies | Present; production policy/testing remains needed. |
| `backend/app/services/essay_service.py` | Preprocess, validate and persist submitted essay | Present. |
| `backend/app/services/assessment_service.py` | Orchestrate prototype score, validation, feedback and persistence | Present. |
| `backend/app/domain/text_preprocessor.py` | Unicode and whitespace normalization, word/sentence counts, length limits | Present. |
| `backend/app/domain/prototype_scorer.py` | Four text-statistic scoring proxies, 1–6 values | Present; not ML. |
| `backend/app/domain/dimension_validator.py` | Range checks, confidence warnings, score-spread collapse warning | Present. |
| `backend/app/domain/feedback_generator.py` | Templates for coherence, vocabulary, grammar, argumentation | Present; not essay-span grounded. |
| `backend/app/models/` | User, essay, assessment, scores, feedback, and research tracking entities | Present; many evaluation tables empty. |
| `backend/app/repositories/` | SQLAlchemy data access | Present. |
| `backend/app/schemas/` | API request/response schemas | Present. |
| `scripts/run_evaluation.py` | Intended offline data/model evaluation entry point | Incomplete: imports absent `ml` package. |
| `scripts/test_live_api.py` | Live registration/essay/assessment/admin integration script | Present; not run in this inspection because it writes records. |
| `tests/` | Automated unit/integration/browser tests | No test source tree found. |

## Implemented scoring algorithm

For essay whitespace-token count \(W\), sentence count \(S\) (at least 1), unique lowercased tokens \(U\), and average sentence length \(L=W/S\), the current scorer computes raw proxies:

- coherence: \(\min(S/5,1)\)
- vocabulary: \(U/\max(W,1)\)
- grammar: 0.3 if \(L<5\), 0.4 if \(L>35\), otherwise \(\min(L/20,1)\)
- argumentation: \(\min(W/500,1)\)

Each raw value is mapped to a 1–6 interval as `round(1 + 5 * raw, 1)`, then clamped. Every score has confidence 0.1 and is marked prototype. This is transparent deterministic logic but does not estimate a validated rubric construct.

## Important implementation discrepancies

1. Requirements specify six dimensions on 0–10; scorer implements four on 1–6.
2. Requirements specify an overall mean of six dimensions; no overall field or calculation exists in the active assessment model/service.
3. There is no assignment prompt field, so Task Fulfillment cannot be evaluated.
4. Argumentation currently uses essay length as its proxy.
5. Feedback is selected by score band and generic templates; it does not point to detected evidence in the essay.
6. Registration schema permits learner/teacher/admin role values; role policy must be hardened for any public production use.
7. Feedback lookup accepts an assessment ID without applying a user-ownership check in the inspected service; verify access controls.

## Software and hardware requirements

The root README lists Python 3.11+, Node.js 18+, MySQL 8.0+, and Git. A setup script warns only below Python 3.10, so the Python minimum needs reconciliation. Docker configuration uses Python 3.11 and Node 20 images. The ML config selects CPU and sets a 4 GB maximum memory envelope; no actual hardware benchmark or GPU requirement is recorded.

## Execution workflow

From `backend/`: install `requirements.txt`, then run `uvicorn app.main:app --reload --port 8000`. From `frontend/`: install npm dependencies and run `npm run dev`. The intended browser/API endpoints are `http://localhost:5173`, `http://localhost:8000`, and `http://localhost:8000/docs`. Deployment details are in [README.md](../README.md); successful Docker build is not evidenced.

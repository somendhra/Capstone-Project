# Project File Inventory

## Scope and source of truth

The baseline inventory of all 163 pre-documentation project files (excluding `.git`, caches, installed dependencies, and virtual environments) is recorded in [CAPSTONE_PROJECT_DATA_EXTRACTION.md, Section 17](../CAPSTONE_PROJECT_DATA_EXTRACTION.md#17-complete-project-file-inventory). That report is the detailed file-by-file inventory and describes source purposes and existing assets.

## Existing source areas

| Path | Contents |
|---|---|
| `backend/app/api/` | FastAPI auth, essay, assessment, feedback, teacher, admin and health routes. |
| `backend/app/auth/` | JWT, password hashing and role dependencies. |
| `backend/app/domain/` | Preprocessor, prototype scorer, dimension validator and feedback templates. |
| `backend/app/models/` | SQLAlchemy user, essay, assessment, feedback and research/evaluation models. |
| `backend/app/repositories/` | Database repositories. |
| `backend/app/schemas/` | Pydantic API schemas. |
| `backend/app/services/` | Auth, essay, assessment, feedback, fairness, experiment and user services. |
| `backend/alembic/` | Alembic environment; versions directory only has `.gitkeep`. |
| `configs/` | ML/evaluation YAML configuration; values are partly placeholders. |
| `data/` | Dataset README says not provided; `.gitkeep`. |
| `database/` | MySQL schema and reset SQL. |
| `docs/` | `project_plan.md`, `project_requirements.md`. |
| `docker/` | Backend/frontend Dockerfiles and Nginx config. |
| `frontend/src/` | React app, pages, components, context, hooks, service wrappers, types and styling. |
| `frontend/public/` | Favicon and icon sheet. |
| `frontend/dist/` | Existing generated frontend bundle and assets; preserve when building. |
| `scripts/` | Database reset, setup, evaluation runner and live API test script. |
| `artifacts/`, `experiments/` | `.gitkeep` only. |

## Existing image/build assets

`frontend/src/assets/hero.png`, `react.svg`, `vite.svg`; `frontend/public/favicon.svg`, `icons.svg`; duplicated favicon/icons under `frontend/dist/`; pre-existing bundle `frontend/dist/assets/index-BmXkAHbo.js` and CSS `index-DjsfSzny.css`. No saved project architecture/experiment diagram was found.

## Missing expected areas

No `ml/` package, `tests/` tree, notebooks, raw dataset, generated model checkpoint, bibliography or stored paper documents were found.

## Files created for this documentation request

- Root: `CAPSTONE_FINAL_STATUS.md`.
- Documentation: `documentation/PROJECT_OVERVIEW.md`, `PROJECT_ARCHITECTURE.md`, `IMPLEMENTATION_DETAILS.md`, `METHODOLOGY.md`, `DATA_ANALYSIS.md`, `TESTING_AND_RESULTS.md`, `LITERATURE_SURVEY.md`, `RESEARCH_REFERENCES.bib`, `RESEARCH_GAP.md`, `FUTURE_SCOPE.md`, `MISSING_INFORMATION.md`, `PROJECT_FILE_INVENTORY.md`, `CAPSTONE_MASTER_REPORT.md`.
- Diagrams: `documentation/figures/README.md` and seven `.mmd` Mermaid source files.
- Test cases: `documentation/test_cases/test_cases.md`.

The earlier [CAPSTONE_PROJECT_DATA_EXTRACTION.md](../CAPSTONE_PROJECT_DATA_EXTRACTION.md) and pre-existing untracked `docs/project_plan.md` were not overwritten.

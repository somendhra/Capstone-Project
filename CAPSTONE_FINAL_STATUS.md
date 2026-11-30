# Capstone Project Final Status

**Project title:** Multi-Dimensional Writing Proficiency Assessment System  
**Status:** Functional prototype; research and thesis evidence incomplete  
**Evidence snapshot:** Workspace and runtime checks performed 2026-11-26  
**Academic context:** B.Tech CSE Capstone; student states KL University. Verify the official institution/department wording and thesis template before submission.

> This status is based on inspected source/configuration and bounded, non-mutating checks. It does not claim unverified features, training, performance, fairness, or learning outcomes. Operational essay records have unknown provenance and are not represented as a research dataset.

## 1. Complete project description

An educational web application intended to assess writing across multiple dimensions and provide diagnostic feedback. The implemented product supports learner essay submission, stored assessment results, history, teacher/admin-oriented views, and deterministic prototype feedback. Intended requirements describe six dimensions (Grammar, Vocabulary, Coherence, Organization, Argument Quality, Task Fulfillment), a 0–10 range and an overall score; active implementation currently computes only four dimensions on a 1–6 scale.

## 2. Existing implementation status

### Completed and verified in source

- React/TypeScript SPA and Vite development configuration.
- FastAPI application and `/api/v1` route groups for auth, essays, assessments, feedback, teacher, admin and health.
- JWT/password-hash authentication components and role-oriented route dependencies.
- SQLAlchemy persistence; SQLite is the local default, with MySQL/Docker configuration present.
- Text preprocessing/length validation, four-trait heuristic score generation, range/confidence validation, score-band feedback generation.
- Seven completed prototype assessments are in the operational DB snapshot.
- Safe domain smoke assertions, HTTP health/root/proxy checks, and frontend lint were executed (details below).

### Partial, planned, or unavailable

- Six-dimension 0–10 rubric: requirements exist, active scorer is four-dimensional 1–6.
- Overall-score contract: specified in requirements, not implemented in the active scorer/model flow.
- Predictive model: not trained or present; health response says model not trained.
- Evaluation/fairness/calibration architecture: configuration and DB models exist, but no results/data.
- `scripts/run_evaluation.py`: incomplete because it imports missing `ml/` modules.
- Automated tests: no test source tree found.
- Database migration history: no real Alembic revision found.
- Dataset: `data/README.md` says not provided.

## 3. Completed modules

| Module | Status |
|---|---|
| Frontend routing, learner/teacher/admin views and API wrappers | Present; individual full browser flows not verified. |
| Authentication and role scaffolding | Present; production role-creation/access policy needs security verification. |
| Essay preprocessing/persistence | Present; boundary logic smoke-tested in memory. |
| Four-dimension deterministic prototype scorer | Present; output shape/range smoke-tested. |
| Dimension validation and templated feedback | Present; smoke-tested. |
| SQLite operational persistence | Present; read-only counts inspected. |
| Health endpoint and Vite proxy | HTTP 200 in smoke checks. |

See [documentation/IMPLEMENTATION_DETAILS.md](documentation/IMPLEMENTATION_DETAILS.md).

## 4. Technologies used

Python, FastAPI, Uvicorn, SQLAlchemy async, Alembic, Pydantic, JWT/password-hash dependencies; TypeScript/JavaScript, React, React Router, Axios, Vite, Tailwind and Recharts; SQLite default with MySQL/Docker/Nginx options. Machine-learning packages are declared in requirements, but their presence does not indicate an implemented or trained model.

## 5. Dataset requirements and availability

No separate original dataset was found. The operational DB snapshot contains 7 essays, 7 completed assessments, 28 dimension-score rows and 28 feedback rows, but provenance/consent are unknown. It lacks expert ratings and is not a verified training/evaluation set. No trained model checkpoint or model artifacts were found.

For defensible evaluation, obtain approved essays with prompt metadata, rubric anchors, multiple human ratings per dimension, rater protocol, documented consent/license and appropriately protected learner metadata. Keep synthetic examples limited to clearly labeled software tests.

## 6. Methodology and architecture

Current flow: browser React app → Vite `/api` proxy in development → FastAPI `/api/v1` → services → preprocessing/scoring/validation/feedback and SQLAlchemy repositories → SQLite default/MySQL option.

The active scoring proxies are sentence count for coherence, type-token ratio for vocabulary, average sentence length for grammar, and word count for argumentation. Each maps deterministically to 1–6 with confidence 0.1. This is a heuristic prototype, not a trained AI model.

Editable Mermaid architecture, workflow, data flow, use case, activity, sequence, and component diagrams are in [documentation/figures/](documentation/figures/).

## 7. Testing results

### Executed

- In-memory domain smoke assertions passed: valid minimum-length input, empty/short/too-long boundaries, four score outputs/ranges and flags, validator acceptance, feedback generation.
- Backend health endpoint: HTTP 200; database reported connected and model not trained.
- Frontend root and frontend API proxy: HTTP 200.
- `npm run lint`: exit 0 with five warnings and no errors.

### Not executed

- Mutating full live API test, to avoid adding records to the current DB.
- Unit/integration/browser E2E suite; no `tests/` tree.
- Frontend production build; it would overwrite existing `frontend/dist/`.
- Dataset/model evaluation, fairness, calibration and performance tests; required data/model/protocol are unavailable.
- Docker; unavailable in the environment, and backend Dockerfile references missing `ml/`.

Full case IDs, inputs, expectations and observed outcomes: [documentation/test_cases/test_cases.md](documentation/test_cases/test_cases.md).

## 8. Actual experimental findings

There are no valid model-performance experiments. No accuracy, precision, recall, F1, QWK, MAE/RMSE against expert scores, confusion matrix, fairness result, calibration result, or educational-impact measurement is available.

The operational DB has 7 completed prototype outputs. Their aggregate score means/ranges are listed in [documentation/DATA_ANALYSIS.md](documentation/DATA_ANALYSIS.md); these are descriptions of heuristic output, **not evidence of accuracy or quality**. No experiment chart was generated because the available rows have unknown provenance and no ground truth.

## 9. Available visualizations

- Existing UI assets: `frontend/src/assets/hero.png`, `react.svg`, `vite.svg`; public favicon/icons and pre-existing generated frontend bundle assets.
- No existing saved experiment graph or project architecture diagram was found.
- Seven new editable Mermaid diagrams under `documentation/figures/` illustrate inspected architecture/workflow only; they are not experimental plots.

## 10. Research references and research gap

The project workspace had no bibliography or saved papers. This documentation package includes 12 externally researched, DOI-linked references in APA-style survey summaries and BibTeX form: Rudner & Gagné (2000); Warschauer & Grimes (2008); Weigle (2013); Shermis (2014); Perelman (2014); Taghipour & Ng (2016); Ke & Ng (2019); Blanchard et al. (2013); Kumar & Boulanger (2020); Madnani et al. (2017); Attali (2015); and Zhai & Ma (2023).

They are new research materials for this report, not prior project references. Verify publisher/library details and read full texts before final thesis citation. Proposed gap is explicitly provisional; see [documentation/RESEARCH_GAP.md](documentation/RESEARCH_GAP.md).

## 11. Missing information

- Student names, roll numbers, formal department/branch designation, supervisor, co-supervisor and coordinator.
- Official institution template, citation style and evaluation/submission requirements.
- Dataset source, license/consent, task prompts, rubric definitions, human labels and rater agreement.
- Verified research gap, approved research question and (if needed) institutional ethics approval.
- Trained model, reproducible splits, model version and independent evaluation.
- Fairness/calibration evidence and uncertainty analysis.
- Automated test suite, clean deployment validation and measured runtime/performance.
- Resolution of target-vs-implementation scoring mismatch and backend integration/configuration gaps.

See [documentation/MISSING_INFORMATION.md](documentation/MISSING_INFORMATION.md).

## 12. Recommended improvements

1. **P0 — Establish research basis:** confirm a licensed/approved dataset, consent, prompts, rubric, multi-rater labels and research question.
2. **P0 — Freeze target contract:** align six dimensions, score scale, task fulfillment, overall-score formula, API schemas, DB and UI.
3. **P0 — Verify access control:** restrict privileged role creation and enforce record ownership for feedback/results.
4. **P1 — Build reproducible evaluation:** versioned data pipeline, leakage-aware splits, baseline and per-dimension metrics with uncertainty.
5. **P1 — Evaluate fairness/validity:** predefine subgroup analyses and interpret results with sample size and uncertainty.
6. **P1 — Implement evidence-based feedback:** tie advice to essay evidence and evaluate with teachers/learners.
7. **P2 — Add automated tests and repair packaging:** isolated DB/API/browser tests, `ml/` references, SQLite driver declaration and actual migrations.
8. **P2 — Complete thesis metadata:** collect verified team/guide/department details and use the university template.

## 13. Remaining submission checklist

- [ ] Confirm student, guide, department and university report details.
- [ ] Agree with supervisor on a narrow research question and contribution.
- [ ] Obtain dataset approval/license/consent; document data provenance.
- [ ] Define target rubric and align implementation to it.
- [ ] Build/test reproducible baseline and evaluate against human references.
- [ ] Run fair/ethical analysis with adequate subgroup data and uncertainty.
- [ ] Add automated tests; run safe integration tests on isolated test DB.
- [ ] Resolve model/evaluation packaging and fresh-install/deployment issues.
- [ ] Capture actual UI screenshots and figures only from the real running app.
- [ ] Verify and format references against publisher records and university style.
- [ ] Re-run experiments and report only measured results; label all remaining work NOT EXECUTED.
- [ ] Supervisor review of thesis chapters, limitations and claims.

## 14. Documentation package

The complete requested package is in [documentation/](documentation/), including the overview, architecture, implementation, methodology, data analysis, tests/results, literature survey, references, provisional gap, future scope, missing-information checklist, file inventory and master report. The initial [CAPSTONE_PROJECT_DATA_EXTRACTION.md](CAPSTONE_PROJECT_DATA_EXTRACTION.md) remains available as the exhaustive original extraction.

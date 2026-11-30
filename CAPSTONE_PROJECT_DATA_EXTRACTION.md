# Capstone Project Data Extraction

**Inspection date:** 2026-11-26  
**Workspace root:** `C:\Users\Lenovo\Documents\Project`  
**Purpose:** Evidence-based extraction for the B.Tech capstone submission. This report describes the files and database as inspected; planned requirements are identified separately from implemented behavior. No existing project files were changed to produce this report.

## Evidence and interpretation notes

- Project-file claims cite paths relative to the workspace root. Requirements and plans are not treated as proof that a feature has been implemented.
- `data/` contains no essay corpus. The SQLite database is the application's operational database, not a verified training/evaluation dataset. Its record provenance is not documented; its contents are therefore reported only as aggregate demonstration/application records.
- Essay text, account details, passwords, tokens, and environment-variable values are intentionally not reproduced.
- Research papers below were found through external bibliographic/source searches for this report. No paper or bibliography was present in the workspace. Paper-specific summaries are limited to the accessible bibliographic records and abstracts; consult the full papers before making thesis claims.
- A “not found” result means it was not present among the inspected workspace files; it is not a claim that the information does not exist elsewhere.

## 1. Project Overview

### Title and domain

- **Repository/README title:** “Multi-Dimensional Writing Proficiency Assessment System” — [README.md](./README.md).
- **Alternate UI heading:** “Beyond Holistic Scores: Multi-Dimensional Writing Feedback”; the landing page also describes the product as “Explainable Multi-Trait AI” — [frontend/src/pages/Welcome.tsx](./frontend/src/pages/Welcome.tsx).
- **Domain:** Educational technology, natural-language processing (NLP), automated essay scoring (AES), automated writing evaluation (AWE), formative feedback, and proposed fairness analysis for learners with different first-language backgrounds. The system serves learners, teachers, and administrators — [docs/project_requirements.md](./docs/project_requirements.md), [backend/app/api/](./backend/app/api/).

### Motivation and contribution as stated in the repository

The project frames a single holistic essay score as insufficiently diagnostic: learners may need different guidance about grammar, vocabulary, coherence, organization, argument quality, or task fulfillment. Its intended contribution is a web workflow that separates writing dimensions and returns understandable, actionable feedback, while keeping heuristic prototype results distinct from a future validated model — [README.md](./README.md), [docs/project_requirements.md](./docs/project_requirements.md).

The implementation currently demonstrates a smaller four-dimension heuristic workflow. A six-dimension rubric, dataset-backed validation, fairness analysis, and model-backed claims remain goals rather than demonstrated research contributions. Novelty relative to prior AES/AWE systems has not been established in the inspected files.

## 2. Problem Statement and Objectives

### Problem statement

The written project definition identifies a gap between a holistic score and the dimension-level guidance a learner needs to revise an essay. The proposed system aims to provide separate, interpretable rubric scores and practical recommendations. This is the repository's stated problem framing, not a measured comparison with an existing product or a literature-backed empirical gap — [docs/project_requirements.md](./docs/project_requirements.md), Sections 1–2.

### Objectives and status

| Objective | Repository wording/evidence | Evidence-based status |
|---|---|---|
| O1 | Validate the problem and freeze an engineering contract | Marked complete in [README.md](./README.md). |
| O2 | Reproducible reference system with per-dimension evaluation | Pending; dataset is explicitly needed in [README.md](./README.md), [data/README.md](./data/README.md), and [docs/project_plan.md](./docs/project_plan.md). |
| O3 | First-language fairness analysis | Pending; no fairness result rows or dataset are available. |
| O4 | Integrated system with dimension-specific feedback | In progress. A running web application and four-dimension prototype feedback path exist; this is not yet the specified six-dimension, essay-grounded system. |
| O5 | Independent acceptance and impact validation | Pending; no acceptance report or executed test-suite report was found. |

The target rubric in [docs/project_requirements.md](./docs/project_requirements.md) specifies six dimensions—Grammar, Vocabulary, Coherence, Organization, Argument Quality, and Task Fulfillment—with scores from 0 to 10 and a proposed arithmetic-mean overall score rounded to one decimal place. These are target requirements. The live scorer instead returns four dimensions on a 1–6 scale and does not compute an overall score.

### Scope

**Intended scope:** learner registration/login, essay submission and assessment, personal assessment history, teacher review, administrator/system views, dimension-specific feedback, and eventually reproducible model evaluation and first-language fairness analysis — [docs/project_requirements.md](./docs/project_requirements.md), [frontend/src/router.tsx](./frontend/src/router.tsx).

**Implemented scope:** a React frontend, FastAPI API, SQLAlchemy persistence, JWT/role-based request dependencies, learner/teacher/admin page routes, four-rule-proxy essay scoring, and templated feedback. Training, verified-dataset evaluation, actual fairness analysis, and final acceptance validation are not evidenced.

### Existing and proposed systems

- **Existing system / baseline:** no competing or prior system is implemented or benchmarked in this repository. “Holistic-only scoring” is the project's problem framing; no baseline dataset or comparative experiment is included.
- **Proposed system:** the six-dimension, 0–10 rubric and six-score feedback workflow in [docs/project_requirements.md](./docs/project_requirements.md).
- **Current implementation:** the four-dimension, 1–6 heuristic prototype in [backend/app/domain/prototype_scorer.py](./backend/app/domain/prototype_scorer.py), orchestrated by [backend/app/services/assessment_service.py](./backend/app/services/assessment_service.py), with feedback templates in [backend/app/domain/feedback_generator.py](./backend/app/domain/feedback_generator.py).

## 3. Dataset Description

### Files and provenance

- [data/README.md](./data/README.md) states **“NOT PROVIDED”** and describes a future dataset format: essay text, expert ratings, dimension definitions, and learner first-language metadata.
- The only other files in `data/` are `.gitkeep`; there are no CSV, TSV, XLS/XLSX, JSON/JSONL, TXT corpus, Parquet, or other standalone dataset files in the inspected workspace.
- `artifacts/` and `experiments/` contain only `.gitkeep`; no processed corpus, model checkpoint, or experiment output was found.
- No source, license, collection procedure, consent statement, or dataset version is recorded.

### Operational SQLite database snapshot

`backend/writing_assessment.db` is a SQLite application database. The counts below are a read-only snapshot from 2026-11-26. These records are not verified training labels or a research sample, and their provenance is unknown.

| Table | Rows | Columns / role |
|---|---:|---|
| `users` | 4 | `id`, `email`, `password_hash`, `full_name`, `role`, `is_active`, timestamps; account data. |
| `learner_metadata` | 3 | `id`, `user_id`, `first_language`, `proficiency_level`, timestamps. |
| `essays` | 7 | `id`, `user_id`, optional `title`, `content`, `word_count`, `status`, timestamps. |
| `assessments` | 7 | `id`, essay/user/model-version IDs, status, latency, prototype flag, error text, timestamps. |
| `dimension_scores` | 28 | Assessment ID, dimension name, predicted score, confidence, min/max, validity, notes, timestamps. |
| `feedback_items` | 28 | Assessment ID, dimension, category, issue, explanation, recommendation, priority, timestamps. |
| `expert_ratings` | 0 | Intended human reference ratings by essay and dimension. |
| `model_versions` | 0 | Intended model/configuration/dataset/checkpoint registry. |
| `experiments` | 0 | Intended experiment/configuration/seed registry. |
| `evaluation_runs` | 0 | Intended split-level metrics and status records. |
| `fairness_results` | 0 | Intended group-level fairness metrics and confidence bounds. |
| `calibration_results` | 0 | Intended calibration measurements. |
| `system_events` | 0 | Intended operational/audit events. |
| `alembic_version` | 0 | Migration-version tracking; no migration version is recorded. |

SQLite columns and stored types, for schema-level completeness:

- `users`: `id` VARCHAR(36), `email` VARCHAR(255), `password_hash` VARCHAR(255), `full_name` VARCHAR(255), `role` VARCHAR(7), `is_active` BOOLEAN, `created_at` DATETIME, `updated_at` DATETIME.
- `learner_metadata`: `id` VARCHAR(36), `user_id` VARCHAR(36), `first_language` VARCHAR(100), `proficiency_level` VARCHAR(50), `created_at` DATETIME, `updated_at` DATETIME.
- `essays`: `id` VARCHAR(36), `user_id` VARCHAR(36), `title` VARCHAR(500), `content` TEXT, `word_count` INTEGER, `status` VARCHAR(10), `created_at` DATETIME, `updated_at` DATETIME.
- `assessments`: `id` VARCHAR(36), `essay_id` VARCHAR(36), `user_id` VARCHAR(36), `model_version_id` VARCHAR(36), `status` VARCHAR(10), `latency_ms` FLOAT, `is_prototype` BOOLEAN, `error_message` VARCHAR(1000), `created_at` DATETIME, `updated_at` DATETIME.
- `dimension_scores`: `id` VARCHAR(36), `assessment_id` VARCHAR(36), `dimension_name` VARCHAR(100), `predicted_score` FLOAT, `confidence` FLOAT, `min_score` FLOAT, `max_score` FLOAT, `is_valid` BOOLEAN, `validation_notes` TEXT, `created_at` DATETIME, `updated_at` DATETIME.
- `feedback_items`: `id` VARCHAR(36), `assessment_id` VARCHAR(36), `dimension_name` VARCHAR(100), `category` VARCHAR(50), `issue` TEXT, `explanation` TEXT, `recommendation` TEXT, `priority` INTEGER, `created_at` DATETIME, `updated_at` DATETIME.
- `expert_ratings`: `id` VARCHAR(36), `essay_id` VARCHAR(36), `dimension_name` VARCHAR(100), `score` FLOAT, `rater_id` VARCHAR(100), `created_at` DATETIME, `updated_at` DATETIME.
- `model_versions`: `id` VARCHAR(36), `name` VARCHAR(255), `version` VARCHAR(50), `architecture` VARCHAR(255), `config` JSON, `dataset_version` VARCHAR(255), `checkpoint_path` VARCHAR(500), `description` TEXT, `status` VARCHAR(9), `created_at` DATETIME, `updated_at` DATETIME.
- `experiments`: `id` VARCHAR(36), `name` VARCHAR(255), `description` TEXT, `model_version_id` VARCHAR(36), `config` JSON, `seed` INTEGER, `status` VARCHAR(9), `created_at` DATETIME, `updated_at` DATETIME.
- `evaluation_runs`: `id` VARCHAR(36), `experiment_id` VARCHAR(36), `split` VARCHAR(20), `metrics` JSON, `status` VARCHAR(9), `created_at` DATETIME, `updated_at` DATETIME.
- `fairness_results`: `id` VARCHAR(36), `evaluation_run_id` VARCHAR(36), `dimension_name` VARCHAR(100), `group_attribute` VARCHAR(100), `group_value` VARCHAR(100), `sample_count` INTEGER, `mae` FLOAT, `rmse` FLOAT, `error_distribution` JSON, `ci_lower` FLOAT, `ci_upper` FLOAT, `created_at` DATETIME, `updated_at` DATETIME.
- `calibration_results`: `id` VARCHAR(36), `evaluation_run_id` VARCHAR(36), `dimension_name` VARCHAR(100), `calibration_error` FLOAT, `reliability_data` JSON, `created_at` DATETIME, `updated_at` DATETIME.
- `system_events`: `id` VARCHAR(36), `event_type` VARCHAR(100), `severity` VARCHAR(8), `details` JSON, `user_id` VARCHAR(36), `ip_address` VARCHAR(45), `created_at` DATETIME, `updated_at` DATETIME.
- `alembic_version`: `version_num` VARCHAR(32).

The ORM definitions are in [backend/app/models/](./backend/app/models/) and the separate MySQL-oriented schema is [database/schema.sql](./database/schema.sql). Main database field types include strings/IDs, text essay/feedback bodies, integer word counts/priorities, floating-point scores/metrics, booleans, JSON configuration/metrics, enums for status/roles, and timestamps.

### Descriptive summaries of stored app records

The seven stored essays are marked assessed; the seven assessments are completed and marked prototype. Each assessment has four scores, for 28 total, across `argumentation`, `coherence`, `grammar`, and `vocabulary`. The database contains no expert ratings, model versions, experiment runs, fairness results, or calibration results.

| Prototype dimension | Count | Mean score | Observed range | Mean stored confidence |
|---|---:|---:|---:|---:|
| Argumentation | 7 | 3.157 | 1.4–5.0 | 0.1 |
| Coherence | 7 | 5.714 | 4.0–6.0 | 0.1 |
| Grammar | 7 | 5.157 | 3.0–6.0 | 0.1 |
| Vocabulary | 7 | 4.557 | 3.9–5.8 | 0.1 |

These are **descriptive summaries of persisted prototype outputs only**. They are not accuracy, precision, recall, F1, agreement with experts, or evidence of learner proficiency. The seven essay word counts range from 41 to 403 (mean 215); three have no title. A duplicate-content check found no exact duplicates among these seven stored essay records. Essay contents and account identifiers are not reproduced.

### Dataset features, missingness, preprocessing, and splits

- There are no dataset feature names, target labels, label definitions, or sample corpus rows to extract. The schema above is the operational database schema, not an analytical dataset.
- Three of seven operational essay records have a missing/blank optional title. This does not constitute a dataset-wide missing-value analysis. Expert-rating and evaluation tables are empty.
- No training/test examples are available; no duplicate-removal or leakage audit has been performed on a research dataset.
- Current request-time preprocessing in [backend/app/domain/text_preprocessor.py](./backend/app/domain/text_preprocessor.py): Unicode NFC normalization; whitespace/tab collapsing; CR/LF normalization; repeated newline collapsing; trim; whitespace-token word count; sentence count split on `.`, `!`, or `?`; reject fewer than 10 or more than 10,000 words.
- The scorer uses lowercased whitespace tokens for a unique-word count. No stemming, lemmatization, spell correction, grammar parser, learned feature selection, or trained feature pipeline is present.
- [configs/ml_config.yaml](./configs/ml_config.yaml) proposes `test_size: 0.15`, `val_size: 0.15`, and seed `42`; this is configuration only. No split has been created or applied in the inspected implementation.

## 4. Literature Survey Materials

No bibliography, citation file, research-paper PDF, or literature-survey document was found in the workspace. The project documentation states the need for expert ratings, dataset validation, reproducible splits, per-dimension metrics, and fairness checks, but does not cite prior work — [docs/project_requirements.md](./docs/project_requirements.md), [docs/project_plan.md](./docs/project_plan.md).

Externally researched papers in Section 15 provide a starting reading list, not a literature review already completed by the project. Relevant themes are: early automated scoring and its validity; feature-based and neural AES; writing pedagogy and formative AWE feedback; second-language learner construct validity; explainability; and risks of length/proxy features. A thesis literature review still needs full-text reading, synthesis, and verified in-text citations.

## 5. Existing and Proposed Systems

### Existing approach in the implementation

The backend runs deterministic, hand-coded text-statistic proxies. Its source explicitly labels them prototype heuristics and says they are not trained ML predictions — [backend/app/domain/prototype_scorer.py](./backend/app/domain/prototype_scorer.py). The system stores each result with `is_prototype=True`, low confidence, and a 1–6 range — [backend/app/services/assessment_service.py](./backend/app/services/assessment_service.py), [backend/app/models/assessment.py](./backend/app/models/assessment.py).

### Proposed approach in requirements

The intended replacement is a validated, dataset-backed model or scorer that returns six separate 0–10 rubric values, exposes prototype/model status, compares per-dimension output with expert references, and supports fairness evaluation across approved learner groups — [docs/project_requirements.md](./docs/project_requirements.md), [configs/ml_config.yaml](./configs/ml_config.yaml), [configs/evaluation_config.yaml](./configs/evaluation_config.yaml).

### Contribution claims that can be supported now

The defensible current contribution is an integrated demonstration architecture for essay submission, prototype dimensional scoring, feedback presentation, and role-oriented workflows. The six-dimensional rubric, validated AI, calibrated scores, fairness improvement, and educational impact are not established by current source, dataset, or results.

## 6. System Architecture

The following is a **derived architecture diagram** based on the checked-in source; it is not an existing saved architecture image.

```mermaid
flowchart TD
    Browser[React + TypeScript frontend]
    Vite[Vite dev server / API proxy]
    API[FastAPI routes under /api/v1]
    Services[Application services]
    Domain[Preprocessor, heuristic scorer, validator, feedback templates]
    Repos[SQLAlchemy repositories and ORM models]
    DB[(SQLite default / configured MySQL option)]
    Browser --> Vite --> API --> Services
    Services --> Domain
    Services --> Repos --> DB
    Domain --> Services
    Services --> API --> Vite --> Browser
```

Evidence: [frontend/vite.config.ts](./frontend/vite.config.ts), [frontend/src/services/api.ts](./frontend/src/services/api.ts), [backend/app/main.py](./backend/app/main.py), [backend/app/services/assessment_service.py](./backend/app/services/assessment_service.py), [backend/app/database/session.py](./backend/app/database/session.py), [backend/app/models/](./backend/app/models/).

**Deployment intent:** [docker-compose.yml](./docker-compose.yml) describes MySQL 8, FastAPI backend, and Nginx-served frontend. The default backend setting in [backend/app/config.py](./backend/app/config.py) is SQLite. The app was also locally smoke-checked during this session: frontend and API health returned HTTP 200, including the Vite `/api` proxy. That check does not verify all workflows or production deployment.

## 7. Methodology

### Implemented request workflow

1. A user registers or logs in; the backend returns access and refresh JWTs.
2. The learner submits title/content through the React UI.
3. `EssayService` preprocesses the text, rejects invalid lengths, and stores the essay.
4. `AssessmentService` retrieves the essay, records a prototype assessment, calls `PrototypeScorer`, validates score ranges/low confidence/dimension-collapse warnings, persists dimension scores, generates templated feedback, and returns a completed assessment.
5. The frontend fetches feedback and displays a score profile, radar chart, strengths, improvements, and prioritized recommendations.

Evidence: [frontend/src/hooks/useAssessment.ts](./frontend/src/hooks/useAssessment.ts), [backend/app/services/essay_service.py](./backend/app/services/essay_service.py), [backend/app/services/assessment_service.py](./backend/app/services/assessment_service.py), [backend/app/domain/dimension_validator.py](./backend/app/domain/dimension_validator.py), [backend/app/domain/feedback_generator.py](./backend/app/domain/feedback_generator.py), [frontend/src/pages/AssessmentResult.tsx](./frontend/src/pages/AssessmentResult.tsx).

### Implemented heuristic formula

Let \(W\) be the number of whitespace-separated words, \(S=\max(1,\text{sentence count})\), \(U\) the count of distinct lowercased whitespace tokens, and \(L=W/S\). For each prototype dimension the source maps raw value \(r\) to:

\[
\operatorname{score}=\operatorname{round}\left(1+5r,\;1\right), \quad \text{clamped to }[1,6].
\]

- **Coherence proxy:** \(r=\min(S/5,1)\).
- **Vocabulary proxy:** \(r=U/\max(W,1)\) (a simple type-token ratio).
- **Grammar proxy:** \(r=0.3\) when \(L<5\); \(r=0.4\) when \(L>35\); otherwise \(r=\min(L/20,1)\).
- **Argumentation proxy:** \(r=\min(W/500,1)\), explicitly using essay length as a rough development proxy.
- Every returned prototype dimension has confidence `0.1` and `is_prototype=True`.

These are implementation formulas, not validated measures of writing quality. The argumentation length proxy conflicts with the requirement that essay length not be the sole quality signal — compare [backend/app/domain/prototype_scorer.py](./backend/app/domain/prototype_scorer.py) with [docs/project_requirements.md](./docs/project_requirements.md).

### Validation and feedback rules

- Scores outside the configured 1–6 interval produce validation errors; confidence below 0.2 produces a warning.
- A dimension-collapse warning is emitted if the observed score spread divided by the full score range is less than 0.05. It is a warning, not a statistical correlation test.
- Feedback is assigned by normalized score: high at 0.70 or above, middle at 0.40 or above, otherwise low. One canned entry is returned per known dimension; no evidence span from the essay is attached.
- No trained model fitting, cross-validation, test-set evaluation, human rating agreement calculation, statistical significance test, or fairness computation is implemented in the inspected source.

### Planned ML/evaluation procedure only

[configs/ml_config.yaml](./configs/ml_config.yaml) proposes 15% test and 15% validation subsets, seed 42, max sequence length 512, hidden size 768, dropout 0.1, 10 epochs, batch size 16, learning rate \(2.0\times10^{-5}\), weight decay 0.01, warmup ratio 0.1, gradient norm 1.0, early-stopping patience 3, CPU device, and a 1,000-sample bootstrap for confidence intervals. Model name and dimension list remain TBD/null.

[configs/evaluation_config.yaml](./configs/evaluation_config.yaml) proposes MAE, RMSE, Pearson \(r\), Spearman \(\rho\), and (for ordinal labels) quadratic weighted kappa. Proposed fairness metrics include group MAE/RMSE, error difference/ratio, minimum group size 30, 95% confidence intervals, and 1,000 bootstrap samples. It also lists calibration and negative-test thresholds. These settings are not experimental results and are not evidenced as executed.

## 8. Technical Implementation

### Languages and frameworks

- **Backend:** Python; FastAPI 0.115.12; Uvicorn 0.34.2; SQLAlchemy 2.0.40 async; Alembic 1.15.2; Pydantic 2.11.3 / pydantic-settings 2.9.1 — [backend/requirements.txt](./backend/requirements.txt).
- **Frontend:** TypeScript/JavaScript, React 19.2.8, React DOM 19.2.8, React Router 7.18.3, Axios 1.20.0 range, Recharts 3.10.1 — [frontend/package.json](./frontend/package.json).
- **Build/UI:** Vite 8.2.2, TypeScript ~6.0.2, Tailwind CSS 4.3.3 and its Vite plugin, Oxlint 1.79.0 — [frontend/package.json](./frontend/package.json).
- **Database/deployment:** SQLite default; MySQL 8 in the Compose configuration; Dockerfiles define Python 3.11 and Node 20 build images and Nginx static serving — [backend/app/config.py](./backend/app/config.py), [docker-compose.yml](./docker-compose.yml), [docker/Dockerfile.backend](./docker/Dockerfile.backend), [docker/Dockerfile.frontend](./docker/Dockerfile.frontend).
- The backend dependency manifest also pins pandas 2.2.3, NumPy 2.2.6, scikit-learn 1.7.0, SciPy 1.15.3, PyTorch 2.10.0, and Transformers 5.1.0. Their presence in the manifest is **not evidence that a trained model or ML pipeline is implemented**.

### Main modules and functions

| Module | Responsibility |
|---|---|
| `backend/app/main.py` | FastAPI app factory, CORS, lifespan/database setup, route registration. |
| `backend/app/api/` | Auth, essays, assessments, feedback, teacher, admin, and health endpoints. |
| `backend/app/services/assessment_service.py` | Assessment orchestration from stored essay through scoring, validation, feedback, and persistence. |
| `backend/app/domain/text_preprocessor.py` | Unicode/whitespace cleanup and word/sentence-count validation. |
| `backend/app/domain/prototype_scorer.py` | Four heuristic dimensions and score normalization to 1–6. |
| `backend/app/domain/dimension_validator.py` | Range/confidence warnings and spread-based dimension-collapse warning. |
| `backend/app/domain/feedback_generator.py` | Score-band-specific templates for the four prototype dimensions. |
| `backend/app/services/auth_service.py`, `backend/app/auth/` | Registration/login, password hashing, JWT creation/decoding, role dependencies. |
| `backend/app/models/`, `backend/app/repositories/`, `backend/app/schemas/` | Persistence models, data access, and request/response types. |
| `frontend/src/pages/`, `frontend/src/components/`, `frontend/src/services/` | Learner UI, teacher/admin views, reusable visual components, and HTTP calls. |

### Software/hardware requirements and execution

- [README.md](./README.md) lists Python 3.11+, Node.js 18+, MySQL 8.0+, and Git. [scripts/setup_dev.py](./scripts/setup_dev.py) instead warns only below Python 3.10, so the documented Python floor is inconsistent.
- [configs/ml_config.yaml](./configs/ml_config.yaml) selects CPU by default and sets a 4,096 MB maximum model-memory envelope. No verified hardware specification, GPU requirement, benchmark device, or actual resource measurement is present.
- Development commands documented in [README.md](./README.md): install `backend/requirements.txt`, run `uvicorn app.main:app --reload --port 8000` from `backend/`; install frontend dependencies and run `npm run dev` from `frontend/`. The backend exposes `/docs`; Vite uses port 5173 and proxies `/api` to port 8000.
- Docker Compose is the intended three-service local deployment, but successful Docker deployment is not evidenced. During this inspection Docker was unavailable in the execution environment.

### Implementation gaps and consistency checks

- Target rubric is six dimensions / 0–10; actual is four dimensions / 1–6. No overall arithmetic-mean score field/calculation is present in the active assessment model/service.
- The essay request/model does not store an assignment prompt, so task fulfillment cannot currently be assessed.
- Feedback is templated from the score band, not anchored to spans or detected essay evidence.
- The scorer's argumentation signal is word-count based; the intended requirement says not to use essay length as the sole quality signal.
- [scripts/run_evaluation.py](./scripts/run_evaluation.py) imports `ml.data.loader` and `ml.config`; no `ml/` source directory exists in the inspected workspace. Therefore the offline evaluation runner is not currently complete. [docker/Dockerfile.backend](./docker/Dockerfile.backend) also tries to copy `ml/`, so the documented backend image build has a missing source input.
- [backend/requirements.txt](./backend/requirements.txt) does not declare `aiosqlite`, although SQLite is the default async database URL. Runtime success in the existing environment does not make the dependency declaration reproducible.
- `backend/alembic/versions/` contains only `.gitkeep`; no real migration revision is present. `alembic_version` has zero rows in the local DB.
- The standalone MySQL schema uses `TIMESTAMP WITH TIME ZONE`; [docs/project_requirements.md](./docs/project_requirements.md) itself flags this syntax for correction or replacement by migrations.
- A live API smoke-test script exists at [scripts/test_live_api.py](./scripts/test_live_api.py), but no automated `tests/` suite or executed test report was found. The script's presence is not proof it has passed.
- [backend/app/schemas/auth.py](./backend/app/schemas/auth.py) accepts `learner`, `teacher`, or `admin` at registration and [backend/app/services/auth_service.py](./backend/app/services/auth_service.py) uses the submitted role. This conflicts with the requirement to prevent public self-assignment of privileged roles in production; resolve/policy-test before deployment.
- The feedback endpoint requires authentication, but the inspected feedback service fetches by assessment ID without a user ownership parameter. Verify learner ownership against [docs/project_requirements.md](./docs/project_requirements.md) before treating cross-user access requirements as satisfied.

## 9. Experimental Investigations

No documented experiment protocol, training run, held-out test run, human-rater study, fairness experiment, calibration experiment, or resource-envelope experiment was found. `experiments/` contains only `.gitkeep`; the application database has zero `experiments`, `evaluation_runs`, `expert_ratings`, `fairness_results`, and `calibration_results` rows.

The ML/evaluation YAMLs describe intended hyperparameters and metrics, not executed investigations. The code defines a live API test scenario, but no test output/report is stored. The 7 persisted prototype assessments are not an experimental design: there is no documented sampling frame, ground truth, split, or evaluator.

## 10. Experimental Results

**Validated model results: unavailable.** No accuracy, precision, recall, F1, kappa, MAE/RMSE against expert scores, calibration, or generalization result is supported by this workspace.

**Available application-output summary:** 7 completed, prototype-marked assessments; 28 dimension outputs; 28 feedback entries; confidence is 0.1 for every stored score. The four-dimension means/ranges are listed in Section 3. They describe the current database snapshot only and must not be reported as model-performance metrics or academic findings.

**Confusion matrix, comparative graphs, and experiment tables:** not found. No results CSV, notebook, generated report, or saved chart is present.

## 11. Performance Evaluation

### Available

- Prototype records have stored per-assessment latency fields; those fields exist by design in `Assessment`, but no latency distribution or benchmark protocol/report is included.
- The local health endpoint and frontend/API proxy returned HTTP 200 in a smoke check during this session. This validates basic process startup/connectivity only.

### Not available

- No test-set labels/predictions, human-rater scores, accuracy or agreement estimate, confidence interval, inferential test, baseline comparison, load test, memory measurement, or per-language error analysis.
- The metric names and thresholds in [configs/evaluation_config.yaml](./configs/evaluation_config.yaml) are planned configuration only.

## 12. Discussion and Findings

1. The repository has an end-to-end software prototype: account flows, essay intake, synchronous heuristic scoring, persisted results, feedback, and role-oriented UI routes.
2. The academic research objective is not yet achieved: there is no verified corpus or expert-rated target data, and no trained model or evaluation run.
3. Requirements and implementation diverge materially: six 0–10 traits are specified, but four 1–6 proxies are implemented. The current score distribution is a software demonstration artifact, not proof of dimension validity.
4. The prototype's argumentation score is directly proportional to essay length until a cap, and the vocabulary score is a simple type-token ratio. Both are coarse proxies and should not be interpreted as construct-valid measurements.
5. Feedback is differentiated by dimension and score band but is generic/template-based. It does not cite evidence from the essay; the stated “evidence-based” or “verified” language in the UI is not established by this implementation.
6. First-language fairness is represented in schemas, configuration, and database tables, but the fairness service returns “NOT YET MEASURED” when no results exist. No fairness conclusion can be drawn.
7. Reproducibility infrastructure is planned in models/configuration, but no training package, migration history, dataset provenance, experiment run, or model version is recorded.

## 13. Limitations

- No curated dataset, human rating labels, data license/consent record, or dimension-specific ground truth.
- Heuristic scoring uses shallow text statistics, has fixed low confidence, and is not trained or validated.
- Four implemented dimensions, 1–6 score range, no overall score, and no task prompt differ from the target six-dimension contract.
- Template feedback has no text evidence alignment and may not accurately describe an essay.
- No actual training/evaluation, fairness, calibration, drift, impact, or resource study.
- No automated unit/API/browser test suite or stored test report; only a manually runnable live test script is present.
- ML pipeline source is missing even though the runner and Dockerfile refer to it; Docker and SQLite dependency configuration need reproducibility work.
- Migration versions are empty and the SQL schema has a MySQL timestamp syntax issue noted in project requirements.
- Team/advisor metadata and thesis-specific administrative information are absent from repository documentation.
- A few repository requirements are not enforced by the current implementation; see Section 8 for verified gaps requiring follow-up.

## 14. Conclusion and Future Scope

The files support describing the project as an **in-progress web-based essay-assessment prototype** with a heuristic four-trait scorer and dimension-labeled feedback. They do not support describing it as a trained AI model, a validated six-trait assessment instrument, a demonstrated fairness intervention, or an experimentally evaluated educational product.

Recommended next steps, consistent with the existing [docs/project_plan.md](./docs/project_plan.md):

1. Obtain and approve an appropriate dataset; document source, licensing/consent, task prompts, rubric, human raters, and first-language metadata protections.
2. Reconcile and implement the six-dimension 0–10 scoring contract, task-prompt handling, aggregation rule, prototype labeling, and ownership/role policies.
3. Complete reproducible preprocessing, leakage-aware train/validation/test splits, baseline and candidate models, model versioning, and per-dimension human-reference evaluation.
4. Run fairness and calibration analyses only when group sample sizes and labels support them; report uncertainty and limitations.
5. Add and execute unit, API integration, browser E2E, resource, and deployment tests; store honest passed/failed/not-run evidence.
6. Resolve missing ML source/dependencies, migrations, SQLite/MySQL compatibility, Docker build inputs, and documentation/version inconsistencies.
7. Conduct a literature review using full papers and establish what is novel relative to the prior AES/AWE literature.

## 15. Research References

### Already available in the workspace

**None found.** No bibliography, BibTeX file, paper PDF, citation list, or literature review was present. The following references were identified through external research for this report and still need to be reviewed and incorporated by the student. They are not project outputs or evaluation evidence.

### Additional references researched for this report

1. **Page, E. B. (1966). “The imminence of grading essays by computer.”** *Phi Delta Kappan*, 48, 238–243. [JSTOR record/PDF](https://www.jstor.org/stable/20371545). Early computer essay grading work using text features and comparison to human judgments; historically relevant, but not a modern validation standard.
2. **Rudner, L. M., & Gagné, P. (2000). “An overview of three approaches to scoring written essays by computer.”** *Practical Assessment, Research & Evaluation*, 7(1). [DOI: 10.7275/m6xa-zg39](https://doi.org/10.7275/m6xa-zg39). Reviews PEG, IEA, and e-rater approaches; useful for contrasting feature/construct assumptions, but predates modern neural methods.
3. **Dikli, S. (2006). “An Overview of Automated Scoring of Essays.”** *The Journal of Technology, Learning and Assessment*, 5(1). [Journal record](https://ejournals.bc.edu/index.php/jtla/article/view/1640). Review of automated scoring systems and their educational/testing uses; it is a survey, not evidence that this project's proposed rubric is valid.
4. **Attali, Y., & Burstein, J. (2006). “Automated Essay Scoring With e-rater® V.2.”** *The Journal of Technology, Learning and Assessment*, 4(3). [Journal record](https://ejournals.bc.edu/index.php/jtla/article/view/1650). Describes a feature-based scoring system and reports validity/reliability evidence; its system and evaluation setting are specific to ETS assessments.
5. **Warschauer, M., & Grimes, D. (2008). “Automated Writing Assessment in the Classroom.”** *Pedagogies: An International Journal*, 3(1), 22–36. [DOI: 10.1080/15544800701771580](https://doi.org/10.1080/15544800701771580). Uses classroom observations, interviews, and surveys across four secondary schools; reports time savings and some increased revision, but not broad increases in writing or content/organization attention.
6. **Weigle, S. C. (2013). “English Language Learners and Automated Scoring of Essays: Critical Considerations.”** *Assessing Writing*, 18(1), 85–99. [ERIC record](https://eric.ed.gov/?id=EJ995508) · [publisher record](https://www.sciencedirect.com/science/article/pii/S1075293512000499). Discusses construct definition and distinctions among second-language learner contexts; it is a critical/conceptual contribution, not a fairness result for this project.
7. **Shermis, M. D. (2014). “State-of-the-art automated essay scoring: Competition, results, and future directions from a United States demonstration.”** *Assessing Writing*, 20. [Publisher record](https://www.sciencedirect.com/science/article/pii/S1075293513000196). Reports a U.S. AES demonstration/competition where agreement with human scores was central to comparison; benchmark outcomes are dataset- and prompt-dependent and must not be transferred to this system.
8. **Perelman, L. (2014). “When ‘the state of the art’ is counting words.”** *Assessing Writing*, 21. [DOI: 10.1016/j.asw.2014.05.001](https://doi.org/10.1016/j.asw.2014.05.001). Critiques systems that rely heavily on superficial textual proxies, including length-related signals; particularly relevant when discussing the prototype's word-count-based argumentation proxy.
9. **Taghipour, K., & Ng, H. T. (2016). “A Neural Approach to Automated Essay Scoring.”** In *Proceedings of EMNLP 2016*, 1882–1891. [ACL Anthology / DOI: 10.18653/v1/D16-1193](https://aclanthology.org/D16-1193/). Uses recurrent neural networks, including LSTM representations; reports a 5.6% improvement over a strong baseline by quadratic weighted kappa in its evaluation. That result is tied to the paper's dataset and split.
10. **Ke, Z., & Ng, V. (2019). “Automated Essay Scoring: A Survey of the State of the Art.”** In *Proceedings of IJCAI-19*, 6300–6308. [DOI: 10.24963/ijcai.2019/879](https://doi.org/10.24963/ijcai.2019/879). Surveys AES methods and open research challenges; it supports the need for careful construct validity and evaluation rather than establishing a result for the present implementation.
11. **Blanchard, D., Tetreault, J., Higgins, D., Cahill, A., & Chodorow, M. (2013). “TOEFL11: A Corpus of Non-Native English.”** ETS Research Report **RR-13-24**. [ETS record](https://www.ets.org/research/policy_research_reports/publications/report/2013/jrkv.html). Describes an L1-diverse corpus useful for NLP/AES research; dataset licensing, task, scoring dimensions, and suitability for this project's target rubric would require separate review.
12. **Kumar, V., & Boulanger, D. (2020). “Explainable Automated Essay Scoring: Deep Learning Really Has Pedagogical Value.”** *Frontiers in Education*, 5, 572367. [DOI: 10.3389/feduc.2020.572367](https://doi.org/10.3389/feduc.2020.572367). Studies neural scoring and SHAP explanations on a grade-seven narrative essay set; a proof of concept, with population/task generalizability still a concern.
13. **Doi, K., Sudoh, K., & Nakamura, S. (2024). “Automated Essay Scoring Using Grammatical Variety and Errors with Multi-Task Learning and Item Response Theory.”** In *Proceedings of the 19th Workshop on Innovative Use of NLP for Building Educational Applications (BEA 2024)*, 316–329. [ACL Anthology](https://aclanthology.org/2024.bea-1.26/). Examines correct grammatical-item use/error counts and multi-task learning; reports improved holistic AES performance in its evaluation, which does not establish six separate rubric scores.
14. **Choi, J. (2010). “The Impact of Automated Essay Scoring (AES) for Improving English Language Learner’s Essay Writing.”** Ph.D. dissertation, University of Virginia. [Institutional repository / DOI: 10.18130/V3TC0J](https://doi.org/10.18130/V3TC0J). Compares no-AES, optional-AES, and integrated-AES contexts across ESL/EFL settings; the repository summary reports better improvement for the integrated group. It is a dissertation with a specific instructional context, not a general model-performance benchmark.

## 16. Figures and Tables Inventory

### Existing image/visual assets

- [frontend/src/assets/hero.png](./frontend/src/assets/hero.png) — abstract layered graphic; not a system or model diagram.
- [frontend/src/assets/react.svg](./frontend/src/assets/react.svg), [frontend/src/assets/vite.svg](./frontend/src/assets/vite.svg) — framework branding assets.
- [frontend/public/favicon.svg](./frontend/public/favicon.svg), [frontend/public/icons.svg](./frontend/public/icons.svg) — site icon and icon sheet.
- [frontend/dist/favicon.svg](./frontend/dist/favicon.svg), [frontend/dist/icons.svg](./frontend/dist/icons.svg) — built distribution copies.
- [frontend/dist/assets/index-BmXkAHbo.js](./frontend/dist/assets/index-BmXkAHbo.js) and [frontend/dist/assets/index-DjsfSzny.css](./frontend/dist/assets/index-DjsfSzny.css) — generated frontend bundle/style files, not research figures.

### Charts and diagrams

- No saved architecture, methodology, data-processing, or model-architecture diagram image was found.
- [frontend/src/components/assessment/DimensionRadar.tsx](./frontend/src/components/assessment/DimensionRadar.tsx) renders a runtime radar visualization; it is an application UI chart, not an experimental-results figure.
- [frontend/src/pages/Welcome.tsx](./frontend/src/pages/Welcome.tsx) renders a seven-step workflow as UI elements, not a saved flowchart.
- No experimental graphs, confusion matrices, screenshots, or result charts were found. The Mermaid system diagram in Section 6 is derived for this report and is not an existing project asset.

## 17. Complete Project File Inventory

Paths below are relative to `C:\Users\Lenovo\Documents\Project`. This inventory includes all 163 files found outside `.git`, `.pytest_cache`, `node_modules`, Python cache directories, and virtual environments. `.env` files are listed but their contents are deliberately excluded.

### Workspace root and configuration

- `README.md`
- `.env`
- `.env.example`
- `.gitignore`
- `docker-compose.yml`
- `configs/evaluation_config.yaml`
- `configs/ml_config.yaml`
- `database/reset.sql`
- `database/schema.sql`
- `docs/project_plan.md`
- `docs/project_requirements.md`
- `docker/Dockerfile.backend`
- `docker/Dockerfile.frontend`
- `docker/nginx.conf`
- `data/README.md`
- `data/.gitkeep`
- `artifacts/.gitkeep`
- `experiments/.gitkeep`

### Backend (71 files)

- `backend/.env`
- `backend/alembic.ini`
- `backend/pytest.ini`
- `backend/requirements.txt`
- `backend/writing_assessment.db`
- `backend/alembic/env.py`
- `backend/alembic/versions/.gitkeep`
- `backend/app/__init__.py`
- `backend/app/config.py`
- `backend/app/dependencies.py`
- `backend/app/main.py`
- `backend/app/api/__init__.py`
- `backend/app/api/admin.py`
- `backend/app/api/assessments.py`
- `backend/app/api/auth.py`
- `backend/app/api/essays.py`
- `backend/app/api/feedback.py`
- `backend/app/api/health.py`
- `backend/app/api/teacher.py`
- `backend/app/auth/__init__.py`
- `backend/app/auth/jwt.py`
- `backend/app/auth/password.py`
- `backend/app/auth/permissions.py`
- `backend/app/database/__init__.py`
- `backend/app/database/base.py`
- `backend/app/database/session.py`
- `backend/app/domain/__init__.py`
- `backend/app/domain/dimension_validator.py`
- `backend/app/domain/feedback_generator.py`
- `backend/app/domain/prototype_scorer.py`
- `backend/app/domain/text_preprocessor.py`
- `backend/app/errors/__init__.py`
- `backend/app/errors/handlers.py`
- `backend/app/models/__init__.py`
- `backend/app/models/assessment.py`
- `backend/app/models/base.py`
- `backend/app/models/calibration_result.py`
- `backend/app/models/dimension_score.py`
- `backend/app/models/essay.py`
- `backend/app/models/evaluation_run.py`
- `backend/app/models/experiment.py`
- `backend/app/models/expert_rating.py`
- `backend/app/models/fairness_result.py`
- `backend/app/models/feedback.py`
- `backend/app/models/learner_metadata.py`
- `backend/app/models/model_version.py`
- `backend/app/models/system_event.py`
- `backend/app/models/user.py`
- `backend/app/repositories/__init__.py`
- `backend/app/repositories/assessment_repo.py`
- `backend/app/repositories/base.py`
- `backend/app/repositories/essay_repo.py`
- `backend/app/repositories/experiment_repo.py`
- `backend/app/repositories/user_repo.py`
- `backend/app/schemas/__init__.py`
- `backend/app/schemas/assessment.py`
- `backend/app/schemas/auth.py`
- `backend/app/schemas/dimension.py`
- `backend/app/schemas/essay.py`
- `backend/app/schemas/experiment.py`
- `backend/app/schemas/fairness.py`
- `backend/app/schemas/feedback.py`
- `backend/app/schemas/system.py`
- `backend/app/services/__init__.py`
- `backend/app/services/assessment_service.py`
- `backend/app/services/auth_service.py`
- `backend/app/services/essay_service.py`
- `backend/app/services/experiment_service.py`
- `backend/app/services/fairness_service.py`
- `backend/app/services/feedback_service.py`
- `backend/app/services/user_service.py`

### Frontend (70 files)

- `frontend/.gitignore`
- `frontend/.oxlintrc.json`
- `frontend/index.html`
- `frontend/package.json`
- `frontend/package-lock.json`
- `frontend/README.md`
- `frontend/tsconfig.app.json`
- `frontend/tsconfig.json`
- `frontend/tsconfig.node.json`
- `frontend/vite.config.ts`
- `frontend/public/favicon.svg`
- `frontend/public/icons.svg`
- `frontend/src/App.css`
- `frontend/src/App.tsx`
- `frontend/src/index.css`
- `frontend/src/main.tsx`
- `frontend/src/router.tsx`
- `frontend/src/assets/hero.png`
- `frontend/src/assets/react.svg`
- `frontend/src/assets/vite.svg`
- `frontend/src/components/admin/FairnessTable.tsx`
- `frontend/src/components/assessment/ActionPlan.tsx`
- `frontend/src/components/assessment/AnalyzingLoader.tsx`
- `frontend/src/components/assessment/DimensionRadar.tsx`
- `frontend/src/components/assessment/DimensionScoreCard.tsx`
- `frontend/src/components/assessment/ImprovementsList.tsx`
- `frontend/src/components/assessment/StrengthsList.tsx`
- `frontend/src/components/assessment/WritingProfileHeader.tsx`
- `frontend/src/components/common/Button.tsx`
- `frontend/src/components/common/Card.tsx`
- `frontend/src/components/common/Input.tsx`
- `frontend/src/components/common/LoadingSpinner.tsx`
- `frontend/src/components/common/ProtectedRoute.tsx`
- `frontend/src/components/common/PrototypeLabel.tsx`
- `frontend/src/components/essay/EssayInput.tsx`
- `frontend/src/components/layout/Footer.tsx`
- `frontend/src/components/layout/Header.tsx`
- `frontend/src/components/layout/Layout.tsx`
- `frontend/src/context/AuthContext.tsx`
- `frontend/src/hooks/useAssessment.ts`
- `frontend/src/hooks/useAuth.ts`
- `frontend/src/pages/AdminDashboard.tsx`
- `frontend/src/pages/AssessmentHistory.tsx`
- `frontend/src/pages/AssessmentResult.tsx`
- `frontend/src/pages/EssayReview.tsx`
- `frontend/src/pages/Experiments.tsx`
- `frontend/src/pages/FairnessReport.tsx`
- `frontend/src/pages/Login.tsx`
- `frontend/src/pages/NotFound.tsx`
- `frontend/src/pages/Register.tsx`
- `frontend/src/pages/SubmitEssay.tsx`
- `frontend/src/pages/SystemStatus.tsx`
- `frontend/src/pages/TeacherDashboard.tsx`
- `frontend/src/pages/Welcome.tsx`
- `frontend/src/services/admin.ts`
- `frontend/src/services/api.ts`
- `frontend/src/services/assessments.ts`
- `frontend/src/services/auth.ts`
- `frontend/src/services/essays.ts`
- `frontend/src/types/admin.ts`
- `frontend/src/types/assessment.ts`
- `frontend/src/types/essay.ts`
- `frontend/src/types/feedback.ts`
- `frontend/src/types/index.ts`
- `frontend/src/types/user.ts`
- `frontend/dist/favicon.svg`
- `frontend/dist/icons.svg`
- `frontend/dist/index.html`
- `frontend/dist/assets/index-BmXkAHbo.js`
- `frontend/dist/assets/index-DjsfSzny.css`

### Scripts (4 files)

- `scripts/reset_db.py`
- `scripts/run_evaluation.py`
- `scripts/setup_dev.py`
- `scripts/test_live_api.py`

### Empty/unpopulated areas

- No `ml/` package or model-training source.
- No `tests/` source tree, Jupyter notebooks, standalone report/PDF/DOCX/PPTX/XLSX, bibliography, experiment output folder contents, saved diagram folder, or raw dataset files were found.
- The extraction document itself, `CAPSTONE_PROJECT_DATA_EXTRACTION.md`, is newly created by this request and was not a pre-existing project artifact.

## 18. Missing Information Checklist

### Dataset and research

- [ ] Approved, licensed/consented dataset and documented source/provenance.
- [ ] Essays with prompts, six-dimension expert labels, rater protocol, scale definitions, and adjudication.
- [ ] Documented demographic/L1 collection and privacy/consent rules suitable for fairness analysis.
- [ ] Dataset data dictionary, schema validation, missingness/duplicates/leakage checks.
- [ ] Reproducible train/validation/test split indices and baseline evaluation.
- [ ] Completed literature review based on full papers; citation style and verified bibliography.
- [ ] Justification of novelty and research questions/hypotheses.

### Implementation and validation

- [ ] Six-dimension 0–10 implementation, overall-score policy, task-prompt handling, and evidence-grounded feedback.
- [ ] Trained model, checkpoints, model card, version/dataset/config provenance, and inference path.
- [ ] Actual per-dimension test results with MAE/RMSE/correlation or ordinal agreement as appropriate; uncertainty estimates.
- [ ] Fairness, calibration, drift, robustness, latency, and memory results from actual evaluated data.
- [ ] Unit, API integration, browser E2E, and deployment test reports; passed/failed/not-run status.
- [ ] Complete ML source package, dependency lock/reproducible SQLite dependencies, real migration revisions, and successful Docker build.
- [ ] Verified authorization/ownership behavior, especially role assignment and assessment-feedback access.
- [ ] Academic diagrams, actual screenshots, experiment tables, and generated plots sourced from completed results.

### Team and institution

- **Institution:** KL University is stated in the user’s request, but was not found in repository documentation.
- **Student name(s):** NOT FOUND.
- **Roll number(s):** NOT FOUND.
- **Department/branch:** The README identifies the work as a “B.Tech CSE Capstone Project”; formal department name is NOT FOUND.
- **Supervisor/co-supervisor:** NOT FOUND.
- **Project coordinator:** NOT FOUND.
- **Academic year/semester, section, submission date, and thesis formatting template:** NOT FOUND.

### Immediate thesis work required

Before writing claims about model accuracy, fairness, or learning impact, supply the approved dataset and run the planned evaluation. Before final submission, reconcile the six-dimension requirements with code, complete and execute tests, collect real experiment artifacts, add the institution/team/supervisor details, and review all external papers in full.

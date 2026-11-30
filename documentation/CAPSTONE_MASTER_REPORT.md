# Capstone Master Report

**Title:** Multi-Dimensional Writing Proficiency Assessment System  
**Degree/project context:** B.Tech CSE Capstone; institutional template and student details are pending.  
**Evidence date:** 2026-11-26.

> **Academic-integrity note:** This report describes the verified software prototype. The code does not contain a trained ML model or six-dimension validated scorer. No model-performance or fairness metrics are available; prototype database statistics must not be presented as such.

## Chapter 1: Introduction

### Background and motivation

The project addresses the stated limitation of holistic essay scores: they provide limited guidance about which writing skills to revise. The intended application offers separate writing dimensions with actionable, non-judgmental recommendations. The source documents frame this motivation in `docs/project_requirements.md`; a comparative study establishing the magnitude of the gap is not available.

### Problem statement

How can a learner-facing essay-assessment application present diagnostic, dimension-specific writing feedback while keeping prototype heuristic outputs clearly distinct from validated assessment results?

### Objectives

The target system aims to provide scores for Grammar, Vocabulary, Coherence, Organization, Argument Quality and Task Fulfillment on a 0–10 rubric; explain scores; provide an overall mean; support learner/teacher/admin workflows; enforce access controls; and eventually support reproducible evaluation and first-language fairness analysis.

### Scope and contribution

The current scope achieved is a working web application with essay submission, four heuristic score dimensions, templated feedback, persistence, authentication and role-oriented views. A six-trait model, model validation, fairness study and learning-impact study remain future work. The currently supportable contribution is software integration and a clearly marked prototype.

## Chapter 2: Literature Survey

Research on AES includes feature-based scoring, neural approaches, AWE classroom feedback, construct validity for L2 writers, explainability and fairness assessment. The reviewed papers and comparison table are in [LITERATURE_SURVEY.md](./LITERATURE_SURVEY.md); machine-readable references are in [RESEARCH_REFERENCES.bib](./RESEARCH_REFERENCES.bib). None of those references was stored in the workspace before this documentation task.

The literature supports evaluating accuracy, validity, fairness and instructional impact separately. It also indicates that scoring dimensions and human reference data matter. A provisional research gap is described in [RESEARCH_GAP.md](./RESEARCH_GAP.md), and requires full-text review and a structured search before being claimed as novel.

## Chapter 3: Theoretical Analysis and System Architecture

### Concepts

AES estimates score(s) for written responses. AWE includes feedback/revision use. Construct validity asks whether scores reflect the intended writing ability; fairness analysis checks whether errors/disparities differ across relevant groups. These concepts motivate, but do not validate, this prototype.

### Current algorithm

The scorer computes four text-statistic proxies: sentence count for coherence, type-token ratio for vocabulary, average sentence length for grammar, and word count for argumentation. Raw values are mapped to 1–6, rounded to one decimal, and assigned fixed confidence 0.1. Method/formulas are documented in [METHODOLOGY.md](./METHODOLOGY.md) and source `backend/app/domain/prototype_scorer.py`.

### Architecture

React/TypeScript frontend → Vite `/api` proxy → FastAPI `/api/v1` → services → domain logic and repositories → SQLAlchemy → SQLite default/MySQL option. Editable diagrams are in `figures/`; see [PROJECT_ARCHITECTURE.md](./PROJECT_ARCHITECTURE.md).

## Chapter 4: Experimental Investigations

### Development environment

Source manifests specify Python 3.11+ in README (setup script says Python 3.10+), Node 18+, FastAPI/Uvicorn/SQLAlchemy, React/TypeScript/Vite, SQLite default and MySQL/Docker configuration. The ML config sets CPU and a 4 GB memory envelope but no actual hardware benchmark is documented.

### Implemented testing

Safe in-memory domain checks, frontend lint, and GET-only HTTP health/proxy checks were run. The exact cases, actual outputs, and statuses are in [TESTING_AND_RESULTS.md](./TESTING_AND_RESULTS.md) and [test_cases/test_cases.md](./test_cases/test_cases.md). Full live API tests were not run because they write to the operational database. No tests folder was found.

### Intended experiment, not performed

Dataset-backed experiments require an approved corpus with prompts and per-dimension expert labels, reproducible splits, baselines, per-dimension metrics, fairness and uncertainty analysis. No dataset/model pipeline is present; therefore no training/test experiment was executed.

## Chapter 5: Experimental Results

Verified smoke checks: backend health HTTP 200, frontend HTTP 200, frontend API proxy HTTP 200. Domain smoke checks passed preprocessing boundaries, four-score range/flag checks, validation and feedback generation. Frontend lint exited successfully with five warnings (enumerated in the test report).

The app database snapshot contained 7 completed prototype assessments, 28 dimension scores and 28 feedback entries. Those outputs have unknown provenance and no expert targets. They are descriptive application records, **not experimental performance results**. Accuracy, precision, recall, F1, QWK, MAE/RMSE against raters, confusion matrix, fairness and calibration findings are NOT AVAILABLE.

No experiment graphs or PNG result charts were generated because there is no validated research data. Editable system diagrams document architecture/workflow only.

## Chapter 6: Discussion

The application demonstrates the main software path from submission to feedback and role-oriented pages. However, the current scorer differs from the intended six-dimensional contract, uses shallow proxies and provides generic rather than evidence-anchored feedback. The database schema anticipates expert ratings, experiment tracking and fairness outputs, but those tables are empty. It is not academically defensible to infer scoring accuracy, fairness or learning gains from this prototype.

Implementation issues and limitations are enumerated in [IMPLEMENTATION_DETAILS.md](./IMPLEMENTATION_DETAILS.md). Notable project consistency issues include missing `ml/` source, no Alembic revisions, undeclared SQLite async driver, registration role policy, and feedback ownership verification.

## Chapter 7: Summary, Conclusion and Recommendations

The Multi-Dimensional Writing Proficiency Assessment System is an in-progress educational web app. Its implemented prototype provides four rule-based trait scores and canned feedback. It does not yet satisfy the target six-trait 0–10 contract or research objectives requiring dataset-backed ML evaluation and first-language fairness measurement.

Before final submission: approve a suitable dataset and human rating protocol; freeze/implement the rubric; complete model and fairness evaluation; add and execute tests; resolve infrastructure/authorization gaps; and add verified team/institution details. See [FUTURE_SCOPE.md](./FUTURE_SCOPE.md), [MISSING_INFORMATION.md](./MISSING_INFORMATION.md), and the root [CAPSTONE_FINAL_STATUS.md](../CAPSTONE_FINAL_STATUS.md).

# Project Overview

**Project title:** Multi-Dimensional Writing Proficiency Assessment System  
**Project context:** B.Tech CSE Capstone; KL University is stated by the student, but not recorded in the source files.  
**Evidence baseline:** Workspace inspection performed 2026-11-26. See [the original extraction report](../CAPSTONE_PROJECT_DATA_EXTRACTION.md) for the complete 18-section inventory and SQLite snapshot.

## Purpose and domain

The project is an educational writing-assessment web application. Its intended use is to give learners more diagnostic writing feedback than a single holistic essay score. The target requirements describe scores and explanations for Grammar, Vocabulary, Coherence, Organization, Argument Quality, and Task Fulfillment, plus teacher and administrator workflows. These targets are recorded in [docs/project_requirements.md](../docs/project_requirements.md); they are not all implemented.

## Problem and motivation

The project frames a holistic score as inadequate for identifying which writing skills a learner should improve. It proposes separate rubric dimensions and actionable feedback. This is the project's stated motivation; no baseline comparison or user study establishing the problem's magnitude was found.

## Objectives and current state

| Objective | Status from source evidence |
|---|---|
| O1: Validate problem and engineering contract | Marked complete in `README.md`. |
| O2: Reproducible, per-dimension reference evaluation | Pending; no labeled dataset or evaluation implementation/results. |
| O3: First-language fairness analysis | Pending; tables/configuration exist but contain no results. |
| O4: Integrated dimension-specific feedback | In progress; web workflow and heuristic four-dimension feedback exist. |
| O5: Independent acceptance and impact validation | Pending; no acceptance or impact report found. |

## Implemented product

- React + TypeScript frontend with public welcome, registration/login, essay submission/result/history pages, teacher review pages, and admin/system/fairness/experiment pages.
- FastAPI backend with authentication, essay, assessment, feedback, teacher, admin, and health routes.
- SQLAlchemy persistence; local settings default to SQLite. The operational database contains 7 essays and 7 completed prototype assessments at the inspection snapshot.
- Synchronous rule-based scorer with four dimensions (coherence, vocabulary, grammar, argumentation), scores on a 1–6 scale, and fixed confidence 0.1.
- Score-band feedback templates for those four dimensions.

## Not implemented / not verified

There is no standalone essay dataset, expert reference ratings, trained model, six-dimension 0–10 scorer, overall-score calculation, executed ML evaluation, fairness result, calibration result, or documented educational-impact study. Operational database records are not a validated research dataset and their provenance is unknown.

## Contributions that can currently be claimed

The defensible contribution is an in-progress software prototype demonstrating a web-based essay submission and four-trait heuristic-feedback workflow. A validated AI contribution, fairness claim, educational outcome, or novelty claim relative to published AES/AWE systems is not supported by the available evidence.

## Team information

The README identifies the work as a “B.Tech CSE Capstone Project.” Student names, roll numbers, formal department name, supervisor/co-supervisor, and coordinator are not found in the repository. Add verified details before thesis submission.

## References for project facts

- [README.md](../README.md)
- [docs/project_requirements.md](../docs/project_requirements.md)
- [backend/app/domain/prototype_scorer.py](../backend/app/domain/prototype_scorer.py)
- [CAPSTONE_PROJECT_DATA_EXTRACTION.md](../CAPSTONE_PROJECT_DATA_EXTRACTION.md)

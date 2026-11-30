# Future Scope and Prioritized Improvements

Priorities are ordered to protect research validity and avoid scaling unsupported score claims.

| Priority | Current limitation | Proposed improvement | Technical requirements | Expected outcome |
|---:|---|---|---|---|
| P0 | No confirmed dataset or human labels | Approve a corpus with essays, prompts, dimensions, score anchors, multiple raters, consent/license and L1 metadata safeguards | Institutional approval, data license, data dictionary, rater protocol, access control | Permits defensible training and evaluation. |
| P0 | Current four dimensions/1–6 conflict with six/0–10 requirements | Freeze a single target rubric and migrate API/UI/database consistently | Dimension definitions, score normalization, task prompt, overall score rule, migration and compatibility tests | Reproducible contract and reportable results. |
| P0 | Role input can include privileged roles; feedback ownership needs verification | Restrict privileged account creation and enforce record ownership server-side | Auth policy, role tests, ownership tests, audit logging | Aligns implementation with documented access requirements. |
| P1 | No trained model or dataset pipeline; `ml/` missing | Implement a reproducible loader/split/baseline/model pipeline after data approval | Split manifests, dedup/leakage checks, seeds, model versioning, dependency lock, model card | Enables measured per-dimension predictions. |
| P1 | Heuristics rely on length/TTR/average sentence length | Keep heuristic as named baseline; add rubric/linguistically motivated model features and evidence extraction | Baseline comparisons, error analysis, expert review | Better construct alignment; no guarantee until evaluation. |
| P1 | Feedback templates are not tied to textual evidence | Generate/test evidence-grounded issue explanations with teacher review and safe fallbacks | Span-level signal schema, annotation, user-centered evaluation | More actionable, traceable feedback. |
| P1 | No human-reference performance or uncertainty results | Evaluate per dimension on held-out data with suitable regression/ordinal metrics and bootstrap intervals | Expert labels, split by learner/prompt, statistical analysis plan | Quantifies model agreement and uncertainty. |
| P1 | Fairness data/report empty | Pre-specify subgroup metrics and minimum sample size; report uncertainty, not binary “fair” claims | Approved metadata, group counts, reference labels, fairness review | Evidence-based subgroup error analysis. |
| P2 | No unit/API/browser test suite or stored report | Add isolated-database tests and browser critical-flow tests; document actual outcomes | Pytest fixtures, test DB, frontend test runner, CI | Regression protection and reproducible acceptance evidence. |
| P2 | SQLite/MySQL/Alembic setup gaps | Choose supported local DB, declare driver, add real migration revisions, fix MySQL DDL | Migration baseline, clean install tests, docker build | Repeatable clean setup. |
| P2 | No diagrams/results figures in source repository | Render editable Mermaid diagrams; add charts only after validated data or useful measured behavior exists | Mermaid renderer and documented provenance | Thesis-ready architecture figures without fabricated results. |
| P2 | Thesis metadata absent | Add verified names, roll numbers, guide and coordinator details in university template | Student/department confirmation | Complete administrative submission. |

Do not treat any expected outcome above as an achieved result. See [MISSING_INFORMATION.md](./MISSING_INFORMATION.md) and [docs/project_plan.md](../docs/project_plan.md).

# Missing Information Checklist

## Data and research evidence

- [ ] Original/approved dataset source, license/consent, and collection methodology.
- [ ] Task prompt/instructions and dimension/rubric definitions with score anchors.
- [ ] Human expert ratings for each dimension and rater adjudication/inter-rater plan.
- [ ] Data dictionary, missingness, duplicates, leakage, and privacy checks.
- [ ] Approved learner first-language/proficiency groups and sufficient group sample sizes.
- [ ] Dataset version, train/validation/test split manifests, and reproducibility hashes.
- [ ] Literature review based on full texts; validated citation style and research gap.
- [ ] Research question, hypotheses, ethics approval if learner outcomes are studied.

## Implementation

- [ ] Target six-dimension 0–10 API/scorer and proposed overall-score calculation.
- [ ] Stored assignment prompt and explicit task-fulfillment handling.
- [ ] Trained model, checkpoint, model card, inference code and dataset/model provenance.
- [ ] Evidence-grounded feedback and teacher review policy.
- [ ] Missing `ml/` package or remove/fix references in evaluation runner and Docker build.
- [ ] Declare `aiosqlite` if SQLite remains supported.
- [ ] Real Alembic migrations; reconcile MySQL schema timestamp syntax.
- [ ] Enforce registration role policy and feedback/assessment ownership.
- [ ] Clarify CPU/RAM/GPU support with actual runtime measurements.

## Testing and results

- [ ] Unit, API integration, browser E2E, role/ownership and database rollback tests.
- [ ] Per-dimension held-out metrics against expert reference, confidence intervals, baseline.
- [ ] Prompt/learner generalization analysis.
- [ ] L1 fairness, calibration, robustness, drift, latency and resource evaluations as appropriate.
- [ ] Test report listing executed, passed, failed, and not executed checks.
- [ ] Actual diagrams/screenshots and charts with sources/captions; no fabricated figures.

## Academic identity and formatting

- Student name(s), roll number(s), section and academic year: **NOT FOUND**.
- Formal department/branch designation: **NOT FOUND**; README only says “B.Tech CSE Capstone Project.”
- Supervisor, co-supervisor, project coordinator: **NOT FOUND**.
- KL University is stated by the student, but no institution detail/template is present in project files.
- Thesis formatting template, citation style mandated by KL University, presentation rubric and submission date: **NOT FOUND**.

## Safe treatment of current SQLite records

The operational DB has 7 essays and 7 prototype assessments, but record provenance and research consent are unknown. Do not use these records for thesis modeling or quote essay text until their provenance and permissions are established.

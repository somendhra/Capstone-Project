# Project Implementation Plan

## 1. Delivery Strategy

Develop in small vertical slices. Keep a working demonstration after each phase. Stabilize the backend and database before expanding the frontend or ML work.

Priority order:

1. Functional existing application.
2. Backend and database foundation.
3. Learner, teacher, and admin workflows.
4. Reliable six-dimension prototype assessment and feedback.
5. Frontend usability.
6. Automated testing.
7. Documentation and local Docker deployment.
8. Dataset-backed ML evaluation and model improvement.

## 2. Phase 0: Baseline and Requirements

### Work

- Freeze the six-dimension scoring contract and 0-10 rubric.
- Record current behavior and known limitations.
- Confirm local tools: Python 3.11+, Node 18+, Docker, and MySQL or the supported local database mode.
- Establish a Git repository if version history is required for submission.

### Files

- `docs/project_requirements.md`
- `docs/project_plan.md`
- `README.md`
- `.env.example`

### Verification

- Requirements are traceable to acceptance criteria.
- No unverified dataset or ML claims appear in the documentation.

## 3. Phase 1: Backend and Database Foundation

### Work

- Choose and document the development database mode. Prefer MySQL for Docker parity; keep SQLite only if it is fully supported and tested.
- Add the missing async SQLite dependency if SQLite remains supported, or make MySQL configuration mandatory for the production-like path.
- Replace invalid MySQL timestamp syntax in the standalone schema or make migrations the sole authoritative schema source.
- Create real Alembic revisions; currently the versions folder contains only `.gitkeep`.
- Ensure all models are imported consistently before metadata or migrations run.
- Remove or restrict automatic `create_all` behavior for production-like startup.
- Validate connection pooling, transaction rollback, and startup/shutdown behavior.
- Add health checks that distinguish application readiness from database readiness.

### Main files

- `backend/app/config.py`
- `backend/app/database/session.py`
- `backend/app/database/base.py`
- `backend/alembic/env.py`
- `backend/alembic/versions/`
- `database/schema.sql`
- `docker-compose.yml`
- `backend/requirements.txt`

### Verification

- Clean database initialization succeeds.
- `alembic upgrade head` succeeds against the supported database.
- Backend import and startup succeed.
- Health endpoint reports the expected database state.
- A failed transaction leaves no partial assessment records.

## 4. Phase 2: Authentication and Authorization

### Work

- Review password hashing, JWT creation, expiry, refresh, and invalid-token behavior.
- Prevent public registration from creating admin accounts unless explicitly enabled for development.
- Validate that token roles reflect the current database user, or define and test the policy for role changes.
- Enforce learner ownership in all learner-facing service methods.
- Test teacher access to cross-learner review and admin-only rejection.
- Add validation for pagination limits and malformed identifiers.

### Main files

- `backend/app/api/auth.py`
- `backend/app/auth/jwt.py`
- `backend/app/auth/password.py`
- `backend/app/auth/permissions.py`
- `backend/app/services/auth_service.py`
- `backend/app/repositories/user_repo.py`

### Verification

- Unauthenticated requests return 401.
- Insufficient roles return 403.
- Cross-user reads do not disclose whether another user's record exists.
- Passwords and tokens are absent from logs and error responses.

## 5. Phase 3: Six-Dimension Prototype Assessment

### Work

- Replace the current four prototype dimensions with the six required dimensions.
- Normalize prototype scores to 0-10.
- Add a documented dimension definition and rubric configuration.
- Add overall-score calculation as the mean of six dimensions.
- Separate task fulfillment from essay length; require a task prompt or report limited evaluation when absent.
- Add organization and task fulfillment scoring paths.
- Keep prototype status and low confidence visible in the API and UI.
- Improve rule-based grammar and punctuation checks without claiming full grammar correction.
- Add evidence objects or detected signals so feedback can reference the essay.
- Make the scorer interface replaceable by a later ML implementation.

### Main files

- `backend/app/domain/prototype_scorer.py`
- `backend/app/domain/text_preprocessor.py`
- `backend/app/domain/dimension_validator.py`
- `backend/app/domain/feedback_generator.py`
- `backend/app/services/assessment_service.py`
- `backend/app/models/assessment.py`
- `backend/app/models/dimension_score.py`
- `backend/app/schemas/assessment.py`
- `backend/app/schemas/dimension.py`
- `configs/evaluation_config.yaml`

### Verification

- Every completed assessment has exactly six required dimensions.
- Every score is within 0-10.
- Overall score matches the documented formula.
- Empty, malformed, and very large essays fail safely.
- Prototype output is never described as validated ML output.
- Feedback differs by dimension and reflects detected signals where available.

## 6. Phase 4: Immediate Assessment Workflow

### Work

- Preserve the current synchronous first version for a short, deterministic prototype path.
- Make assessment creation idempotent or define a safe duplicate policy.
- Ensure incomplete records cannot be serialized as completed results.
- Update essay status consistently for submitted, processing, assessed, and error states.
- Return stable status payloads for frontend loading and failure states.
- Extract an assessment runner interface so a background queue can be added later if runtime exceeds an agreed threshold.

### Verification

- Submit -> processing -> completed works end to end.
- A scorer exception produces a failed assessment and safe response.
- A second request behaves according to the duplicate policy.
- Assessment latency is recorded without making latency part of score quality.

## 7. Phase 5: Learner, Teacher, and Admin Workflows

### Learner

- Connect submit, result, and history pages to the API.
- Display six score cards, overall score, rubric explanations, prototype notice, and feedback.
- Add loading, empty, unauthorized, and failure states.

### Teacher

- Connect essay review and assessment history.
- Add progress summaries only from data actually available.
- Implement human feedback only if the database and API contract support it.

### Admin

- Connect user management, system status, experiments, and fairness views.
- Clearly show unavailable dataset/model metrics rather than empty claims.
- Protect all admin operations in backend routes.

### Verification

- Browser tests cover the critical learner journey.
- Teacher cannot perform admin operations.
- Learner cannot open teacher or admin pages through direct URLs or API calls.

## 8. Phase 6: Testing

### Unit tests

Cover preprocessing, six-dimension scoring, rubric normalization, overall-score calculation, validation, feedback classification, password handling, and JWT validation.

### API integration tests

Use an isolated test database. Cover registration, login, refresh, ownership, role checks, essay submission, assessment success, assessment failure, feedback retrieval, and transaction rollback.

### Browser end-to-end tests

Cover learner registration/login, essay submission, loading state, completed result, history, unauthorized route access, and a teacher/admin smoke path.

### Reporting

Maintain a test report that distinguishes:

- Passed tests.
- Failed tests, with the failure cause.
- Tests not executed.
- Environment limitations.

No test result should be reported until it has actually run.

## 9. Phase 7: Docker and Documentation

### Work

- Make `.env.example` complete and safe.
- Make Docker Compose startup order and health checks reliable.
- Document database initialization, migration commands, reset behavior, logs, and common failures.
- Document prototype limitations and the path to a trained model.
- Keep cloud deployment optional and avoid cloud-specific coupling.

### Verification

- A clean Docker environment starts the database, backend, and frontend.
- API docs are reachable.
- Frontend can reach the backend through the configured origin.
- No password or secret is committed.

## 10. Phase 8: Dataset Gate and ML Integration

This phase is blocked until a real dataset is supplied and approved.

### Work

- Inspect actual files and labels; do not download substitutes automatically.
- Verify dimensions, scale, missing values, duplicates, leakage, licensing, and metadata privacy.
- Build reproducible train/validation/test splits.
- Establish per-dimension baselines.
- Train or integrate an ML model behind the scorer interface.
- Compare model metrics with expert references.
- Report calibration and fairness metrics where sample sizes support them.
- Store model version, dataset version, configuration, seed, and evaluation run metadata.

### Exit criteria

- Model results are reproducible.
- Metrics are reported per dimension.
- Prototype and validated model outputs are distinguishable.
- Claims about accuracy are supported by actual reference data.

## 11. Dependencies and Gates

- Database foundation must pass before API workflow testing.
- Authentication and ownership checks must pass before frontend integration.
- Six-dimension scorer must pass before result UI completion.
- Stable API responses must exist before browser E2E tests.
- Dataset inspection must pass before ML training or fairness claims.
- Docker verification must pass before final submission.

## 12. Final Verification Checklist

- [ ] Six dimensions are present on every successful result.
- [ ] Scores use the 0-10 contract.
- [ ] Overall score formula is documented and correct.
- [ ] Prototype status and limitations are visible.
- [ ] Feedback is dimension-specific and actionable.
- [ ] Learner ownership is enforced server-side.
- [ ] Teacher and admin permissions are enforced server-side.
- [ ] Failed assessments cannot appear successful.
- [ ] Database migrations work on a clean database.
- [ ] Docker local deployment works from documented steps.
- [ ] Unit tests have run.
- [ ] API integration tests have run.
- [ ] Browser E2E tests have run.
- [ ] Test results identify passed, failed, and unexecuted tests.
- [ ] No dataset, expert score, or ML result has been fabricated.
- [ ] Secrets are externalized.
- [ ] Remaining limitations are documented.

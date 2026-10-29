# Multi-Dimensional Writing Proficiency Assessment System

## 1. Project Definition

This project is a web application for assessing learner essays across six separate writing dimensions and returning understandable, actionable feedback. The first release is a local Docker demonstration. It must clearly label heuristic results as prototype results until a suitable labeled dataset and validated model are available.

## 2. Problem and Objectives

The system addresses the weakness of a single holistic essay score: a learner may need different guidance for grammar, vocabulary, coherence, organization, argument quality, and task fulfillment.

Primary objectives:

- Provide separate scores from 0 to 10 for six dimensions.
- Explain what each score means using a reproducible rubric.
- Return an overall score using a documented aggregation method.
- Give dimension-specific, actionable feedback.
- Support learner, teacher, and admin workflows.
- Enforce authorization in backend dependencies and services.
- Maintain a working prototype without claiming unvalidated ML accuracy.
- Keep the assessment pipeline replaceable so a trained model can be added later.
- Support local Docker deployment without committing secrets.

## 3. Users and Permissions

### Learner

- Register and log in.
- Submit an essay with an optional title.
- See assessment progress, completed results, scores, and feedback.
- View personal essay and assessment history.
- Access only their own learner data.

### Teacher

- Log in with teacher privileges.
- Review learner essays and available assessments.
- Monitor learner progress through permitted review APIs.
- Add human feedback only through an explicitly implemented and audited workflow.
- Must not receive admin-only operations.

### Admin

- Perform teacher permissions.
- Manage users, roles, and active status.
- View system status and operational information.
- View fairness and experiment information where data exists.
- Manage relevant settings through protected backend APIs.

Role checks must be implemented on the backend. Frontend route hiding is only a usability feature, not a security control.

## 4. Assessment Dimensions

Every completed assessment must contain these six dimensions:

| Dimension | Meaning |
|---|---|
| Grammar | Grammar, sentence structure, and punctuation correctness |
| Vocabulary | Word choice, appropriateness, precision, and variety |
| Coherence | Logical flow and connections between ideas |
| Organization | Structure, paragraphing, introduction, and conclusion |
| Argument Quality | Claims, supporting evidence, and reasoning where applicable |
| Task Fulfillment | Response to the assigned topic and instructions |

Argument Quality must be marked as less applicable for essay types where argumentation is not expected, rather than silently treating essay length as argument quality.

## 5. Scoring Contract

Each dimension uses a 0-10 score:

- 0-3.9: Low. The dimension has substantial problems that interfere with clarity or task success.
- 4.0-6.9: Medium. The dimension is partly successful but has clear weaknesses.
- 7.0-10.0: High. The dimension is generally effective, with only minor weaknesses.

The boundaries and descriptions are a communication rubric, not evidence that the scores are objectively accurate.

The initial overall score is the arithmetic mean of the six dimension scores, rounded to one decimal place. The response must document that this is an unvalidated prototype aggregation unless reference assessments support a better method.

The system must expose whether an assessment is prototype or validated/model-backed. Prototype scores must not be described as expert ratings, validated predictions, or measured learner ability.

## 6. Assessment Processing

Initial behavior:

1. Learner submits an essay.
2. The system stores the essay as submitted.
3. The client starts assessment immediately.
4. The client shows a loading state.
5. The backend creates a processing assessment.
6. The pipeline preprocesses the text, scores all six dimensions, validates the scores, generates feedback, and stores the result.
7. The client displays the completed result.

Failure behavior:

- Failed processing must be stored as failed, with a safe user-facing error message and server-side diagnostic logging.
- An assessment with missing scores or feedback must not be returned as completed.
- Repeated requests must not create uncontrolled duplicate assessments. The desired idempotency behavior must be implemented and tested.
- The service boundary must allow later replacement with a background job without changing the public assessment contract.

## 7. Scoring and Feedback

The prototype must use a combination of transparent rules and templates. It must not use word count or essay length as the sole quality signal.

Minimum prototype behavior:

- Grammar: detectable punctuation and sentence-pattern checks, clearly labeled as limited rule-based checks.
- Vocabulary: repetition and basic lexical variety signals, with limitations documented.
- Coherence: transition and sentence/paragraph connection signals.
- Organization: paragraph structure, topic-sentence or section signals, and introduction/conclusion indicators.
- Argument Quality: claim/evidence/reasoning indicators only when the essay task requires argumentation.
- Task Fulfillment: requires a stored task prompt or assignment instruction; if no prompt is supplied, the result must say that task fulfillment cannot be fully evaluated.

Feedback must identify the dimension, issue, explanation, and practical recommendation. Generic feedback may be used as a fallback, but the normal path should reference detected evidence from the submitted text.

A future ML scorer may replace or supplement the prototype through a stable scoring interface. ML output can be used only after dataset validation, train/validation/test separation, metric reporting, and appropriate reference assessment comparison.

## 8. Dataset and Research Requirements

The repository currently documents the dataset as not provided. No dataset, expert ratings, or evaluation results may be invented.

When data becomes available, it must be inspected for:

- Essay text.
- Assignment/task prompt.
- Per-dimension expert scores for all six dimensions.
- Dimension definitions and score ranges.
- Learner metadata required for fairness analysis, with privacy safeguards.
- Missing values, duplicates, leakage, and licensing/consent constraints.

The ML phase must report per-dimension metrics, overall metrics, confidence/calibration information where appropriate, and fairness results by approved groups. Prototype demonstration results must remain separate from validated ML results.

## 9. Security, Privacy, and Reliability

- Passwords must be hashed and never logged.
- JWT secrets and database passwords must come from environment configuration.
- Registration must not allow arbitrary users to self-assign privileged roles in production.
- Every protected endpoint must validate token type, expiry, user identity, and role.
- Learners must not access another learner's essays or assessments.
- Teacher and admin access must be explicitly tested.
- Essay content and learner metadata are sensitive data and must not be exposed in unnecessary logs.
- Input size, title length, pagination values, and malformed payloads must be validated.
- CORS must use an explicit configured allow-list.
- Errors must not expose stack traces or secrets to clients.
- Database transactions must roll back failed assessments cleanly.

## 10. Non-Functional Requirements

- Local setup must be documented and reproducible with Docker Compose.
- Backend startup and database initialization must be deterministic.
- The UI must clearly represent loading, success, empty, unauthorized, and failure states.
- Assessment results must preserve the prototype/model status and score metadata.
- The design must allow a future asynchronous worker without changing learner-facing concepts.
- Important behavior must be covered by unit, API integration, and browser end-to-end tests.
- Documentation must report executed, passed, failed, and not-yet-executed tests honestly.

## 11. Current Repository Evidence

- Backend application and route registration: `backend/app/main.py`.
- Learner, teacher, and admin frontend routes: `frontend/src/router.tsx`.
- Current scoring implementation: `backend/app/domain/prototype_scorer.py`.
- Current prototype dimensions are four and use a 1-6 range; this does not meet the target contract.
- Current feedback templates cover four dimensions and are not yet essay-grounded.
- Dataset status is explicitly not provided in `data/README.md`.
- Database models are under `backend/app/models/`; migration versions currently contain only `.gitkeep`.
- Docker services are defined in `docker-compose.yml`.
- The checked-in SQL file uses `TIMESTAMP WITH TIME ZONE`, which requires correction or removal for MySQL 8 compatibility.
- The default configuration uses SQLite, but the backend dependency list does not currently include `aiosqlite`.

## 12. Acceptance Criteria

A release candidate is acceptable when:

- A clean local setup starts the database and backend successfully.
- A learner can register, log in, submit an essay, wait through assessment, and view six scores plus feedback.
- The overall score is present and its method is documented.
- Prototype status and limitations are visible.
- A learner cannot access another learner's data.
- Teacher and admin APIs reject insufficient roles.
- Admin operations are protected and tested.
- Failed assessments are not presented as successful.
- Unit, API integration, and browser E2E critical-path tests have been executed and reported.
- Docker setup and troubleshooting instructions work from a clean environment.
- No secrets or fabricated model/dataset claims are present.

# Test Cases and Execution Record

**Execution date:** 2026-11-26  
**Scope:** Safe in-memory domain checks, GET-only HTTP smoke checks, and frontend lint. No records were written to the operational database.

| ID | Test description | Input / procedure | Expected output | Actual output | Status |
|---|---|---|---|---|---|
| TC-DOM-001 | Accept text at minimum length | Valid text with 10 whitespace-delimited words | Input accepted and word count equals 10 | Valid; count 10 | PASS |
| TC-DOM-002 | Reject empty essay | Empty/whitespace-only string | Validation rejects submission | Rejected | PASS |
| TC-DOM-003 | Reject below-minimum essay | 9 whitespace-delimited words | Validation rejects submission | Rejected | PASS |
| TC-DOM-004 | Reject above-maximum essay | 10,001 whitespace-delimited words | Validation rejects submission | Rejected | PASS |
| TC-DOM-005 | Produce prototype scores | Fixed non-sensitive in-memory essay text | Four dimensions; each score within 1–6; confidence 0.1; prototype marker true | All assertions passed | PASS |
| TC-DOM-006 | Validate generated dimensions | The four scores from TC-DOM-005 | Scores pass configured range validation | All four accepted | PASS |
| TC-DOM-007 | Generate score-band feedback | Four valid prototype scores | One feedback entry for each generated dimension | Four entries generated | PASS |
| TC-HTTP-001 | Backend health endpoint | GET `http://127.0.0.1:8000/api/v1/health/` | HTTP 200 and health response | HTTP 200; DB connected; model not trained | PASS |
| TC-HTTP-002 | Frontend root page | GET `http://127.0.0.1:5173/` | HTTP 200 | HTTP 200 | PASS |
| TC-HTTP-003 | Vite API proxy | GET `http://127.0.0.1:5173/api/v1/health/` | Proxied health response, HTTP 200 | HTTP 200 | PASS |
| TC-LINT-001 | Frontend static lint | Run `npm run lint` in `frontend/` | Exit code 0; report diagnostics | Exit code 0; five warnings, no errors | PASS WITH WARNINGS |
| TC-API-001 | Full live registration/submission/assessment flow | `scripts/test_live_api.py` | Account, essay, assessment and feedback can be created/retrieved | Not run; script writes to existing SQLite database | NOT EXECUTED |
| TC-UNIT-001 | Automated unit/integration suite | Discover/run repository test suite | Tests pass | No `tests/` source tree found | NOT EXECUTED |
| TC-BUILD-001 | Frontend production build | `npm run build` in `frontend/` | Production bundle created | Not run; would overwrite existing `frontend/dist/` | NOT EXECUTED |
| TC-ML-001 | Offline evaluation | Execute configured evaluation on approved labeled corpus | Reproducible per-dimension metrics | No corpus or `ml/` source package; runner imports missing `ml` modules | NOT EXECUTED |
| TC-FAIR-001 | First-language fairness analysis | Evaluate score errors by adequately sized L1 groups | Group metrics and uncertainty with methodology | No reference labels/evaluation rows; not executable | NOT EXECUTED |
| TC-DOCKER-001 | Container deployment | Docker Compose build and startup | All services build and health checks pass | Docker unavailable; backend Dockerfile also references absent `ml/` | NOT EXECUTED |
| TC-PERF-001 | Load/latency/resource evaluation | Run documented load profile and collect measurements | Reproducible latency/throughput/resource report | No test protocol or measurements available | NOT EXECUTED |

## Lint warnings

The five warnings were:

1. `frontend/src/services/api.ts`: unused `refreshErr`.
2. `frontend/src/components/essay/EssayInput.tsx`: set-state-in-effect warning.
3. `frontend/src/router.tsx`: unused `Navigate`.
4. `frontend/src/context/AuthContext.tsx`: fast-refresh only-export-components warning.
5. `frontend/src/pages/Register.tsx`: unused `setProficiencyLevel`.

These are reported, not silently treated as clean lint. No unrelated code was changed to suppress them.

## Interpretation

Passing smoke assertions show only that the tested input boundaries, prototype functions, HTTP health paths, and lint command behaved as observed. They do not establish end-to-end learner workflow correctness, model accuracy, fairness, calibration, educational value, or production readiness.

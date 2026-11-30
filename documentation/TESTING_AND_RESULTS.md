# Testing and Results

## Test evidence collected on 2026-11-26

Only read-only checks were run. The API health and frontend requests do not create or alter learner/essay records. Domain smoke assertions ran in memory with fixed test strings and did not write a dataset.

| Check | Actual observation | Status |
|---|---|---|
| Text preprocessing: valid 10-word input | Returned valid and count 10 | PASS |
| Text preprocessing: blank input | Rejected | PASS |
| Text preprocessing: 9-word input | Rejected below minimum | PASS |
| Text preprocessing: 10,001-word input | Rejected above maximum | PASS |
| Prototype scorer output | Four dimensions; all scores 1–6, confidence 0.1, prototype flag true | PASS |
| Dimension validator | Accepted the four in-range scores | PASS |
| Feedback generator | Generated one entry for each of the four prototype dimensions | PASS |
| Backend `GET /api/v1/health/` | HTTP 200; database connected; ML model “NOT YET TRAINED” | PASS |
| Frontend `GET /` | HTTP 200 | PASS |
| Frontend `/api/v1/health/` proxy | HTTP 200 with backend health payload | PASS |
| Frontend `npm run lint` | Exit code 0; 5 warnings, no errors | PASS WITH WARNINGS |

Lint warnings observed:

1. `frontend/src/services/api.ts`: caught `refreshErr` is unused.
2. `frontend/src/components/essay/EssayInput.tsx`: React set-state-in-effect warning.
3. `frontend/src/router.tsx`: unused `Navigate` import.
4. `frontend/src/context/AuthContext.tsx`: fast-refresh only-export-components warning.
5. `frontend/src/pages/Register.tsx`: unused `setProficiencyLevel`.

## Tests not executed

| Test | Status | Reason |
|---|---|---|
| `scripts/test_live_api.py` full registration/essay/assessment/admin workflow | NOT EXECUTED | The script writes user, essay, assessment and feedback rows to the operational SQLite database; it was not run to preserve existing records. |
| Pytest unit/integration suite | NOT EXECUTED | No `tests/` source tree was found. |
| Frontend production build | NOT EXECUTED | `npm run build` writes to `frontend/dist`, which already contains project files; no existing files were to be overwritten. |
| Offline dataset/model evaluation | NOT EXECUTED | No dataset or `ml/` package exists; `scripts/run_evaluation.py` imports `ml.data.loader` and `ml.config`. |
| Fairness/calibration/model accuracy | NOT EXECUTED | No expert labels, trained model, split, or evaluation results. |
| Docker Compose deployment | NOT EXECUTED | Docker unavailable in the environment; additionally backend Dockerfile references missing `ml/`. |
| Load, latency distribution, memory, browser E2E | NOT EXECUTED | No benchmark protocol or test suite/artifacts available. |

See [test_cases/test_cases.md](./test_cases/test_cases.md) for case IDs, inputs, expectations, and actual status.

## Persisted application outputs (not model results)

The SQLite snapshot contains 7 completed prototype assessments, 28 dimension score rows and 28 feedback rows. The 4 per-dimension means/ranges are listed in [DATA_ANALYSIS.md](./DATA_ANALYSIS.md). They are descriptive summaries of the scorer's stored output only and cannot be called accuracy, precision, recall, F1, kappa, or expert agreement.

## Results unavailable

No genuine research experiment table, confusion matrix, metric report, comparison chart, trained model checkpoint, expert rating, fairness report, or calibration plot exists. No PNG results chart was generated because the available rows have unknown provenance and no ground truth; charting them as model performance would be misleading.

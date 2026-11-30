# Methodology

## Current development methodology

The repository plan describes incremental vertical slices: establish backend/database foundations, add auth and roles, implement assessment workflow, connect learner/teacher/admin views, test, then integrate a verified dataset and model. This is the planned engineering sequence in [docs/project_plan.md](../docs/project_plan.md), not a report of all phases having passed.

## Implemented application method

1. Accept learner title and essay content in the frontend.
2. Send authenticated request to the essay API.
3. Normalize Unicode to NFC, normalize whitespace/newlines, trim, count whitespace-delimited tokens and sentence-ending punctuation.
4. Reject empty, shorter-than-10-word, or longer-than-10,000-word text.
5. Persist accepted essay in SQLAlchemy database.
6. Synchronously compute four heuristic proxies, validate 1–6 range and confidence, store score rows.
7. Map each score to a high/mid/low template and persist feedback.
8. Return assessment; UI presents score cards, radar, strengths, improvements, and action plan.

Full path references: `frontend/src/hooks/useAssessment.ts`, `backend/app/services/essay_service.py`, `backend/app/services/assessment_service.py`, `backend/app/domain/text_preprocessor.py`, `backend/app/domain/prototype_scorer.py`, `backend/app/domain/dimension_validator.py`, `backend/app/domain/feedback_generator.py`.

## Formula and interpretation

For \(W\) whitespace-separated words, \(S=\max(1,\text{sentence count})\), \(U\) unique lowercased whitespace tokens, and \(L=W/S\):

\[
s_d = \mathrm{clamp}_{[1,6]}\left(\mathrm{round}_{1dp}(1 + 5r_d)\right)
\]

where \(r_d\) is the corresponding proxy:

\[
r_{\text{coherence}}=\min(S/5,1),\quad
r_{\text{vocabulary}}=U/\max(W,1),\quad
r_{\text{argumentation}}=\min(W/500,1)
\]

\[
r_{\text{grammar}}=
\begin{cases}
0.3 & L<5\\
0.4 & L>35\\
\min(L/20,1) & \text{otherwise}
\end{cases}
\]

Confidence is fixed at 0.1. These signals can demonstrate software behavior only; they are not calibrated or expert-validated writing scores. The current argumentation formula conflicts with the requirement not to use essay length as the sole quality signal.

## Planned dataset-backed research methodology (not executed)

The project plan requires an approved dataset with text, prompt/instructions, per-dimension human ratings, dimension definitions/ranges, and privacy-reviewed learner metadata. Once available, the plan calls for schema/data quality checks, leakage-aware train/validation/test splits, baseline models, per-dimension metrics, reproducibility metadata, and group fairness analysis.

Configuration proposes 70/15/15 train/validation/test proportions (implied by `val_size=0.15` and `test_size=0.15`), random seed 42, 1,000 bootstrap samples, MAE/RMSE/Pearson/Spearman and optionally quadratic weighted kappa; fairness by first language with minimum group size 30 and 95% intervals. No model, split, or metric result currently exists.

## Diagram sources

Actual-code diagrams are stored as editable Mermaid files in `figures/`. They describe the current four-dimension prototype only. No future ML model is represented as currently implemented.

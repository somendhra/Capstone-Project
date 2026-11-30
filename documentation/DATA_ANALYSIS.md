# Data and Dataset Analysis

## Dataset availability

There is no separate original essay dataset in the workspace. `data/README.md` explicitly states “NOT PROVIDED”; `data/` contains only the README and `.gitkeep`. No CSV, TSV, Excel, JSONL, notebook, Parquet, or licensed corpus was found. Do not treat the SQLite application database as a research dataset.

## Current input and information sources

| Source | Used today? | Evidence and limitation |
|---|---|---|
| Learner-authored essay input | Yes | Essay API accepts submitted content; input provenance/consent process is not documented. |
| Operational SQLite database | Yes | Stores accounts, essays, assessments, prototype scores and feedback; provenance of existing rows is unknown. |
| Static scoring logic/templates | Yes | `prototype_scorer.py` and `feedback_generator.py`; not external data or learned parameters. |
| Config files | Yes/planned | ML/evaluation YAMLs define proposed settings; model fields are TBD and no training pipeline uses them. |
| External API | Not found | Frontend API base path is same-origin `/api/v1`; no third-party scoring API integration was found. |
| Static/model files | No model found | `artifacts/` only has `.gitkeep`; no model checkpoint. |
| Generated or synthetic dataset | No file found | No synthetic corpus file is present. In-memory smoke-test text is not research data. |

## SQLite operational database snapshot

Snapshot date 2026-11-26: `users` 4, `learner_metadata` 3, `essays` 7, `assessments` 7, `dimension_scores` 28, `feedback_items` 28. Seven essays are assessed; all seven assessments are completed and prototype-marked. Four score dimensions are present, each with 7 values. Each stored confidence value is 0.1.

Prototype output means (not performance metrics): argumentation 3.157 (range 1.4–5.0), coherence 5.714 (4.0–6.0), grammar 5.157 (3.0–6.0), vocabulary 4.557 (3.9–5.8). Essay word counts range 41–403, mean 215; 3 records have no title. An exact content duplicate check on these 7 records found none. Essay contents and account identifiers are not included here.

All research reference/result tables are empty: `expert_ratings`, `model_versions`, `experiments`, `evaluation_runs`, `fairness_results`, `calibration_results`, and `system_events` each have 0 rows. The database is not known to be synthetic or representative; treat its source and consent status as unknown.

## Feature/label inventory

No separate dataset feature matrix or targets exist. In the application schema:

- **Input-like fields:** essay `content`, optional `title`, `word_count`, `status`; user metadata `first_language`, `proficiency_level`.
- **Prototype output fields:** `dimension_name`, `predicted_score`, `confidence`, `min_score`, `max_score`, `is_valid`, `validation_notes`.
- **Feedback fields:** category, issue, explanation, recommendation, priority.
- **Research design fields, currently unpopulated:** expert score/rater ID, model/dataset version, experiment seed/config, train/validation/test split metrics, subgroup fairness, calibration.

See [`backend/writing_assessment.db` and its full table schema](../CAPSTONE_PROJECT_DATA_EXTRACTION.md#3-dataset-description) for the exact columns and types.

## Cleaning and feature engineering in current code

- Unicode NFC normalization.
- Collapse repeated spaces/tabs, normalize CRLF/CR to LF, collapse runs of 3+ line breaks to 2, trim.
- Count words by `split()`; sentence count by splitting on `.`, `!`, `?`.
- Reject blank, under 10 words, or over 10,000 words.
- Scorer token diversity uses lowercased whitespace token set; average sentence length and essay length provide other proxies.
- No trained feature selection, stemming, lemmatization, spell correction, grammar parser, sampling, or train/test split is implemented.

## Missingness and duplicates

For the seven operational essay rows, 3 optional titles are null/blank; no exact duplicate essay content was found. This is not a research-dataset missingness/duplicate audit. No target labels exist, so label missingness, class balance, rater disagreement, leakage, and group representation cannot be calculated.

## Appropriate next data approach

1. Obtain institutional approval and a documented license/consent basis before collecting or importing essays.
2. Define target constructs and rubrics before model training; collect prompt, text, multiple independent human ratings, adjudication, rater metadata, and score ranges.
3. Collect first-language/proficiency metadata only with a defined research purpose, consent/privacy safeguards, and sample-size plan.
4. Keep original data outside public Git; maintain versioned, access-controlled data manifests/checksums.
5. Create reproducible splits by learner and/or prompt as appropriate to the research question; prevent text duplicates and related submissions from crossing splits.
6. Use synthetic text only for interface/unit boundary tests. Label it synthetic and never include it in model-performance evidence.

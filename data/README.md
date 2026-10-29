# Dataset Directory

## Status: NOT PROVIDED

This directory is reserved for the project dataset.

## Required Dataset Structure

The system expects a dataset containing:

1. **Essay texts** — The actual learner-written essays
2. **Expert ratings** — Per-dimension scores assigned by human experts
3. **Dimension definitions** — Names, descriptions, and score ranges for each writing dimension
4. **Learner metadata** — First-language groups (required for O3 fairness analysis)

## Important Rules

- **DO NOT** download datasets automatically
- **DO NOT** use substitute datasets without explicit approval
- **DO NOT** commit dataset files to git (they are in .gitignore)

## When the Dataset is Available

1. Place the dataset file(s) in this directory
2. Run the data verification gate (Phase 8)
3. The system will inspect the actual schema and derive the pipeline from it

## File Naming Convention

When placing data here, use descriptive names:
```
data/
├── essays_raw.csv          # or .tsv, .json, .parquet
├── expert_ratings.csv      # if separate from essays
├── dimension_definitions.json
└── README.md               # this file
```

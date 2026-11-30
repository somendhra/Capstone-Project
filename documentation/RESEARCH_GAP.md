# Research Gap

## What the sources establish

Published work has studied rule/feature-based scoring, neural scoring, classroom AWE, construct validity for L2 writing, explainability, and fairness evaluation. The survey by Ke and Ng describes dimension-specific labeled corpus scarcity; the Madnani et al. RSMTool work demonstrates subgroup/construct-irrelevant-factor evaluation tools. These findings do not establish that the current project is novel.

## Evidence from this workspace

- Requirements propose six dimensions, actionable feedback, clear prototype/model labeling, and first-language fairness analysis.
- Active scorer implements four 1–6 text-statistic proxies with generic score-band feedback.
- No source corpus, expert ratings, model, evaluation run, fairness result, or calibration output is present.
- Operational SQLite rows are not verified research data and have unknown provenance.

## Provisional, testable gap

A possible study could evaluate whether a rubric-grounded, dimension-specific feedback workflow—compared with a holistic-only or simpler baseline—produces useful dimension-level agreement and actionable revision guidance for a defined learner population, while reporting error patterns across approved L1 groups.

This is a **research direction, not a validated gap or contribution**. A final gap requires a structured literature search, clear construct/rubric definition, target-population and dataset review, and confirmation that no directly comparable system answers the research question.

## Candidate questions (not yet approved)

1. How well can a dataset-backed system predict each specified writing-dimension score on an independent test set?
2. Does its error or bias vary by prompt and first-language subgroup after controlling for reference-score distribution?
3. Do dimension-specific explanations and feedback improve revision quality compared with score-only feedback?

Q1/Q2 require an approved, labeled corpus and sufficient subgroup size. Q3 additionally requires an ethically approved learner study and a pre-registered outcome design. The present code/database cannot answer them.

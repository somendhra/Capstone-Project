# Multi-Dimensional Writing Proficiency Assessment System

**A Capstone Project Report Draft**  
**Degree:** Bachelor of Technology  
**Discipline:** Computer Science and Engineering  
**Institution:** Koneru Lakshmaiah Education Foundation (KLEF) — verify official wording  
**Student name(s) and roll number(s):** [INSERT VERIFIED DETAILS]  
**Project supervisor:** [INSERT VERIFIED NAME AND DESIGNATION]  
**Academic year:** [INSERT VERIFIED ACADEMIC YEAR]  
**Evidence snapshot:** 26 November 2026  
**Document status:** Working draft; not ready for submission

> **Draft and academic-integrity notice.** This report describes the source code and bounded checks documented in the project workspace. The current application is a heuristic prototype, not a trained or validated AI assessment model. No dataset-backed model-performance, fairness, calibration, or learning-impact results are available. Replace all bracketed fields with verified information, confirm institutional formatting and citation requirements, and append the institution-required plagiarism report before submission. The current draft is shorter than the university guideline’s 50-page minimum; it must be expanded using verified project evidence, not filler or invented results.

## Declaration

**[Draft for student review and signature; do not submit unsigned.]**

We, **[student name(s) and roll number(s)]**, declare that this project report entitled **“Multi-Dimensional Writing Proficiency Assessment System”** is a record of the work completed by us under the guidance of **[supervisor name and designation]** in partial fulfillment of the requirements for the award of the Bachelor of Technology degree in Computer Science and Engineering during **[academic year]**. We further declare that the statements, results, and sources in the final report will be checked against the project evidence and appropriately acknowledged.

Signatures: **[Student 1]** · **[Student 2, if applicable]** · **[Student 3, if applicable]**

## Certificate

**[To be completed and signed only by the authorized supervisor and department.]**

This is to certify that the project report entitled **“Multi-Dimensional Writing Proficiency Assessment System”**, submitted by **[student name(s) and roll number(s)]**, is submitted in partial fulfillment of the requirements for the award of the Bachelor of Technology degree in Computer Science and Engineering at **[official institution name]** during **[academic year]**.

**Project Supervisor:** [Name, designation, signature, date]  
**Project Coordinator:** [Name, designation, signature, date]  
**Head of Department:** [Name, designation, signature, date]

## Acknowledgements

**[Complete with the actual contributors and obtain their approval before submission.]**

The project team gratefully acknowledges the guidance of **[supervisor name]**, the support of **[department and institution]**, and the contributions of **[other contributors, if applicable]**. This section should identify only people who actually supported the project.

## Abstract

This report documents the design and implementation status of a web application intended to support multidimensional writing assessment and actionable feedback. The project motivation is that a single holistic score may not show learners which aspects of writing need revision. The intended assessment framework identifies six dimensions—Grammar, Vocabulary, Coherence, Organization, Argument Quality, and Task Fulfillment—and proposes dimension-specific explanations and educator oversight. The supplied research manuscript describes a planned framework and evaluation; it does not provide completed experiments for the implementation documented here.

The inspected application consists of a React and TypeScript frontend, a FastAPI backend, SQLAlchemy persistence, authentication and role-oriented workflows. For a submitted essay, the active prototype normalizes and validates the text, persists the essay, computes four deterministic text-statistic proxies (coherence, vocabulary, grammar, and argumentation) on a 1–6 scale, validates the outputs, and selects score-band feedback templates. The prototype does not implement the intended six-dimension 0–10 rubric, a trained predictive model, or an overall score. Its fixed confidence value and surface-statistic features are not calibrated evidence of writing proficiency.

Bounded checks documented in the workspace include in-memory domain assertions, HTTP health and frontend proxy checks, and frontend linting. These checks passed as recorded, with five lint warnings. No approved research dataset, expert ratings, trained model, independent evaluation, fairness result, or learning-impact study was available. Consequently, this report claims a software prototype and its observed behavior only; it does not claim predictive accuracy, fairness, or educational benefit. The principal next steps are to confirm the rubric and research question, obtain approved human-rated data, align the implementation to the target contract, add isolated automated tests, and evaluate the system under a reproducible protocol.

**Keywords:** automated writing assessment; writing proficiency; dimension-specific feedback; educational software; heuristic prototype; fairness evaluation

## Contents

**Update the automatic table of contents in Word before final submission.**

- Chapter 1 — Introduction
- Chapter 2 — Literature Survey
- Chapter 3 — System Analysis and Design
- Chapter 4 — Implementation and Methodology
- Chapter 5 — Experimental Investigation and Testing
- Chapter 6 — Results and Discussion
- Chapter 7 — Conclusion and Future Work
- References
- Appendices

# Chapter 1: Introduction

## 1.1 Background

Writing is a complex ability involving language use, organization, coherence, argument development, and responsiveness to a task. Automated essay scoring (AES) estimates scores from written responses, while automated writing evaluation (AWE) may additionally support feedback and revision. Research in these areas includes feature-based and neural scoring methods, classroom use, validity concerns, and fairness analyses [2], [4], [8]–[13].

The project’s stated motivation is that a holistic score alone gives limited direction about what a learner should improve. A multidimensional interface could present separate evidence about different writing traits and connect assessment to revision guidance. This is a design motivation, not a measured finding about learners using this particular application. Demonstrating instructional value would require a separately designed and approved study.

## 1.2 Problem statement

The project seeks to build a learner-facing application that accepts an essay and presents dimension-oriented assessment and feedback. The engineering challenge is to distinguish intended capabilities from implemented behavior and to avoid representing unvalidated heuristic outputs as reliable measures of writing proficiency.

The current implementation illustrates this distinction: it provides an end-to-end software workflow but uses four simple text-statistic proxies on a 1–6 scale. The project requirements describe six dimensions on a 0–10 scale. The discrepancy means that the present prototype does not yet satisfy the intended assessment contract.

## 1.3 Aim and objectives

The overall aim is to develop a web-based writing-assessment prototype that can be extended toward transparent, multidimensional feedback and evaluated against appropriate human references.

The project’s intended objectives are:

1. Define a consistent rubric and score contract for Grammar, Vocabulary, Coherence, Organization, Argument Quality, and Task Fulfillment.
2. Provide a learner workflow for essay submission and review of assessment feedback.
3. Provide teacher- and administrator-oriented views for reviewing submissions and system information.
4. Keep prototype outputs distinguishable from validated model predictions.
5. Establish a reproducible route to dataset-backed evaluation and subgroup analysis after data approval.

The inspected source supports objectives 2 and parts of 3 through software scaffolding. Objectives 1, 4, and 5 require further implementation, verification, or research evidence.

## 1.4 Scope

The current report covers the source-code prototype, its four deterministic scoring proxies, persistence and user-facing workflow, and the bounded checks recorded in the workspace. It does not claim to train or validate an ML model. It does not use the operational database as a research corpus because the provenance and consent status of its essay records are unknown.

The target rubric, overall-score calculation, dataset, human-rating protocol, model training, calibration, fairness, and learning-impact evaluation are treated as future work. Requirements and proposed evaluation settings are not presented as completed outcomes.

## 1.5 Research questions and contribution status

The following are candidate questions for a future, supervisor-approved study, not questions answered by this prototype:

- How accurately can a system predict each defined writing-dimension score on an independent, appropriately split dataset?
- Do prediction errors vary by prompt or approved learner subgroup, with adequate sample sizes and uncertainty reporting?
- Does dimension-specific feedback improve revision quality compared with score-only feedback?

The contribution supported by current evidence is an integrated web-software prototype for essay submission and heuristic, dimension-oriented feedback. A validated scoring contribution, a proven research gap, fairness, or improvement in learner outcomes is not supported by available evidence.

## 1.6 Report organization

Chapter 2 summarizes relevant AES/AWE literature and the provisional research gap. Chapter 3 describes requirements, architecture, and data. Chapter 4 documents the implemented workflow and scoring method. Chapter 5 records tests and the evaluation plan. Chapter 6 discusses observed behavior and limitations. Chapter 7 concludes with prioritized next steps.

# Chapter 2: Literature Survey

## 2.1 Automated scoring and writing evaluation

Automated scoring research spans manually designed features, statistical models, neural approaches, and systems used in educational settings. Historical overviews describe early approaches and their assumptions [8], while later surveys summarize task definitions, corpora, methods, and outstanding challenges [4]. Neural scoring provides a possible modeling direction, but published results are tied to the corpora, prompts, and evaluation procedures used in each study [10].

Automated scoring agreement should not be conflated with pedagogical usefulness. Classroom research has examined how automated writing evaluation is used in practice [11]. A system intended to help learners revise must therefore be assessed not only for score agreement but also for the clarity and usefulness of feedback, and potentially through a separate learning-outcome study.

## 2.2 Validity, dimensions, and fairness

Writing scores require a clear definition of the construct being assessed. Work on English-language learners highlights the importance of considering learner context in automated scoring [12]. Research and tools for subgroup analysis show that fairness claims require appropriate labels, relevant group information, sufficient samples, and explicit analysis rather than the presence of a configuration option alone [6].

Dimension-specific evaluation is especially relevant to this project because its target is not only a holistic essay score. Each dimension needs a defined rubric, suitable human reference ratings, and a metric appropriate to the score scale. Corpus resources can provide useful starting points, but the TOEFL11 corpus description, for example, does not automatically supply the six target trait labels or permission for every proposed use [3].

Feature-based systems also require scrutiny of construct relevance. Word count or lexical diversity can be computed reproducibly, but a text statistic does not by itself establish argument quality, grammar, or coherence. Critical discussion of surface-feature dependence is directly relevant to the active prototype’s length-based argumentation proxy [7].

## 2.3 Explainability and feedback

Interpretable features and explanation techniques can help communicate why a model produced a score, but an explanation is not proof that the score measures the intended construct. Work on explainable scoring motivates evaluation of both predictive and pedagogical value [5]. For this project, feedback should eventually refer to identifiable evidence in the essay and be reviewed for clarity and usefulness. The current implementation instead selects generic feedback templates from score bands.

## 2.4 Comparison and implications

The selected literature indicates that AES/AWE includes distinct tasks: score prediction, construct validation, subgroup error analysis, feedback quality, and learning impact. These require different evidence and methods. A successful software workflow cannot substitute for labeled data or a valid evaluation design.

| Theme | Relevance to this project | Evidence currently available |
|---|---|---|
| Score prediction | Requires held-out essays with human ratings for each target trait | No labeled dataset or model |
| Construct validity | Requires a defensible rubric and evidence that inputs and scores align with it | Target rubric and active scorer differ |
| Feedback quality | Requires feedback review and evidence-linked suggestions | Current templates are generic |
| Fairness | Requires permitted subgroup data, adequate group sizes, and uncertainty analysis | No fairness results |
| Educational impact | Requires an approved comparative learner study | No impact study |

## 2.5 Provisional research gap

The project’s requirements combine multidimensional assessment, actionable feedback, explicit prototype/model status, and a proposed first-language fairness review. Existing literature addresses several parts of this combination, so novelty cannot be claimed from the combination alone. The provisional direction is to evaluate a rubric-grounded, dimension-specific workflow for a defined learner population, including per-dimension agreement and subgroup error analysis where suitable data are available.

This is a research direction, not a validated gap. A defensible gap requires a structured literature search, full-text review, a precise rubric, and confirmation that directly comparable systems do not already answer the selected research question.

# Chapter 3: System Analysis and Design

## 3.1 Intended users and workflows

The application is intended to support learners submitting essays and reviewing results, teachers reviewing work, and administrators accessing system-oriented views. The source contains frontend pages and backend route groups for these roles. The presence of a route or page does not itself verify all end-to-end behavior or production access-control policy.

The main implemented workflow is: a learner enters an essay; the frontend sends it to the API; the backend normalizes and validates the text; accepted content is persisted; the assessment service invokes the prototype scorer and validator; score-band feedback is generated and stored; and the frontend displays result cards and related visual summaries.

## 3.2 Functional requirements and status

| Requirement | Target | Current implementation status |
|---|---|---|
| Submit and store essay | Learner submits title/content for assessment | Implemented in application flow |
| Dimension-level results | Six named dimensions on a 0–10 scale | Not met: four dimensions on a 1–6 scale |
| Overall score | Mean or other approved aggregation | Not implemented in active scoring flow |
| Task fulfillment | Compare response with assignment prompt | Not implemented; prompt is unavailable to scorer |
| Explanatory feedback | Actionable suggestions connected to assessment | Partial: generic score-band templates |
| Authentication and roles | Learner, teacher, administrator workflows | Components and views present; policy needs verification |
| Reproducible ML evaluation | Versioned dataset, splits, model, metrics | Not implemented; evaluation runner has missing `ml/` imports |
| Fairness and calibration | Evidence-based analyses with uncertainty | Models/configuration exist, but no results or reference data |

## 3.3 Architecture

The current architecture is a React and TypeScript single-page application, a Vite development server and `/api` proxy, a FastAPI API under `/api/v1`, application services, domain logic, repositories, SQLAlchemy models, and a SQLite local default with a MySQL deployment option.

```text
Browser (learner / teacher / administrator)
        |
React + TypeScript frontend
        |
Vite development server and /api proxy
        |
FastAPI routes (/api/v1)
        |
Application services
   |                     |
Domain logic        Repositories / SQLAlchemy
   |                     |
Prototype scoring       SQLite local default
and feedback            MySQL option
```

Editable Mermaid diagrams documenting the inspected code are maintained in `documentation/figures/`. They describe the current system and do not imply that a trained model or dataset pipeline exists.

## 3.4 Data model and data availability

The application models users, learner metadata, essays, assessments, dimension scores, feedback, and research-oriented entities such as expert ratings, model versions, evaluation runs, fairness results, and calibration results. The latter entities provide scaffolding only; the inspected snapshot contains no populated research evaluation results.

The standalone dataset is not provided. The operational SQLite snapshot documented in the workspace contains seven essays and seven completed prototype assessments. Its provenance and consent status are unknown, and it has no expert target ratings. These records are not treated as a research dataset in this report.

## 3.5 Non-functional and safety considerations

The application requires reliable persistence, understandable feedback, controlled access to learner records, and reproducible evaluation before any educational or high-stakes use. The inspected workspace identifies unresolved concerns including privileged role creation policy, ownership checks for feedback retrieval, missing automated tests, incomplete migrations, and absent `ml/` source referenced by deployment/evaluation files. These are outstanding review items, not claims that a production deployment has passed security or reliability validation.

# Chapter 4: Implementation and Methodology

## 4.1 Technologies

The backend uses Python, FastAPI, Uvicorn, SQLAlchemy, Pydantic, and authentication components. The frontend uses TypeScript, React, React Router, Axios, and Vite. SQLite is the local default, with MySQL and container configuration present. Declared machine-learning dependencies do not demonstrate that a model is implemented or trained.

## 4.2 Essay processing

The preprocessing path normalizes Unicode to NFC, normalizes whitespace and line endings, trims text, counts whitespace-separated words, and estimates sentence count from `.`, `!`, and `?`. The current validator rejects empty input, text shorter than ten words, and text longer than ten thousand words. These are software input rules and do not define a writing-quality rubric.

## 4.3 Active prototype scoring

Let \(W\) be the number of whitespace-separated words, \(S\) the sentence count with a minimum value of one, \(U\) the count of unique lowercased whitespace tokens, and \(L=W/S\). The current raw proxies are:

- Coherence: \(r_c = \min(S/5, 1)\)
- Vocabulary: \(r_v = U/\max(W,1)\)
- Grammar: \(r_g = 0.3\) when \(L<5\); \(0.4\) when \(L>35\); otherwise \(\min(L/20,1)\)
- Argumentation: \(r_a = \min(W/500,1)\)

Each proxy is mapped to a score by `round(1 + 5 × r, 1)` and clamped to the 1–6 range. The scorer assigns fixed confidence 0.1 and marks its outputs as prototype results. The active score set does not include Organization or Task Fulfillment. Word count as the argumentation proxy is not evidence that argument quality is measured.

## 4.4 Feedback and persistence

After scoring, validation checks the supported score range and confidence metadata. The feedback generator maps each score to a high, medium, or low template for the supported dimensions. Feedback is not currently tied to specific spans or claims in the submitted essay. Score and feedback records are persisted using the application’s SQLAlchemy-backed data flow.

## 4.5 Planned research methodology — not executed

A future evaluation requires an approved dataset with essay text, prompts, rubric definitions, multiple human ratings per dimension, a rater protocol, documented consent or license, and privacy-reviewed learner metadata where needed. Before modeling, the team should document data quality, missingness, duplicate and leakage checks, and the research question.

The project configuration proposes a 70/15/15 train/validation/test split, random seed 42, and 1,000 bootstrap samples. It also names candidate regression and association metrics and a possible minimum subgroup size of 30. These are configuration proposals, not executed experimental settings or results. The final protocol must be selected and justified with the supervisor, dataset, and score scale.

# Chapter 5: Experimental Investigation and Testing

## 5.1 Verification performed

The project’s evidence documentation records bounded checks performed on 26 November 2026. Domain assertions ran in memory and did not add learner records. Read-only HTTP checks were used for health and frontend routes.

| Check | Recorded observation | Status |
|---|---|---|
| Valid ten-word preprocessing input | Accepted with count 10 | Pass |
| Blank input | Rejected | Pass |
| Nine-word input | Rejected below minimum | Pass |
| 10,001-word input | Rejected above maximum | Pass |
| Prototype scorer | Four outputs, each within 1–6, confidence 0.1, prototype flag true | Pass |
| Dimension validation | Accepted in-range prototype scores | Pass |
| Feedback generation | Produced entries for the four supported dimensions | Pass |
| Backend health endpoint | HTTP 200; database connected; model reported not trained | Pass |
| Frontend root and API proxy | HTTP 200 responses | Pass |
| Frontend lint | Exit code 0; five warnings and no errors | Pass with warnings |

These are smoke checks, not a comprehensive test suite, research experiment, or independent acceptance study.

## 5.2 Tests not executed

The mutating live API script was not run against the operational database. No source test tree was found for a pytest unit/integration suite. A frontend production build was not run because it would overwrite existing generated files. Dataset/model evaluation, fairness, calibration, latency benchmarking, browser end-to-end tests, and Docker deployment were not executed.

The recorded lint warnings include an unused caught error, a React state-in-effect warning, an unused import, a fast-refresh warning, and an unused setter. See `documentation/TESTING_AND_RESULTS.md` for the detailed warning locations and test-case inventory.

## 5.3 Dataset-backed evaluation plan

Once an approved dataset and reference ratings exist, the study should:

1. Freeze the construct definitions, score anchors, prompts, target population, and analysis plan.
2. Audit data quality, consent/license, duplicates, missingness, and possible prompt/learner leakage.
3. Define reproducible splits matched to the research question; preserve split manifests and random seeds.
4. Compare a transparent baseline with any proposed learned model.
5. Report per-dimension performance against human reference ratings with suitable uncertainty intervals.
6. Analyze prompt and approved subgroup error patterns only where sample sizes support meaningful interpretation.
7. Evaluate feedback clarity and usefulness separately from score prediction.
8. Record environment, versions, exclusions, failed runs, and limitations.

No step in this future protocol should be reported as completed until its inputs, execution, and outputs are recorded.

# Chapter 6: Results and Discussion

## 6.1 Software behavior observed

The documented checks support that the prototype’s preprocessing boundaries, four-score output shape, validator, feedback generator, health route, frontend route/proxy, and lint command behaved as recorded. The health endpoint explicitly reported that a model was not trained. The frontend lint command returned success with five warnings.

The inspected operational database snapshot contains seven completed prototype assessments, 28 dimension-score rows, and 28 feedback rows. The workspace’s aggregate means and ranges are descriptive summaries of the heuristic outputs only. Because the records have unknown provenance and no expert targets, these values cannot support accuracy, agreement, quality, fairness, or learning claims.

## 6.2 Research results unavailable

No trained model checkpoint, dataset split, expert-rating comparison, confusion matrix, predictive metric, fairness report, calibration plot, or learning-outcome measurement was available. Accordingly, predictive performance, human agreement, subgroup fairness, calibration, and educational impact are **not evaluated**.

## 6.3 Interpretation

The project demonstrates a useful software integration path from essay entry to stored, dimension-oriented prototype feedback. It also exposes a substantial gap between the target design and current behavior. Four simple text statistics cannot establish the intended six writing constructs; a fixed confidence value is not a calibrated probability; and generic score bands do not constitute evidence-linked feedback.

The central result at this stage is therefore a prototype status and an evidence gap, not a model result. Treating the current outputs as validated assessment would overstate what the project has shown. Future claims depend on rubric alignment, permitted data, human ratings, reproducible evaluation, and suitable review of learner-facing feedback.

## 6.4 Limitations

The principal limitations are: the six-dimension target contract is not implemented; no task prompt is available to assess task fulfillment; the active scorer uses shallow heuristics; the feedback is not essay-span grounded; the dataset is absent; the operational records have unknown provenance; there are no human labels or trained model; and automated test, fairness, calibration, and learning-impact evidence is missing. In addition, the deployment/evaluation setup contains unresolved packaging and access-control concerns noted in the implementation inventory.

# Chapter 7: Conclusion and Future Work

## 7.1 Conclusion

The Multi-Dimensional Writing Proficiency Assessment System is an in-progress educational web application. Its current software supports essay submission and persistence, four deterministic heuristic score dimensions on a 1–6 scale, templated feedback, and learner/teacher/administrator-oriented application views. Bounded smoke checks and frontend lint results are documented.

The implementation does not yet provide the intended six-dimension 0–10 assessment contract, overall score, trained predictive model, approved research dataset, or dataset-backed evaluation. No fairness, calibration, or educational-impact conclusion is supported. The work should be presented as a functional prototype with important research and engineering tasks remaining.

## 7.2 Prioritized future work

**Priority 0 — Research and requirements foundation**

- Confirm the institutional rubric, score ranges, dimension anchors, and aggregation rule with the supervisor.
- Define a narrow research question and verify the literature gap through a structured full-text review.
- Obtain appropriate data approval, licenses/consent, and human ratings before research use.
- Align the API, database, scorer, and interface to the agreed contract.
- Review role creation and record ownership before use with real learners.

**Priority 1 — Validated assessment and feedback**

- Implement a reproducible data pipeline and transparent baseline after data approval.
- Evaluate each dimension against held-out human references with suitable metrics and uncertainty.
- Conduct subgroup analysis only with approved metadata and adequate sample sizes.
- Develop evidence-grounded feedback and review it with educators and learners under an approved protocol.
- Separate scoring agreement from instructional impact in the study design.

**Priority 2 — Software quality and submission readiness**

- Add isolated database, API, authorization, and browser-flow tests.
- Repair or remove references to missing `ml/` modules; validate fresh setup and deployment.
- Add real database migrations and declare supported database drivers.
- Re-run checks on a clean environment and preserve exact outcomes.
- Verify student and supervisor metadata, references, institutional formatting, figures, page numbering, and plagiarism report.

## References

**Numbering below is alphabetic by first author/title, subject to final confirmation against the university’s required citation style.**

[1] “A Multi-Dimensional Writing Proficiency Assessment Framework for Actionable Learner Feedback,” unpublished manuscript supplied by the project team, author and publication details to be verified.

[2] Y. Attali, “Reliability-based feature weighting for automated essay scoring,” *Applied Psychological Measurement*, vol. 39, no. 4, pp. 303–313, 2015, doi: 10.1177/0146621614561630.

[3] D. Blanchard, J. Tetreault, D. Higgins, A. Cahill, and M. Chodorow, “TOEFL11: A corpus of non-native English,” *ETS Research Report Series*, vol. 2013, no. 2, 2013, doi: 10.1002/j.2333-8504.2013.tb02331.x.

[4] Z. Ke and V. Ng, “Automated essay scoring: A survey of the state of the art,” in *Proceedings of the Twenty-Eighth International Joint Conference on Artificial Intelligence*, 2019, pp. 6300–6308, doi: 10.24963/ijcai.2019/879.

[5] V. Kumar and D. Boulanger, “Explainable automated essay scoring: Deep learning really has pedagogical value,” *Frontiers in Education*, vol. 5, art. 572367, 2020, doi: 10.3389/feduc.2020.572367.

[6] N. Madnani, A. Loukina, A. von Davier, J. Burstein, and A. Cahill, “Building better open-source tools to support fairness in automated scoring,” in *Proceedings of the First ACL Workshop on Ethics in Natural Language Processing*, 2017, pp. 41–52, doi: 10.18653/v1/W17-1605.

[7] L. Perelman, “When ‘the state of the art’ is counting words,” *Assessing Writing*, vol. 21, 2014, doi: 10.1016/j.asw.2014.05.001.

[8] L. M. Rudner and P. Gagné, “An overview of three approaches to scoring written essays by computer,” *Practical Assessment, Research & Evaluation*, vol. 7, no. 1, 2000, doi: 10.7275/m6xa-zg39.

[9] M. D. Shermis, “State-of-the-art automated essay scoring: Competition, results, and future directions from a United States demonstration,” *Assessing Writing*, vol. 20, pp. 53–76, 2014, doi: 10.1016/j.asw.2013.04.001.

[10] K. Taghipour and H. T. Ng, “A neural approach to automated essay scoring,” in *Proceedings of the 2016 Conference on Empirical Methods in Natural Language Processing*, 2016, pp. 1882–1891, doi: 10.18653/v1/D16-1193.

[11] M. Warschauer and D. Grimes, “Automated writing assessment in the classroom,” *Pedagogies: An International Journal*, vol. 3, no. 1, pp. 22–36, 2008, doi: 10.1080/15544800701771580.

[12] S. C. Weigle, “English language learners and automated scoring of essays: Critical considerations,” *Assessing Writing*, vol. 18, no. 1, pp. 85–99, 2013, doi: 10.1016/j.asw.2012.10.006.

[13] N. Zhai and X. Ma, “The effectiveness of automated writing evaluation on writing quality: A meta-analysis,” *Journal of Educational Computing Research*, vol. 61, no. 4, pp. 875–900, 2023, doi: 10.1177/07356331221127300.

## Appendix A: Evidence and reproducibility notes

The evidence snapshot and source-grounded status are documented in `CAPSTONE_FINAL_STATUS.md`, `CAPSTONE_PROJECT_DATA_EXTRACTION.md`, and the `documentation/` directory. The active scorer is in `backend/app/domain/prototype_scorer.py`; preprocessing, validation, and feedback logic are in the corresponding modules under `backend/app/domain/`. The report’s test summary is transcribed from `documentation/TESTING_AND_RESULTS.md` and `documentation/test_cases/test_cases.md`.

The project workspace includes editable Mermaid files for architecture, workflow, data flow, use case, activity, sequence, and component diagrams in `documentation/figures/`. Rendered versions and captions should be checked and inserted into the final formatted report if required.

## Appendix B: Submission checklist

- [ ] Confirm all student names, roll numbers, academic year, department, institution wording, and supervisor/coordinator details.
- [ ] Obtain supervisor approval for the research question, rubric, methodology, and scope.
- [ ] Confirm data consent/license and institutional approvals before analyzing learner essays.
- [ ] Implement and test the agreed target rubric.
- [ ] Run reproducible experiments and report only measured results.
- [ ] Verify every reference and format citations to the required institutional style.
- [ ] Update the table of contents, lists, and page numbers in Word.
- [ ] Confirm the final report meets the 50–100-page requirement with substantive, verified material.
- [ ] Attach the required plagiarism report at the end of the final soft-copy report.


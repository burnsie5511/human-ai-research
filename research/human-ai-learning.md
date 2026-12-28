# Proposed protocol: learning alongside advancing AI

**Stage:** proposal, not a completed study. **Duration:** six months, conditional on resources and access. **Initial participant:** the researcher (self-study).

## Research questions

1. Does AI-guided teaching improve a person's ability to explain and solve unfamiliar problems without AI, compared with unaided study or direct answer assistance?
2. Which collaboration strategies support transfer to new problems, appropriate uncertainty and independent verification rather than dependence?
3. How can an adaptable evaluation protocol remain informative when available AI models change?

The motivating question is how humans may continue to participate meaningfully in an uncertain future of increasingly capable AI. This project does not purport to test superintelligence itself.

## Proposed hypotheses

Guided teaching with retrieval practice and feedback may improve delayed unassisted performance compared with answer-first assistance at matched study time. AI assistance may improve immediate task output without an equivalent improvement in later understanding. These hypotheses may be disproved.

## Method

Start with a 12-session feasibility pilot, followed by a proposed 36-session main self-study if feasible. Use comparable unfamiliar low-risk tasks in mathematics, scientific reasoning, and software literacy, screened for prior familiarity. Assign matched topic sets to three learning conditions in randomized blocks, with a fixed 30-minute study period per session. Separate task sets to minimize carryover. Record condition order, prior familiarity, task difficulty, study time, model identifier, prompt template and actual API usage.

| Condition | Study intervention |
| --- | --- |
| Unaided | Study from a curated reference without conversational AI. |
| Direct assistance | Use AI for explanations and solutions on practice items. |
| Guided teaching | AI asks scaffolded questions, requests explanations and gives corrective feedback. |

All conditions use equivalent assessment procedures: baseline unassisted test, immediate unassisted test, delayed unassisted assessment after approximately seven days, and unseen transfer items. No answer key is shown before an assessment. Use independently validated reference answers and a fixed scoring rubric. Record human confidence before scoring. Store de-identified study results locally, not private conversations. No external participants or sensitive tasks in the initial self-study.

## Analysis

Primary outcome: delayed unassisted accuracy change from baseline, summarized by condition with session counts and missingness. Secondary outcomes: immediate unassisted gain, transfer accuracy, confidence calibration (Brier score for binary correctness), time, assisted performance and qualitative error categories. Report session-level variation and order effects; do not treat multiple answers from one participant as independent people. For the feasibility phase, emphasize descriptive results rather than significance claims. Changes to the protocol must be logged, and the main analysis rules frozen before main data collection.

The scoring demo in this repository shows the intended metric calculations using fabricated rows. Real tasks will require a separate validated assessment bank and scoring audit. The single-person design cannot support claims about humanity as a whole, and self-scoring may introduce bias. A later independent reviewer or multi-participant study would require explicit recruitment, consent and appropriate ethics review.

## API use and cost control

Standard API access would support fixed-condition experiments, controlled model comparisons, feedback and documented settings. No fine-tuning or unreleased-model access is needed. An illustrative budget is up to USD 1,000 in grant credits, subject to actual model prices, token counts and access: 15% feasibility, 55% main comparisons, 20% replication/sensitivity checks, 10% reserve. This is a provisional ceiling, not a price quote or commitment to spend; calculate the per-session budget before collecting data, log usage, and stop before the awarded limit. Local offline evaluation is used where possible. No external service expenditure without authorization.

## Milestones

| Month | Proposed milestone |
| --- | --- |
| 1 | Review related literature, define rubric, create and validate task sets; pilot feasibility. |
| 2 | Refine and freeze main protocol; document budget and consent/privacy boundaries. |
| 3–4 | Conduct main self-study, including delayed assessments. |
| 5 | Analyze paired session outcomes, inspect errors and run limited sensitivity checks. |
| 6 | Publish sanitized methodology, results (including null/negative findings), limitations and reproducibility materials if appropriate. |

## Safeguards

Maintain user control, distinguish assistance from retained understanding, use non-sensitive tasks, document model changes, avoid sharing credentials/private logs, and make no claim of affiliation, general human improvement or future model behavior. Do not give AI agents unrestricted access or allow them to modify the research protocol autonomously.

# Exploratory local AI pilot: evidence and limitations

**Status:** retrospective engineering notes, December 2026. Not a paper or independently replicated result.

## Environment and purpose

The personal research environment used two CPU-oriented computers and a desktop with an NVIDIA RTX 3080 Ti (12 GB) for bounded local AI experiments. An earlier pipeline used a small Qwen3 1.7B student, a larger teacher, verified example curation and separately held-out synthetic reasoning tasks. Experimental fitting was isolated from the live model. Training and inference were subject to local resource constraints; candidates were evaluated before any promotion.

## Selected internal observations

These counts are transcribed from dated entries in the private project record. They are selected examples illustrating failure modes, not a complete run inventory or a statistical comparison across a common dataset.

| Observation date (UTC) | Original correct | Candidate correct | Original valid | Candidate valid | Regressions | Decision |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Dec 26, 17:11 | 8/48 | 4/48 | 30/48 | 48/48 | 6 | Not saved; live model unchanged |
| Dec 26, 17:56 (independent round 6) | 5/48 | 1/48 | 27/48 | 48/48 | 4 | Validation failed; no promotion |
| Dec 27, 04:00 (round 15) | 34/48 | 41/48 | 40/48* | 47/48* | 1 | Not saved; no promotion |

*Formatting counts for round 15 are from the later controller status snapshot. All runs are internal reports rather than raw results independently audited for this portfolio.*

The local project also reported a teacher-coaching dialogue pilot that failed its quality threshold. Continuous learning was stopped after repeated quality failures, including insufficient baseline answer-format validity. A later recovery attempt was also blocked on the formatting gate. These were appropriate reasons to avoid claiming progress.

## Interpretation

- Better output formatting is not necessarily better reasoning. In the two December 26 observations, valid answer counts rose while correct answer counts fell.
- The round 15 score difference is descriptive only. Paired item-level outcomes, the exact dataset, training exposure checks and independently rerun evaluation are needed to interpret the result. A regression was present, and the candidate was rejected.
- No result here establishes general intelligence improvement, transfer beyond synthetic tasks or a production-worthy model.
- Hardware and software telemetry describe an engineering workflow; they do not establish scientific validity.

## Next steps for research integrity

Freeze benchmark versions, record exact model identifiers and evaluation settings, separate output-format errors from semantic errors, retain item-level results and report failures. Use matched paired comparisons only where item identities and test conditions are confirmed. A new human learning study should be separate from these historic model-training experiments.

## Provenance and access

Source: private project record, dated Dec 26–27 2026, and a Dec 28 controller snapshot. This public summary omits operational identifiers and private records. Original datasets and logs are not published in this repository. A qualified reader therefore cannot reproduce the historic experiments from this summary alone. No institutional affiliation or external review is implied.

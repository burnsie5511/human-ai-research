# Human–AI Research
### Lucas Burns · Independent AI experimentation · Canada

**How can people continue to learn, adapt and contribute as artificial intelligence approaches or surpasses human capabilities in more domains?**

I am an independent learner and builder exploring the future of intelligence through hands-on experimentation. My interests are human–AI collaboration, the difference between producing an answer and understanding it, reliable knowledge acquisition, and responsible adaptation to technological change. I want to understand what advanced AI can do, where its limits lie, and how people can remain meaningful contributors as those limits change.

## Latest research update — December 30, 2026

**[Lucas B. Project HS Restoration](research/hs-restoration/README.md)** is an ongoing human-directed, AI-assisted biomedical research case study. Since the original portfolio was prepared, the project has developed a versioned evidence ledger through Phase 79 (partial), with public-data analyses, clinical endpoint audits, reproducibility checks and explicit records of unresolved evidence. The updated project page includes concrete numerical examples, a runnable arithmetic demonstration and archive provenance. This is exploratory research, not a demonstrated cure or clinical trial.

## What I have worked on

My personal three-computer experimental environment was developed through human-directed, AI-assisted software work. It has supported distributed local model evaluation, independently checkable reasoning tasks, experimental small-model adaptation, and quality gates intended to prevent unreliable candidates from replacing working systems. Its current supervisor role is separate from the earlier experimental training pipeline.

| Project | Evidence and status |
| --- | --- |
| Distributed experimentation | Three consumer computers; two CPU-oriented workers and one GPU workstation; task dispatch, status and independent checks documented internally. |
| Local model evaluation | Exploratory synthetic reasoning tasks and separate holdout sets; evaluation formatting proved an important confound. |
| Model adaptation | Experimental fitting performed; candidates rejected when accuracy declined or regressions appeared. No demonstrated general intelligence gain. |
| Human–AI learning study | Proposed research design; no results yet. |
| HS Restoration | Ongoing applied human–AI research case study; versioned evidence, public-data computation and verification workflow. [See current progress](research/hs-restoration/README.md). |

## A lesson from the pilot

An internal experimental run reported a rise from 34/48 to 41/48 on a synthetic holdout, but recorded a regression; the candidate was not saved or promoted. Other runs showed worse accuracy even when output formatting improved. These are internal engineering observations, not peer-reviewed or independently replicated findings. They motivate separating apparent progress from dependable improvement.

See [pilot notes](research/pilot-notes.md) for the context and limits, and [the proposed research protocol](research/human-ai-learning.md) for a concrete next step. A [local evaluation example](examples/) illustrates how I intend to distinguish assisted performance from retained human understanding.

## Research direction

My proposed study begins with myself as a single participant. I want to compare unaided learning, direct AI assistance and AI-guided teaching across matched unfamiliar tasks, then measure unassisted retention and transfer. This would help distinguish temporary assistance from learning that remains useful after the AI is removed. It would also examine uncertainty, errors and overreliance.

The project would use standard OpenAI API access, if approved, to conduct repeatable model comparisons and retain auditable experiment settings. It does not require access to unreleased models, fine-tuning or internal OpenAI systems. A broader study would require additional participants and appropriate ethics and consent review.

## Repository contents

- [HS Restoration research portfolio](research/hs-restoration/README.md) — research streams, concrete examples, human–AI workflow and verified archive checkpoint; private working research is not included.

- `research/pilot-notes.md` — retrospective notes and caveats on prior experiments.
- `research/human-ai-learning.md` — proposed single-participant research design and evaluation plan.
- `examples/score_learning.py` — runnable, dependency-free scoring example.
- `examples/demo.csv` — invented demonstration data, **not experimental results**.
- `tests/test_score_learning.py` — unit tests for the scoring example.

Run locally with Python 3.10+ (no API calls, packages or paid services):

```sh
python examples/score_learning.py examples/demo.csv
python -m unittest discover -s tests -v
```

## Research integrity

I distinguish hypotheses from results, maintain human control, use held-out assessments, and aim to report failures as well as successes. This public portfolio intentionally excludes private chats, credentials, machine access details and private project records. The historical pilot's raw data and training artifacts are not included; reproducing those specific results would require further provenance and validation. The scoring example is new illustrative code, not the historical implementation.

This is an independent project and not affiliated with or endorsed by OpenAI. No API grant or institutional affiliation is claimed. The proposed research and demonstration code were prepared with AI assistance under my direction.

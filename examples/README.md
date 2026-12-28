# Local scoring demonstration

`demo.csv` contains deliberately invented scores, not observations. Each row is one assessment item with a session, learning condition, phase, binary correctness and the learner's confidence (probability of correctness). The script computes accuracy, Brier score and baseline-to-delayed change using matched sessions with both assessments. It equally weights matched sessions, rejects duplicate item IDs within a phase, and shows incomplete-session counts. No model or network is used.

From the repository root: `python examples/score_learning.py examples/demo.csv`. The result is a descriptive illustration only, not an inferential analysis.

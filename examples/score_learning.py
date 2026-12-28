"""Offline descriptive scoring for an illustrative human learning study."""
import csv
import math
import sys
from collections import defaultdict
from statistics import mean

CONDITIONS = ("unaided", "direct", "guided")
PHASES = ("baseline", "immediate", "delayed", "transfer")

def summarize(rows):
    groups = defaultdict(list)
    sessions = defaultdict(lambda: defaultdict(list))
    seen = set()
    session_conditions = {}
    for r in rows:
        condition, phase, session, item = (r[k].strip() for k in ("condition", "phase", "session", "item"))
        if condition not in CONDITIONS or phase not in PHASES or not session or not item:
            raise ValueError("Invalid condition, phase, session or item")
        if session in session_conditions and session_conditions[session] != condition:
            raise ValueError("A session must have exactly one condition")
        session_conditions[session] = condition
        key = (session, phase, item)
        if key in seen:
            raise ValueError("Duplicate assessment item")
        seen.add(key)
        correct = int(r["correct"])
        confidence = float(r["confidence"])
        if correct not in (0, 1) or not math.isfinite(confidence) or not 0 <= confidence <= 1:
            raise ValueError("Invalid correctness or confidence")
        groups[condition, phase].append((correct, confidence))
        sessions[condition, session][phase].append(correct)
    if not seen:
        raise ValueError("No observations")
    output = {"phases": {}, "delayed_changes": {}}
    for (condition, phase), values in sorted(groups.items()):
        output["phases"][condition, phase] = {"n_items": len(values), "accuracy": mean(a for a, _ in values), "brier": mean((c-a)**2 for a,c in values)}
    for condition in CONDITIONS:
        eligible = [v for (c,_), v in sessions.items() if c == condition]
        paired = [mean(v["delayed"])-mean(v["baseline"]) for v in eligible if v["baseline"] and v["delayed"]]
        output["delayed_changes"][condition] = {"paired_sessions": len(paired), "incomplete_sessions": len(eligible)-len(paired), "mean_change": mean(paired) if paired else None}
    return output

def main(path):
    with open(path, newline="", encoding="utf-8") as f:
        results = summarize(csv.DictReader(f))
    print("Descriptive results (verify data provenance before interpretation)")
    for (condition, phase), v in results["phases"].items():
        print(f"{condition:8} {phase:10} n={v['n_items']:3} accuracy={v['accuracy']:.1%} Brier={v['brier']:.3f}")
    for c, v in results["delayed_changes"].items():
        change = v["mean_change"]
        print(f"{c:8} paired sessions={v['paired_sessions']} incomplete={v['incomplete_sessions']} delayed change=" + (f"{change:+.1%}" if change is not None else "N/A"))

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python examples/score_learning.py DATA.csv")
    main(sys.argv[1])

#!/usr/bin/env python3
"""Deterministic score for a story audit (see reference/scoring.md).

Usage: python -I score.py findings.json [more.json ...]
Prints one JSON object per input with score, pass flag and counts.
"""
import json
import sys

DEFAULT_WEIGHTS = {"blocks": 25, "fix": 8, "suggestion": 2}
SEVERITIES = set(DEFAULT_WEIGHTS)
CONFIDENCES = {"high", "medium", "low"}


def score(data):
    weights = {**DEFAULT_WEIGHTS, **(data.get("weights") or {})}
    counted = {"blocks": 0, "fix": 0, "suggestion": 0}
    to_check, rejected = [], 0
    for f in data.get("findings", []):
        sev = f.get("severity")
        conf = f.get("confidence", "high")
        if sev not in SEVERITIES:
            raise ValueError(f"finding {f.get('id')}: unknown severity {sev!r}")
        if conf not in CONFIDENCES:
            raise ValueError(f"finding {f.get('id')}: unknown confidence {conf!r}")
        if f.get("decision") == "rejected":
            rejected += 1
            continue
        if conf == "low":
            to_check.append(f.get("id"))
            continue
        counted[sev] += 1
    total = sum(weights[s] * n for s, n in counted.items())
    return {
        "story": data.get("story"),
        "score": max(0, 100 - total),
        "passes": counted["blocks"] == 0,
        "counts": counted,
        "to_check": to_check,
        "rejected": rejected,
    }


def main(paths):
    if not paths:
        sys.exit(__doc__)
    for p in paths:
        with open(p, encoding="utf-8") as fh:
            print(json.dumps(score(json.load(fh)), ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1:])

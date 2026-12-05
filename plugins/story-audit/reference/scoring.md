# Scoring and effectiveness

The model finds and explains; the score is computed by a fixed formula so it is repeatable. Run `python -I scripts/score.py <findings.json>` (plugin-root path) or apply the same formula by hand when no shell is available.

## Story score

```
score = max(0, 100 − Σ weight(severity))   for findings with confidence high or medium
weights (default, overridable in the profile under audit.weights):
  blocks 25 · fix 8 · suggestion 2
```

- A story with any `blocks` finding does **not pass**, whatever its score.
- Low-confidence findings go to a "To check" list and do not change the score.
- Findings the Product Owner rejects during review are removed and recorded (see Calibration).

## Feature and channel results

- Feature (level 2): list contradictions, gaps and moved scope; report the mean story score and the share of QA points attributed to stories.
- Channels (level 3): count contradictions, accepted differences and unverified items.

## Effectiveness (per feature and sprint)

| Measure | Formula |
| --- | --- |
| QA points due to the story | story-attributed QA points ÷ all classified QA points |
| Rule compliance | stories without `blocks` ÷ stories audited |
| Traceability | criteria with correct image + named sources ÷ criteria |
| Open contradictions | count by level (story · feature · channels), minus accepted differences |

Compare with the previous audit of the same feature: the loop works if QA points due to the story fall over time.

## Calibration

Every finding the Product Owner accepts or rejects is recorded with the audit (finding code, decision). Over time this gives the auditor's precision per check. A rejected finding that was clearly wrong becomes a regression case in `evals/` with the story text and the expected result, so the next version does not repeat it.

## findings.json (input of score.py)

```json
{"story": "ABC-123", "weights": {"blocks": 25, "fix": 8, "suggestion": 2},
 "findings": [{"id": "F1", "severity": "fix", "confidence": "high", "decision": "accepted"}]}
```

`decision` is optional (`accepted`, `rejected`, or absent while pending). Rejected findings are ignored.

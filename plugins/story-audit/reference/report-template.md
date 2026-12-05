# Audit report template

Write the report in the profile's story language. One report per channel at levels 1–2; one separate report for level 3. Draft it in the conversation or a local file first; publish to `audit.reports.location` only after the Product Owner approves.

```
Audit — <feature or story> — <market> — <channel or "mobile ↔ web"> — <date>
Scope: <epic/stories, sprints> · Sources read: <tracker, wiki, design, QA reviews>
Result: <N> stories · <passing>/<N> pass · mean score <x> · QA points due to stories <y %>

1. Summary (3 lines: what is wrong, what to fix first, what to decide)

2. Findings
| # | Level | Story / criterion | Type | Severity | Confidence | Finding (quote both sides for contradictions) | Proposed fix |

3. Decisions needed
| # | Question | Recommendation |

4. QA attribution
| QA item | Point | Attributed to | Evidence |

5. Registry candidates
| Lesson | Applies when | Evidence | New or repeat of L-… |

6. To check (low confidence)

7. Previous audit comparison (if any)
```

Rules for the report:

- Quote, do not paraphrase, the texts that contradict each other.
- A proposed fix is the corrected text, ready to paste.
- Do not edit tickets. The Product Owner names a ticket to have the writer apply a fix.
- If `ai_mentions_allowed` is false, the published report does not mention Claude or AI tools.

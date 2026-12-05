# Audit checks

Each finding has a **severity** (`blocks`, `fix`, `suggestion`), a **confidence** (`high`, `medium`, `low`), a **type** from `reference/findings-format.md`, the evidence (criterion number or quoted text) and a **proposed fix** written as the corrected text, not only as advice.

Use the market's knowledge base (writing rules and standard behaviors) and the approved lessons of the findings registry. Cite rules by their exact name. Never use another market's rules or data.

## Level 1 — one story (`sa-story`)

Structure and wording

1. Template sections present and in order; criteria numbered per profile. (fix)
2. Each criterion: one trigger. More than one "when" in a scenario → propose splitting. (fix)
3. Keywords in logical order: given → when → then; "and" continues the previous keyword, never starts a criterion. (fix)
4. Size: more than ~8 lines of "then" or more than ~20 criteria in the story → propose a split. (suggestion)
5. Vague or optional words in a requirement (see the lists below). (fix; `pragmatic`)
6. Struck-through, duplicated or broken-numbered criteria; leftover migration notes; literal formatting symbols (`*`, `\n`). (fix; `syntactic`)

Consistency inside the story

7. No criterion contradicts another criterion, the description, the scope or the out-of-scope list. Quote both sides. (blocks; `semantic`)
8. The "As a / I want / so that" matches the channel and the criteria (no mobile actor in a web story, no web control in a mobile story). (blocks; `channel`)
9. The story does not exclude the very case it exists for (e.g. a story to unlock users that rejects locked users). (blocks; `semantic`)

Traceability

10. Each criterion with a screen has an image from the design file of the story's channel; criteria without a screen carry no visual-reference line. (fix)
11. Each service, catalog or message is named from the services inventory or the design; nothing invented. (blocks)
12. Each applicable standard behavior is cited by name; declared exceptions are explicit. (fix)
13. Market data are the story's market (phone, ID document, currency, geographic catalogs, social links). (blocks; `market-data`)
14. Every applicable `approved` lesson of the registry is handled in some criterion. (fix)

Testability

15. Each "then" is observable by QA: a visible text, state, navigation or service call. Pending items say who decides. (fix)
16. Each service or catalog that can fail has its error behavior. (blocks if missing)

### Vague-word lists (extend per language)

- Spanish: adecuado, apropiado, correcto (sin decir cuál), rápido, ágil, amigable, intuitivo, según corresponda, en lo posible, si aplica, etc., entre otros, y/o, varios, algunos, normalmente, eventualmente, debería poder, de ser necesario, mensaje genérico, error correspondiente, formato válido (sin definirlo).
- English: appropriate, adequate, fast, user-friendly, intuitive, as needed, if applicable, where possible, etc., and/or, some, several, normally, eventually, should be able to, generic message, valid format (undefined).

## Level 2 — one feature in one channel, across stories and sprints (`sa-feature`)

Build the **feature map** first (see `agents/audit-collector.md`): per story, its sprint(s), status, scope, out-of-scope, shared elements it describes, references to sibling stories, and edits after development started.

1. **Gaps:** an item out of scope in one story that no sibling covers or explicitly defers. (blocks; `semantic`)
2. **Overlaps:** the same element (screen, sheet, field, message, rule) defined in two stories with different texts, rules or limits. Quote both. (blocks if behavior differs, fix if only wording differs)
3. **Shared element drift:** a component reused across stories (an account picker, a confirmation sheet, an error screen) described differently. Propose one canonical description and which story owns it. (fix)
4. **Moved scope:** something removed from a story in a later sprint must appear in another story or in an explicit deferral; something added later must not contradict an earlier, already-developed story. (blocks if lost)
5. **Broken references:** "covered in KEY" that points to a story that does not cover it, or to a closed or cancelled ticket. (fix)
6. **QA attribution:** for each QA review point and bug linked to the feature, classify it (story · development · environment · design) with `agents/qa-classifier.md`. Story-attributed points become findings and registry candidates.

## Level 3 — one feature across channels (`sa-channels`)

Pair each mobile story with its web counterpart (same epic or feature, same flow; the profile's channel settings say how to tell them apart).

Compare **business rules**: validations and formats, limits and amounts, messages and their texts, states and transitions, services and catalogs, market data, session and security rules.

Classify each difference:

- **Contradiction** — the same rule differs and nothing justifies it. (blocks)
- **Accepted difference** — explained by the nature of the channel (modal instead of screen, no device keyboard, breadcrumbs instead of back button, new tab vs in-app browser) AND shown in that channel's design, or listed in the market's accepted-differences table (the channel equivalences in the knowledge base). (no finding)
- **Unverified** — not enough information; list what is needed. (suggestion, confidence low)

A difference the Product Owner accepts during review is proposed for the accepted-differences table, so it is not reported again.

Out of scope for this plugin: verifying the running app. QA tests the product; this audit checks that the stories are precise and consistent before and after QA.

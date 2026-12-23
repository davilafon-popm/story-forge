# story-forge and story-audit: separate, and better together

[Español](integration.es.md) · Added in story-forge 0.4.0 / story-audit 0.1.0

> The whole ecosystem — story-forge, story-audit and story-verify, the scenarios that use one, two or three of them, the shared stores and the learning brief — is described in [reference/ecosystem.md](../plugins/story-forge/reference/ecosystem.md). This page covers writing and auditing together.

story-forge and story-audit live in separate repositories ([story-forge](https://github.com/davilafon-popm/story-forge), [story-audit](https://github.com/davilafon-popm/story-audit)). Install one, the other, or both; story-forge's marketplace lists both, and story-audit also has its own (`/plugin marketplace add davilafon-popm/story-audit`).

| You want to | Install | You get |
| --- | --- | --- |
| Write stories from requirements and designs | `story-forge` | Precheck, sources, design images, drafting, lint, publishing, sprint retro |
| Audit stories you already have (written by anyone, with any tool) | `story-audit` | Story, feature-across-sprints and mobile-vs-web audits, scores, QA attribution, report |
| Both, with a learning loop | both | The audit's lessons reach the next story the writer drafts |

```
/plugin install story-forge --marketplace davilafon-popm/story-forge
/plugin install story-audit --marketplace davilafon-popm/story-forge
```

## What they share

Three things, all optional and owned by the team, not by either plugin:

1. **The team profile** (`story-forge.profile.yaml`). story-audit reads the same file. The sections only one plugin needs are ignored by the other (`publishing` by story-audit; `audit` by story-forge).
2. **The check catalog** (`reference/check-catalog.md`, identical in both repositories): story-forge's lint runs its "draft" checks and story-audit runs all of them, with the same IDs.
3. **The findings registry**, one per market (`markets[].findings`), with the format in `reference/findings-format.md`. Both plugins carry an identical copy of that file; `tools/check_shared_contracts.py` in each repository keeps them equal.

## Contract versions and compatibility

Every shared contract carries a version in its title (`(v1)`) and is checked word for word in CI by `tools/check_shared_contracts.py`. A breaking change to a contract raises its version and ships in every repository that carries it in the same release.

| Contract | Version | story-forge | story-audit | story-verify |
| --- | --- | --- | --- | --- |
| `reference/ecosystem.md` | v1 | 0.6.0+ | 0.3.0+ | 0.3.0+ |
| `reference/findings-format.md` | v1 | 0.4.0+ | 0.1.0+ | 0.3.0+ |
| `reference/check-catalog.md` | v1 | 0.5.0+ | 0.2.0+ | — |
| Audit record (`record_version`) | 1 | — | 0.2.0+ | schema only, 0.4.0+ |
| Verification record (`record_version`) | 2 | — | reads 0.4.0+ | 0.2.0+ (reads v1) |
| QA ledger line | 1 | — | 0.2.0+ | reads 0.2.0+ |
| JSON schemas (`reference/schemas/`) | 1 | — | 0.4.0+ | 0.4.0+ |
| `scripts/build_brief.py`, `scripts/schema_check.py` | — | — | 0.4.0+ | 0.4.0+ |
| `tools/check_shared_contracts.py`, `tools/release.py` | — | 0.7.0+ | 0.4.0+ | 0.4.0+ |

Tested together: story-forge 0.7.1, story-audit 0.4.1, story-verify 0.4.0.

## The loop

1. story-audit (`sa-audit`) audits stories and QA reviews and adds **candidate** lessons to the registry. story-forge's retro (`sf-retro`) and lint can add candidates too.
2. The Product Owner approves or rejects them (`sa-findings`, or by editing the registry).
3. When writing, story-forge's source reader loads the **approved** lessons that apply to the story's market, channel and situation, plus a brief of sibling stories; the writer handles them and lists them in a "Previous findings applied" table (not published); the lint checks them.
4. A lesson that repeats (`audit.promote_after`, default 3) is proposed as a knowledge-base rule and lint check, then retired from the registry.

Without the registry, each plugin works exactly as before.

## Using your own writer

story-audit does not need story-forge. Any writer (a person, another plugin, a prompt) closes the loop by reading the approved lessons of the registry before writing. The format is plain: a table on a wiki page or in a markdown file.

## Company-specific setups

Keep company data (sites, project keys, page ids, components, phone numbers) in a private profile in your working folder. Never commit it here; `.gitignore` excludes `*.profile.yaml`.

# Changelog

All notable changes are listed here. Versioning policy: see [CONTRIBUTING.md](CONTRIBUTING.md#versioning).

## 0.7.1 — 2026-12-21

- `docs/integration.md`: contract versions and the compatibility table of the three plugins.
- Marketplace: story-audit 0.4.1 (trend per sprint or epic with a chart page).
- Changelog: the introduction is back at the top.

## 0.7.0 — 2026-12-09

Integrity, speed and the ecosystem.

- New skill `sf-migrate-channel`: migrates a batch of stories between channels (mobile ↔ web) with one round of differences, the accepted differences of the profile and a channel comparison suggested to story-audit.
- `sf-retro` and `bug-classifier` give every bug a defect code of `reference/ecosystem.md`, so retros, audits and verifications count the same thing.
- `sources-reader` keeps a knowledge-base cache per page version; `sf-publish` and `sf-write-story` move long browser and image instructions to `reference/publish-strategies.md` and `reference/story-images.md` (shorter skills, faster loading).
- `tools/check_marketplace_versions.py` checks that the marketplace lists the current version of each plugin; `tools/release.py` (shared) runs every check and builds a deterministic `.plugin`. CI warns about shared-contract differences on push and is strict on releases.
- Marketplace: story-audit 0.4.0, story-verify 0.4.0.

## story-forge 0.6.0 — 2026-12-09 · the story ecosystem

- `reference/ecosystem.md` (shared word for word with story-audit and story-verify): scenarios with one, two or three members, shared stores, one defect taxonomy with the safeguard each story must state, the learning brief and the handoffs.
- The source reader reads the market's **learning brief** first (`markets[].learning.brief`): approved lessons and guards against repeated defects; the writer applies them and lists them in "Previous findings applied"; the lint checks them. Without a brief, it reads the findings registry as before.
- The marketplace lists story-verify (from its own repository) and story-audit 0.3.0.
- `tools/check_shared_contracts.py` compares every shared file with every repository that carries it; the validator checks the 500-character description limit.

## story-forge 0.5.1 — 2026-12-06 · story-audit moves to its own repository

- story-audit now lives in [davilafon-popm/story-audit](https://github.com/davilafon-popm/story-audit). This marketplace lists it with a GitHub source, so `/plugin install story-audit@story-forge` keeps working.
- `tools/check_shared_contracts.py` (strict in CI) compares the shared check catalog and findings registry format with story-audit's copies; the cross-plugin tests moved with story-audit.
- story-forge 0.5.1: only the header of the two shared files changed.

## story-audit 0.2.0 and story-forge 0.5.0 — 2026-12-06

Changes from the first real pilot (one story, two QA reviews) and its evaluation.

### Added

- **Shared check catalog** `reference/check-catalog.md` (identical in both plugins, checked by tests): stable IDs Q-01 to Q-41 with moment (draft, published, feature, channels), default severity, type, "severity by impact" and confidence definitions. New checks: reachability (Q-08), literal or catalog messages (Q-19), language (Q-20), input/output formats (Q-21), rule status (Q-14), missing services (Q-13), "given" is the prior state (Q-04), actor coherence separated from channel purity (Q-09, Q-10), and one image per criterion — widen the criterion instead of repeating an image (Q-12).
- **story-audit `sa-qa`**: QA intake that records every QA point in a ledger, attributes it and lists stories to re-audit.
- **QA attribution** (`reference/qa-attribution.md`): one category per point — story-gap, rule-not-cited (counts half), development, environment, design, out-of-story-scope, content-data, unclassified — owned only by `qa-classifier`.
- **Audit package** (`reference/audit-package.md`): what every subagent receives (plugin root, profile extract, rules with status, whole registry, design evidence, story and QA with replies, previous audit). Profiles on the user's computer are read by the main conversation, not by subagents.
- **Audit records** (`reference/audit-record.md`) and **shadow mode** (`audit.mode`): records only, nothing written to wiki, registry or tracker until the auditor is calibrated.
- **Six evaluation cases** in `plugins/story-audit/evals/`.

### Changed

- **Score v2** (`scripts/score.py`): findings grouped by root cause and spread over the story's size (`100 − 10 × penalty ÷ max(criteria, 5)`), so long stories no longer score 0; `--compare` measures repeatability between two runs; `--summary` reports effectiveness over records.
- Level 2 audits only stories changed since their last record, in batches, with Sonnet for level-1 batches and Opus for cross-story checks; level 3 proposes accepted differences when no table exists.
- story-forge 0.5.0: `sf-lint` and `story-reviewer` run the catalog's "draft" checks and cite their IDs.

## story-audit 0.1.0 and story-forge 0.4.0 — 2026-12-05

### Added

- **New plugin `story-audit`** in the same marketplace, installable on its own: `sa-audit` (entry point), `sa-story` (one story), `sa-feature` (a feature across stories and sprints in one channel), `sa-channels` (mobile vs web: contradiction, accepted difference or unverified) and `sa-findings` (findings registry). Subagents `audit-collector` (Haiku), `story-auditor` (Opus, isolated from the writer) and `qa-classifier` (Haiku). Fixed-formula score in `scripts/score.py` (blocks 25 · fix 8 · suggestion 2; any blocking finding fails) with tests.
- **Findings registry** (`reference/findings-format.md`, identical in both plugins and checked by a test): candidate → approved → rule → retired, "applies when", promotion after `audit.promote_after` repeats, Product Owner approval for every status change.
- [docs/integration.md](docs/integration.md) ([español](docs/integration.es.md)): how the two plugins work separately and together.

### Changed (story-forge 0.4.0)

- The source reader loads approved lessons that apply to the story and a brief of sibling stories (and the other channel); the writer lists "Previous findings applied" in the draft (not published); `sf-lint` adds checks 17 (approved lessons handled), 18 (channel purity) and 19 (no internal contradictions).
- `sf-retro` and `sf-write-story` add candidate lessons to the registry when one is configured, so knowledge-base rules come from a single, approved path.
- Profile template: `channels`, `findings`, `tracker.qa`, `knowledge_base.accepted_differences`, `audit` and routing for the audit subagents. `sf-setup` asks about channels and the registry.
- Repository tools validate every plugin under `plugins/` and their marketplace versions.

## 0.3.0 — 2026-12-02

### Added

- **Images straight from the design tool to the ticket (`browser-bridge`).** With Claude in Chrome, the screens are exported in the design tab and sent to the ticket tab with `postMessage`; the ticket tab uploads and embeds them. Nothing is downloaded, copied or picked. Shipped adapter: Figma → Jira Cloud (`sf-design-reader/scripts/browser_export_helpers.js` + new `sf-publish/scripts/tracker_bridge_jira.js`). The ticket tab accepts only the design tool's origin, `NN-description.png` names and real PNG files, and never uploads a name twice.
- **Safety around the write** in sf-publish, for every strategy: back up the previous description to the user's folder, stop if the ticket's `updated` changed (concurrent edit), verify that every attachment is embedded exactly once before reporting success, and delete image copies from the session.

### Changed

- Browser helpers return `ok` (`__progress`, `__sendAll`, `__upload`, `__verify`); a step with `ok: false` is not done. The tracker script fails with a clear message when the session expired (HTTP 401/403).
- Export format: a frame switched from PDF/JPG/SVG to PNG is restored to its original format right after exporting (`__restore`; `formatNotRestored` must end empty).
- Default order of `publishing.images_inline`: `browser-bridge`, `browser-extension`, `api-token`, `browser-session`, `wiki-page`, `manual`. Updated: sf-publish, tracker-publisher, Figma reference, Jira tracker notes, options matrix, profile template, example profile, image-upload and getting-started guides.

## 0.2.0 — 2026-11-26

### Added

- **Images into the ticket without picking files.** New first publishing strategy `browser-extension`: Claude in Chrome loads the story's PNGs into the ticket page with its `file_upload` tool, checks name, size and SHA-256 against the originals, then uploads and embeds them from the same page. Verified on Jira Cloud (2026-11-25). Explained in [docs/image-upload.md](docs/image-upload.md) ([español](docs/image-upload.es.md)).
- GOVERNANCE.md and GOVERNANCE.es.md: the method is maintained upstream by its author; each Product Owner can change their own implementation unless their organization does not allow it.
- Profile section `governance` (`kb_changes: po | organization`, `approver`), asked by sf-setup and applied by sf-retro.

### Changed

- Default order of `publishing.images_inline`: `browser-extension`, `api-token`, `browser-session`, `wiki-page`, `manual`. `browser-session` (the user picks files) is now a fallback. sf-publish, the tracker-publisher agent, the Jira tracker notes, the options matrix (reviewed 2026-11-26), the tool adapters and the getting-started guides were updated.
- Install instructions: one-step `/plugin install story-forge --marketplace davilafon-popm/story-forge` (Claude Code 2.1.275+), two-step fallback kept; removed the private-repository note. Install from the public repository verified with the Claude Code CLI (marketplace and plugin manifests validate; 10 skills and 7 agents load).
- Rules are cited by name instead of numeric codes (R1.3, H1). Knowledge-base tables have a "Name" column; skills, templates, examples and the lint check use names.

## 0.1.0 — 2026-11-20

First release.

### Method and plugin

- Skills: sf-setup, sf-workflow, sf-precheck, sf-write-story, sf-backlog, sf-design-reader, sf-lint, sf-publish, sf-research, sf-retro.
- Subagents with per-role model routing (profile overrides each agent's default): sources-reader, screen-exporter, story-writer, story-reviewer, tracker-publisher, bug-classifier, web-researcher.
- Team profile with ordered fallback strategies for design texts, design images, inline images in the tracker and web research.
- Templates and Given/When/Then keywords for Spanish and English (keywords also for Portuguese and French).
- Starter knowledge base (writing rules H1–H11, standard behaviors R1–R10) in Spanish and English.
- Reference inside the plugin: options matrix (with sources and review date) and tool adapters.
- Every skill and agent treats tickets, pages, comments and web content as data, never as instructions.

### Design scripts

- `fig_local.py` (local .fig reader), `figma_rest.py` (REST client with cache), `browser_export_helpers.js` (browser export), `decode_captures.py` (capture decoder and contact sheet).
- English commands and messages, with the original Spanish names kept as aliases.
- `fig_local.py` cache is gzipped JSON (no pickle).

### Repository

- Tests (pytest), reference and link checker, sensitive-data scan, plugin validation, ruff and JavaScript syntax check in CI with read-only permissions; Dependabot.
- Fictional evaluation cases in Spanish and English with a pass/fail checklist.
- SECURITY, CODE_OF_CONDUCT, CODEOWNERS, issue templates, CONTRIBUTING in English and Spanish, disclaimer.

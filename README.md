# story-forge

**Write near-final user stories from requirements and designs — in any language, with any tracker, wiki and design tool.**

[Español](README.es.md) · License: [Apache 2.0](LICENSE) · Status: early release (story-forge 0.7.0 · [story-audit](https://github.com/davilafon-popm/story-audit) 0.4.0 · [story-verify](https://github.com/davilafon-popm/story-verify) 0.4.0)

story-forge is a method for product owners, packaged as a Claude plugin. It turns a ticket, its requirement page and its design into a detailed user story with numbered acceptance criteria, named services, one design image per criterion and your team's standards applied. Then it reviews the story, publishes it into the ticket you name, and learns from each sprint's bugs.

## What's new: the story ecosystem

story-forge is now one of three plugins that work alone and learn together: **story-forge** writes, [story-audit](https://github.com/davilafon-popm/story-audit) reviews the stories, [story-verify](https://github.com/davilafon-popm/story-verify) checks the running app. Install one, two or all three; this marketplace lists all of them. What the auditor and the verifier learn — lessons, and safeguards against defects developers keep repeating — reaches the writer through a small **learning brief** per market, read before every draft, so stories improve from the first version. The shared contract (scenarios, stores, defect taxonomy, brief, handoffs) is [reference/ecosystem.md](plugins/story-forge/reference/ecosystem.md), identical in the three repositories.

## story-audit has its own repository

story-audit now lives in [davilafon-popm/story-audit](https://github.com/davilafon-popm/story-audit). This marketplace still lists it and installs it from there. Both repositories share the check catalog and the findings registry format, and a check in each one keeps the copies identical.

## story-audit 0.1.0 and story-forge 0.4.0

**A second plugin audits stories, and what it finds improves the next ones.** `story-audit` checks one story, a feature split across stories and sprints in one channel, and the same feature in mobile and web; it scores stories with a fixed formula and tells which QA findings came from the stories. Its lessons go to a findings registry that story-forge's writer reads before drafting. Each plugin works alone. Details: [docs/integration.md](docs/integration.md) and the [story-audit repository](https://github.com/davilafon-popm/story-audit).

## What's new in 0.3.0

**Images go straight from the design tool to the ticket.** With Claude in Chrome, story-forge exports each screen in the design tab and sends it to the ticket tab, which uploads and embeds it: nothing is downloaded, copied or picked (shipped adapter: Figma → Jira Cloud). Publishing is also safer: the previous description is backed up, a concurrent edit stops the write, and a story only counts as published when every image is embedded exactly once. Details: [docs/image-upload.md](docs/image-upload.md).

## What's new in 0.2.0

**Design images go into the ticket without picking files.** With Claude in Chrome connected, story-forge loads each story's images into the ticket page by itself, checks them byte by byte and embeds each one under its criterion. Before, the Product Owner often had to select the PNGs in a file picker for every story. Why it happened and how it works: [docs/image-upload.md](docs/image-upload.md). Full list: [CHANGELOG.md](CHANGELOG.md).

## Why

Most of a PO's time on a story is not writing: it is confirming scope, chasing texts in the design, exporting screens, applying the team's unwritten rules and answering the same QA questions every sprint. story-forge makes those steps explicit, repeatable and improvable.

## What a story looks like

Excerpt of the fictional example in [`examples/`](examples/) (English version, Northwind profile: headings and "AC" numbering enabled):

```
AC5. Successful confirmation

Given the user reviewed the summary on "Confirm",
when they tap "Schedule" and the Scheduling registry service confirms the record,
then the system shows "Done!" with the text "Your transfer is scheduled.".

* Without the service's confirmation, the success screen is not shown.

Visual reference: image 04-done.png
```

Each story also comes with a **decisions table** (what was decided and from which source), at most N **blocking questions** with a recommended answer, a **lint** result and suggested **test cases**.

## What it does

| Step | Skill | What you get |
|---|---|---|
| Configure | `sf-setup` | A team profile: tools, markets, languages, fallbacks, model routing |
| Check scope | `sf-precheck` | Proof that ticket, requirement and design describe the same flow |
| Read the design | `sf-design-reader` | Texts, controls, notes and one PNG per screen, with fallbacks for quotas |
| Write | `sf-write-story` | A near-final story, a decisions table and at most N blocking questions |
| Whole flow | `sf-backlog` | An epic and its stories, after one review round |
| Review | `sf-lint` | Findings per criterion with severity and fix |
| Publish | `sf-publish` | The story in the ticket, images under each criterion |
| Research | `sf-research` | External facts with sources (regulation, practices, docs) |
| Migrate | `sf-migrate-channel` | A batch of stories moved between mobile and web, with one round of differences |
| Learn | `sf-retro` | New rules for your knowledge base from the sprint's bugs |
| Orchestrate | `sf-workflow` | All of the above, with subagents and the right model per step |

## Design principles

- **Tool-agnostic.** Skills speak of tracker, wiki and design tool; your profile says which ones (Jira, Azure DevOps, Linear, Confluence, Notion, Figma, Penpot…). See [CONNECTORS.md](plugins/story-forge/CONNECTORS.md).
- **Any language.** Story language, labels and Given/When/Then keywords come from the profile and `templates/i18n.yaml`.
- **Alternatives for every fragile step.** Quotas, permissions and vendor UIs change; each step has ordered fallbacks. See the [options matrix](plugins/story-forge/reference/options-matrix.md).
- **Several markets.** Countries, brands or units keep separate knowledge bases and data.
- **Human in control.** Nothing is written to your tracker or wiki without your explicit request or approval.
- **Learns.** Retros turn bugs and corrections into rules.

## Scope and requirements

- **Agnostic to your tools, not to the AI.** story-forge is a Claude plugin: it relies on Claude skills, subagents (optional) and, for some fallbacks, Claude's app browser or Claude in Chrome. Your tracker, wiki and design tool can be anything with a connector, an API or a manual fallback.
- **Connectors** for your tracker and wiki in your Claude workspace (or the `manual` strategies).
- **Python 3.10+** only if you use the design scripts: `pip install -r requirements.txt`.
- **Maturity.** The method was used in real projects (Jira, Confluence, Figma) before being packaged; story-forge 0.1.0 itself is new. Report what works and what breaks with your tools.

## Install

**Claude Code**

```
/plugin install story-forge --marketplace davilafon-popm/story-forge
```

That single line works on Claude Code 2.1.275 or later. On older versions, use two steps:

```
/plugin marketplace add davilafon-popm/story-forge
/plugin install story-forge@story-forge
```

**Claude (Cowork / desktop)**: zip the folder `plugins/story-forge` (its contents at the zip root), rename it to `story-forge.plugin` and add it as a plugin. Your organization may also distribute it through its plugin catalog.

The plugin needs its whole folder (templates, knowledge base, references): uploading single skills on their own is not supported.

**story-audit** (optional, works alone): `/plugin install story-audit --marketplace davilafon-popm/story-forge`, or `/plugin marketplace add davilafon-popm/story-audit`; for Cowork, download [story-audit](https://github.com/davilafon-popm/story-audit) as a zip renamed `story-audit.plugin`. Then say "audit story ABC-123" or "audit epic ABC-10 in mobile".

Then say "set up story-forge". The `sf-setup` skill asks a few questions and writes your profile. Step-by-step guide: [docs/getting-started.md](docs/getting-started.md).

## Repository map

```
plugins/story-forge/        writing plugin: skills, agents, templates, starter knowledge base, reference
profiles/examples/          fictional team profiles
examples/                   fictional inputs + expected stories (evaluation cases)
docs/                       architecture, getting started, image upload, privacy
tests/ · tools/             automated tests and repository checks
```

## Contributing

Improvements to the method, new languages, tool adapters and starter rules are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) ([español](CONTRIBUTING.es.md)). Never include real company data in examples or rules. Security issues: see [SECURITY.md](SECURITY.md). Who decides what: see [GOVERNANCE.md](GOVERNANCE.md) — each Product Owner can change their own implementation unless their organization does not allow it.

## Disclaimer

story-forge is an independent project. It is not affiliated with, endorsed by or sponsored by Anthropic, Atlassian, Figma, Microsoft, Notion, Linear or any other vendor named here; product names are used only to describe compatibility. Some optional fallbacks automate a vendor's web interface or read an unofficial file format: you are responsible for using them in line with each tool's terms of service and your organization's policies, and they may stop working when the vendor changes its product.

## Author

Method and original skills by **David Dávila**. See [NOTICE](NOTICE).

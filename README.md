# BA PO ProMax

Project name: **BA PO ProMax**. The skill this repo ships is called **bapo** (Business Analyst / Product Owner) — invoked as `bapo init`, `bapo add`, `bapo update`.

A reusable product-contract workspace for collaborative business analysis between a human and AI agents. You describe the product; the agent interviews you like an experienced business analyst, verifies that you both mean the same thing, and records every confirmed decision in a linked specification a fresh agent can pick up without your chat history.

## The five modes

Invoke the skill by name and mode. Any agent that reads the contract's pointer can run it.

| Mode | When to use it | What the agent does |
|---|---|---|
| `bapo init` | New product | Creates the contract from the template; establishes problem, users, outcome and scope before any behavior detail |
| `bapo discover` | Existing product, weak documentation | Inspects implementation, tests and manuals; reconstructs observed behavior; asks you to confirm what was intended |
| `bapo resume` | Fresh agent, contract exists | Reads coverage and open questions; continues exactly where the last discussion stopped |
| `bapo add` | New feature | Establishes the need and value first; then the affected stakeholders, entities, rules and flows |
| `bapo update` | Requirement change | Locates the requirement, asks the reason for the change, supersedes the old decision with its history preserved |

Implementation and testing requests never trigger discovery — the agent reads the approved contract notes and clarifies only what blocks the work.

## How a session works

1. **Prepare** — the agent reads the contract's coverage, open questions and relevant evidence before asking anything. It never asks what is already answered.
2. **Scan** — it checks the current scope against a structured model of need, stakeholders, value, change, solution and context, looking for gaps and contradictions.
3. **Ask** — one decision per turn, with a concrete scenario and, when alternatives are real, labeled choices with a recommendation and its trade-off.
4. **Verify** — consequential decisions get a restatement and a concrete example before anything is recorded. Your silence or a default pick is never approval.
5. **Record** — confirmed knowledge lands in its authoritative note with a stable ID, its source, and links to everything it affects. Superseded decisions keep their history.
6. **Close** — discovery ends when the agreed scope is sufficiently understood: an honest report of what is agreed, what is deferred, and what remains open.

The frameworks behind this method stay invisible. You talk about your product; the agent handles the methodology.

## What is in the box

- `contract-template/` — an Obsidian-ready vault: terms, entities, relationships, states, rules, flows and questions, each note with flat YAML properties and a stable ID, plus Bases tables and a Canvas map.
- `.agents/skills/bapo/` — the discovery skill: a lean workflow plus three reference files carrying the methodology. OpenCode and other `.agents`-compatible hosts discover it automatically; other agents load it by pointer.
- `scripts/new-project.py` — one-command project provisioning, with `--dry-run` and overwrite protection.
- `scripts/validate.py` — structural validator for IDs, YAML properties, wikilinks and Canvas targets. It also fails when a template placeholder survives beside real notes, so leftovers cannot hide in a live contract.
- `tests/` — the provisioning and validator test suite.
- `docs/` — the design record and behavioral test reports.

## Quick start

```bash
python3 scripts/new-project.py /path/to/your-project
```

This creates the project with a `contract/` copy of the template, the skill at the project root, and a pointer in the project's `AGENTS.md`. It refuses to overwrite an existing `contract/` or `.agents/`.

Then tell your agent, inside the new project:

> Read contract/AGENTS.md and follow the BAPO skill at .agents/skills/bapo/SKILL.md. Help me define this product. My idea is: ...

Open `contract/` as an Obsidian vault if you want visual navigation; the files work without Obsidian running.

### Manual setup

1. Copy `contract-template/` into your project as `contract/`. Do not overwrite an existing contract.
2. Copy `.agents/` to your project's root. If one exists, merge only if it does not already contain `skills/bapo/`.
3. Add this pointer to the project's root `AGENTS.md` (the marker is the skill path line, so re-running the flow never duplicates it):

```markdown
For product definition and requirement changes, read contract/AGENTS.md
and follow the project-root skill at .agents/skills/bapo/SKILL.md.
For development or testing, read the relevant approved contract notes;
do not restart full brainstorming.
```

## Validate

Requires Python 3 and Ruby's standard YAML library; no packages.

```bash
python3 contract-template/scripts/validate.py   # on the template
python3 contract/scripts/validate.py            # inside a project
```

The validator checks document structure, never business correctness. Run it after structural edits.

## Working principles

- Start with the problem, the people and the outcome — never with screens.
- Read existing evidence before asking about implemented behavior; observed behavior is not approved behavior.
- Never infer approval from silence, a skipped question, or a default choice.
- Keep reviewed, open, deferred and inapplicable areas visible in the coverage table.
- Documentation approval does not authorize coding, commits, deployment or application tests.

## Updating an existing project

Treat each project's contract as its own specification. Review template improvements before applying them; never overwrite project decisions with fresh examples or wholesale template copies. Term substitution and rule enforcement are deliberate acts, not automatic ones.

## Repository layout

```text
AGENTS.md                     rules for agents working on this repository
.agents/skills/bapo/          the skill (SKILL.md + references/)
contract-template/            the vault template (Home.md, terms/, domain/, rules/,
                              flows/, questions/, views/, scripts/validate.py)
scripts/new-project.py        project provisioning
tests/                        provisioning and validator tests
docs/design/                  design records
docs/eval/                    behavioral test reports
CHANGELOG.md
```

Inside the template, the root `glossary.md`, `domain.md`, `rules.md` and `flows.md` are navigation indexes; the ID notes own their definitions. `glossary.yaml` is a compatibility pointer; `values.yaml` owns confirmed shared values.

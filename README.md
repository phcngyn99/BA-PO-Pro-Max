# BA PO ProMax

A reusable product-contract workspace: an AI agent interviews you like an experienced business analyst, verifies shared understanding before recording anything, and keeps every confirmed decision in a linked specification a fresh agent can resume without your chat history.

The shipped skill is **bapo** — five documentation modes:

| Mode | Use |
|---|---|
| `bapo init` | define a new product |
| `bapo discover` | reconstruct an existing, undocumented product |
| `bapo resume` | continue with a fresh agent |
| `bapo add` | add a feature |
| `bapo update` | change agreed behavior |

## Quick start

```bash
python3 scripts/new-project.py /path/to/your-project
```

Then, inside the new project, tell your agent:

> Read contract/AGENTS.md and follow the BAPO skill at .agents/skills/bapo/SKILL.md. My idea is: ...

No script? Copy `contract-template/` to `contract/` and `.agents/` to the project root, then add the pointer block shown in `CHANGELOG` history to the project's `AGENTS.md`.

## What you get

- `contract-template/` — an Obsidian-ready vault: terms, entities, states, rules, flows, questions; stable IDs; Bases tables; a Canvas map.
- `.agents/skills/bapo/` — the skill: a lean workflow plus three reference files carrying the methodology.
- `scripts/new-project.py` — provisioning with `--dry-run` and overwrite protection.
- `scripts/validate.py` — structural validator: IDs, YAML, wikilinks, Canvas targets; fails when a template placeholder survives beside real notes.
- `tests/`, `docs/design/`, `docs/eval/` — test suite, design records, behavioral test reports.

## The rules that matter

- One decision per turn; recommendations come only after the need is understood.
- Observed behavior is not approved behavior; approval is recorded only after your explicit confirmation.
- Silence, skipped questions, and defaults are never approval.
- Discovery ends when the agreed scope is sufficiently understood — documentation approval never authorizes code.

## Validate

```bash
python3 contract-template/scripts/validate.py
```

Requires Python 3 and Ruby's standard YAML library. Checks structure, never business correctness.

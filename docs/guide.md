# BA PO ProMax

A reusable product-contract workspace: an AI agent interviews you like an experienced business analyst, verifies shared understanding before recording anything, and keeps every confirmed decision in a linked specification a fresh agent can resume without your chat history.

The shipped skill is **bapo** — five documentation modes plus help and sync replies:

| Mode | Use |
|---|---|
| `bapo init` | define a new product |
| `bapo discover` | reconstruct an existing, undocumented product |
| `bapo resume` | continue with a fresh agent |
| `bapo add` | add a feature |
| `bapo update` | change agreed behavior |
| `bapo help` | show the modes and how to start — no discussion, nothing recorded |
| `bapo sync` | re-load the agent's context from the contract — restate, correct, no writes |
| `bapo ask` | ask the contract a question — cited answer from disk, read-only |

## Quick start

```bash
python3 scripts/bapo.py new /path/to/your-project
```

Then, inside the new project, tell your agent:

> Read contract/AGENTS.md and follow the BAPO skill at .agents/skills/bapo/SKILL.md. My idea is: ...

No script? Copy `contract-template/` to `contract/`, `.agents/` to the project root, and add the pointer block to your `AGENTS.md` (shown in the changelog).

## What you get

| Component | Purpose |
|---|---|
| `contract-template/` | Obsidian-ready vault: terms, entities, states, rules, flows, questions — stable IDs, Bases tables, a Canvas map |
| `.agents/skills/bapo/` | The skill: a lean workflow plus three reference files carrying the methodology |
| `scripts/bapo.py` | One entry point: `new` provisions a project (`--dry-run`, overwrite protection); `update` refreshes the skill copy (`--check`, `--force`, customization guard) |
| `scripts/validate.py` | Structural validator: IDs, YAML, wikilinks, Canvas targets; fails when a template placeholder survives beside real notes |
| `tests/` · `docs/` | Test suite, design records, behavioral test reports |

## How a session runs

| Step | What happens |
|---|---|
| Prepare | The agent reads coverage, open questions and evidence before asking — never what is already answered |
| Ask | One decision per turn, with a concrete scenario; choices come with a recommendation and its trade-off |
| Verify | Consequential decisions get a restatement and an example before anything is recorded |
| Record | Confirmed knowledge lands in its authoritative note with a stable ID, source and links |
| Close | An honest report: agreed, deferred, open — and the next topic for a fresh agent |

## The rules that matter

| Rule | Meaning |
|---|---|
| Approval needs a "yes" | Silence, skipped questions and defaults are never approval |
| Observed ≠ approved | How a system works today is evidence, not a decision |
| Scoped completion | Discovery ends when the agreed scope is understood — never claims more |
| Docs ≠ code | Documentation approval never authorizes implementation |

## Validate

```bash
python3 contract-template/scripts/validate.py
```

Requires Python 3 and Ruby's standard YAML library. Checks structure, never business correctness.

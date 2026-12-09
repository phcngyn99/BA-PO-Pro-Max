# BA-PO-Pro-Max

A reusable product-contract workspace for collaborative business analysis with humans and AI agents. Discuss the product, make explicit decisions, and retain a linked specification that a fresh agent can understand without previous chat history.

## What is included

- An Obsidian-ready Markdown vault with flat YAML properties and stable IDs.
- A contract-local skill for guided discovery, concrete examples and recommended A/B/C choices.
- Terms, entities, relationships, states, rules, flows and questions.
- Bases tables for rules/questions and a file-backed Canvas example.
- Agent instructions for authority, direct edits, proposals, approval, superseded decisions and implementation evidence.
- A structural validator for IDs, YAML, wikilinks and Canvas targets.

## Use in a new project

1. Copy contract-template/ from this repository into your project's contract/ folder. Do not overwrite an existing contract.
2. Add this pointer to the project's root AGENTS.md, preserving its other instructions:

```markdown
For product definition and requirement changes, read contract/AGENTS.md
and follow its local skill at skills/product-contract/SKILL.md.
For development or testing, read the relevant approved contract notes;
do not restart full brainstorming.
```

3. Ask your agent:

> Read contract/AGENTS.md and use its local product-contract skill. Help me define this product through business-analysis discussions. My idea is: ...

4. Open contract/ as an Obsidian vault and start at Home.md if you want visual navigation. AI agents can use the files without Obsidian running.

Template ID notes are examples, not approved requirements. Replace or remove illustrative content and repair references as real definitions are added. The agent records each explicit answer, tracks discovery coverage in Home.md, and leaves continuation links for future agents.

## Repository layout

```text
AGENTS.md
contract-template/
  AGENTS.md
  Home.md
  skills/product-contract/SKILL.md
  terms/
  domain/
  rules/
  flows/
  questions/
  views/
  scripts/validate.py
```

Root glossary.md, domain.md, rules.md and flows.md inside the template are navigation indexes. Notes own their definitions. glossary.yaml is a compatibility pointer; values.yaml owns confirmed shared values.

## Validate

Requires Python 3 and Ruby with its standard YAML library; no Python packages required.

```bash
python3 contract-template/scripts/validate.py
```

After copying into a project:

```bash
python3 contract/scripts/validate.py
```

The validator checks document structure, not business correctness or application behavior. Obsidian core Bases and Canvas provide optional views; no Sync, Publish or community plugins are required.

## Working principles

Start with purpose and users. Review scope, terms, data relationships, workflows, rules, recovery and relevant operational constraints. Ask focused questions with concrete examples and recommended choices; selectable widgets depend on the host, so text choices are a supported fallback.

Read existing evidence before asking about implemented behavior. Never infer approval from silence or a default choice. Keep reviewed, open, deferred and inapplicable discovery areas visible. Documentation approval does not automatically authorize coding, commits, deployment or application tests.

## Updating an existing project

Treat each project's contract as its own specification. Review template improvements before applying them; never overwrite project decisions with fresh examples or wholesale template copies. Shared-term substitution and business-rule enforcement are not automatic.

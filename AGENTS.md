# BA PO ProMax

This repository maintains a reusable business-analysis and product-owner discussion workflow. It contains no specific customer product contract. This repository is also BAPO's own product project: `contract/` holds the real decisions for BAPO itself.

- Read README.md, contract-template/AGENTS.md and .agents/skills/bapo/SKILL.md before changing the template.
- For maintenance requests, improve the reusable template; do not start interviewing the user about an invented product.
- For a request to define a new product here, first establish its intended project directory; do not overwrite template examples with project-specific decisions.
- For product definition of BAPO itself (new capabilities, behavior changes, requirement discussions), read contract/AGENTS.md and follow the project-root skill at .agents/skills/bapo/SKILL.md — the same BAPO workflow, applied to this repository.
- The root `contract/` holds real decisions, never template placeholders. Never reconcile it against `contract-template/`, never overwrite its notes with template examples, and do not copy template updates into it automatically; structural template changes are applied deliberately, by hand, when they matter.
- For development or testing of this repository's code, read the relevant approved contract notes; do not restart full brainstorming. Re-read the affected notes from disk in the same turn as your first implementation edit; an earlier read in this session does not ground the work.
- Preserve the distinction between approval and implementation evidence. Keep the skill generic and examples clearly illustrative.
- Keep one authoritative workflow skill inside .agents/skills/bapo/. Do not maintain a second installed copy here.
- Run python3 contract-template/scripts/validate.py after changes. It requires Python 3 and Ruby's standard YAML library. Structural validation does not prove business completeness.
- Do not add user-specific filesystem paths, customer data, runtime state, or secrets. Keep Obsidian configuration portable and avoid community-plugin dependencies.
- Make changes on a feature branch for subsequent development. Commit or push only when authorized.

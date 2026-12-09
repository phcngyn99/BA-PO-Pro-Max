# BA-PO-Pro-Max

This repository maintains a reusable business-analysis and product-owner discussion workflow. It contains no specific customer product contract.

- Read README.md, contract-template/AGENTS.md and contract-template/skills/product-contract/SKILL.md before changing the template.
- For maintenance requests, improve the reusable template; do not start interviewing the user about an invented product.
- For a request to define a new product here, first establish its intended project directory; do not overwrite template examples with project-specific decisions.
- Preserve the distinction between approval and implementation evidence. Keep the skill generic and examples clearly illustrative.
- Keep one authoritative workflow skill inside contract-template/skills/product-contract/. Do not maintain a second installed copy here.
- Run python3 contract-template/scripts/validate.py after changes. It requires Python 3 and Ruby's standard YAML library. Structural validation does not prove business completeness.
- Do not add user-specific filesystem paths, customer data, runtime state, or secrets. Keep Obsidian configuration portable and avoid community-plugin dependencies.
- Make changes on a feature branch for subsequent development. Commit or push only when authorized.

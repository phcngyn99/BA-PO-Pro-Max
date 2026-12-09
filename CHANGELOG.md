# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added

- `scripts/new-project.py` provisioning script with unittest coverage.
- This changelog.
- Structural check in `scripts/validate.py`: an `example: true` template note left beside real notes in the same folder fails validation as an unreplaced example.

### Changed

- The skill is renamed: `product-contract` → `bapo` (Business Analyst / Product Owner). Modes are invoked as `bapo init`, `bapo discover`, `bapo resume`, `bapo add`, `bapo update`. The skill folder is now `.agents/skills/bapo/`; the product contract itself keeps its name and location (`contract/`).

- The BAPO skill (formerly product-contract) runs framework-driven discovery: it prepares before asking (contract, evidence, open questions), adapts each question to the current knowledge gap, verifies shared understanding proportionally before recording approval, and concludes on scoped completion criteria. Reference files (`references/baccm.md`, `references/elicitation.md`, `references/grounding.md`) carry the methodology and load on demand; the workflow stays in `SKILL.md`. Five documentation modes: `init`, `discover`, `resume`, `add`, `update`.

- The skill relocated from the contract vault to the project-root `.agents/skills/bapo/` so agents discover it automatically (OpenCode and other `.agents`-compatible hosts) or load it by pointer.
- README setup reduced to one command with a manual fallback.

### Removed

- `contract-template/skills/` (the skill no longer lives inside the contract vault).

- Delegated decisions (owner says "you decide") are now recorded as `proposed` with source "delegated to agent" and become approved only after the owner confirms the specific choice. Found and fixed during the full-flow behavioral test (`docs/eval/2026-12-09-bapo-full-flow-test.md`).

### Changed

- README restructured; project name set to BA PO ProMax (hyphens dropped): modes table, session flow, honest working principles; repository and agent rules retitled.
- Skill hardened against the findings of the six-agent behavioral campaign (approval timing, challenge precedence, one decision per turn, terminology reconciliation, invisibility in visible thinking text, coverage reconciliation). See docs/eval/.

### Changed

- Skill hardened against the findings of the six-agent + five-agent behavioral campaigns: approval written only after explicit confirmation, frontmatter/body status sync, challenge poses precedence questions, one decision per turn with explicit parking, terminology reconciled before recording, invisibility extended to visible thinking text, coverage rows reconciled with state changes. Reports: docs/eval/.

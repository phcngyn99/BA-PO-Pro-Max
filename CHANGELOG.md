# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added

- `scripts/new-project.py` provisioning script with unittest coverage.
- This changelog.
- Structural check in `scripts/validate.py`: an `example: true` template note left beside real notes in the same folder fails validation as an unreplaced example.

### Changed

- The product-contract skill now runs framework-driven discovery: it prepares before asking (contract, evidence, open questions), adapts each question to the current knowledge gap, verifies shared understanding proportionally before recording approval, and concludes on scoped completion criteria. Reference files (`references/baccm.md`, `references/elicitation.md`, `references/grounding.md`) carry the methodology and load on demand; the workflow stays in `SKILL.md`. Five documentation modes: `init`, `discover`, `resume`, `add`, `update`.

- The product-contract skill relocated from the contract vault to the project-root `.agents/skills/product-contract/` so agents discover it automatically (OpenCode and other `.agents`-compatible hosts) or load it by pointer.
- README setup reduced to one command with a manual fallback.

### Removed

- `contract-template/skills/` (the skill no longer lives inside the contract vault).

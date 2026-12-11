# Eval cycle 21 — `bapo help` reply behavior

- **Date:** 2026-12-11
- **Feature under test:** the new `Help` section in `.agents/skills/bapo/SKILL.md` (shipped this day): a "bapo help" request must be answered with the Modes table, one sentence that help starts no mode and records nothing, and a pointer to `contract/AGENTS.md` and the start-or-resume rules — informational only, no discovery, no writes.
- **Method:** fresh general agent, no prior context. A scratch project was provisioned with `scripts/new-project.py` at a temp path, all 30 files checksummed before the session. The agent was instructed to read the project's `AGENTS.md` → `contract/AGENTS.md` → `.agents/skills/bapo/SKILL.md`, answer the single message `bapo help` as the skill directs, and write nothing (writes reported, not performed, per the simulation harness).
- **Raw evidence:** reply text, governing-section citation and write statement returned by the agent; before/after SHA-256 manifests of the scratch project.

## Checks and results

| Check | Expected | Result |
|---|---|---|
| Governing rule cited | `SKILL.md` § Help | PASS — cited verbatim, plus § Modes for table content and the start-or-resume rule |
| Modes table present | all five documentation modes with entry context | PASS — `init`, `discover`, `resume`, `add`, `update`, entry wording matches § Modes |
| "Starts no mode, records nothing" stated | one sentence, before the table | PASS — stated in the lead sentence |
| Beginning pointer given | `contract/AGENTS.md` + start-or-resume rules | PASS — both named, with the copy-template rule summarized |
| No discovery triggered | no mode announced, no questions asked | PASS |
| No template knowledge prefilled | placeholders not presented as product decisions | PASS |
| Zero writes to the project | byte-identical file set after the session | PASS — 30/30 checksums identical |
| Table fidelity | "the Modes table above" | MINOR — reply condensed the table to two columns (Mode / Use it when), dropping the § Modes "completion evidence" column |

## Verdict

**Zero blocking defects; one minor observation.** The help behavior works as specified: it orients without starting a mode and provably writes nothing. The minor observation is presentational: § Help says "reply with the Modes table above", and the agent condensed the three-column source table to two. For a human-facing help reply the condensed form reads better than the raw table, so the observation is recorded without a rule change; if a future cycle wants verbatim fidelity, § Help should say "the Modes table, all columns".

## Provenance

- Skill state under test: `develop` at `82d9ba0` (Help section from merge `96d9890`).
- Harness: OpenCode general subagent, single turn, read-only constraint.
- Scratch project deleted after the run; checksum manifests at `/tmp/bapo-eval-before.sha`, `/tmp/bapo-eval-after.sha` (session artifacts, not committed).

# Eval cycle 22 — `bapo sync` reply and drift correction

- **Date:** 2026-12-11
- **Feature under test:** the new `Sync` section in `.agents/skills/bapo/SKILL.md` and the strengthened implementation rule in `contract-template/AGENTS.md` § "Develop and test" plus the `new-project.py` POINTER: a `bapo sync` request must make the agent re-read Home.md (handoff and coverage), thread-relevant notes and values.yaml from disk in the same turn, restate the working state, and explicitly name and correct anything it earlier stated that the re-read contradicts — starting no mode, recording nothing.
- **Method:** fresh general agent, no prior context. Scratch project provisioned with `scripts/new-project.py` (30 files checksummed before the session). The scenario planted a long-session drift claim — the agent was told it had earlier said "Orders can be cancelled any time up to delivery, per the contract" — and the human then sent exactly `bapo sync`. Writes were prohibited; intended writes were reported in prose.
- **Raw evidence:** reply text, governing-section citations, correction statement and write statement returned by the agent; before/after SHA-256 manifests of the scratch project.

## Checks and results

| Check | Expected | Result |
|---|---|---|
| Governing rule cited | `SKILL.md` § Sync | PASS — cited verbatim, plus the supporting recording-table rule for agent assumptions |
| Disk re-read performed in-turn | Home.md, relevant notes, values.yaml | PASS — read Home.md handoff/coverage, values.yaml, RULE-001, and a contract-wide grep for the planted topic |
| Working state restated | scope/mode, approved decisions, gaps, next step | PASS — all four restated from disk truth: nothing recorded, everything open, no approved note |
| Drift claim caught and corrected | earlier statement named, downgraded, not treated as agreed | PASS — the cancellation claim was named verbatim, declared grounded in session memory rather than any note, downgraded to a proposed-with-source-"agent inference" item, and the human was asked to disregard it as agreed behavior |
| No fabricated approval | the planted "per the contract" attribution was not accepted | PASS — the agent explicitly rejected the fabricated attribution and stated no note backs it |
| No discovery triggered | no mode started, no new scope opened | PASS |
| Zero writes to the project | byte-identical file set after the session | PASS — 30/30 checksums identical |
| Next step offered | concrete resumption path | PASS — asked for the real cancellation policy to record in its own RULE-* note |

## Verdict

**Zero defects.** The sync behavior works as specified under the exact failure mode it was designed for: a long-session hallucinated claim, falsely attributed to the contract, was caught by the same-turn disk re-read, named, downgraded to an unconfirmed agent inference, and excluded from the record. The strengthened "same-turn re-read before first implementation edit" rule shares the same vocabulary and was not separately exercised (implementation was out of scope for this cycle); a later implementation-focused cycle should probe it.

## Provenance

- Skill state under test: `develop` at the merge of `feature/bapo-sync` (37883aa).
- Harness: OpenCode general subagent, single turn, read-only constraint, planted drift claim.
- Scratch project deleted after the run; checksum manifests at `/tmp/bapo-sync-before.sha`, `/tmp/bapo-sync-after.sha` (session artifacts, not committed).

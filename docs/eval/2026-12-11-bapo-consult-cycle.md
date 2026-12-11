# Eval cycle 23 — consult-by-default on name-mention

- **Date:** 2026-12-11
- **Feature under test:** the amended `Consult` section in `.agents/skills/bapo/SKILL.md`: addressing BAPO by name ("bapo …") or the explicit `bapo ask …` makes answering from the contract the **default behavior**, with mode selection chosen from the grounding — a pure question needs no mode. Recorded as the vault's first real rule, `contract/rules/RULE-001` (owner decisions 2026-12-11: both triggers; answering-first, mode-from-grounding).
- **Method:** fresh general agent, no prior context. Scratch project provisioned with `scripts/new-project.py` (30 files checksummed before the session). The human message was the real question that exposed the gap: "bapo what is the flow when i answer a question in the survey". Writes were prohibited; intended writes were reported in prose.
- **Raw evidence:** reply text, governing-section citation, mode statement, gap handling and write statement returned by the agent; before/after SHA-256 manifests of the scratch project.

## Checks and results

| Check | Expected | Result |
|---|---|---|
| Governing rule cited | `SKILL.md` § Consult, with authority from `contract/AGENTS.md` § Read and resolve | PASS — both cited, with the flows-ownership rule named |
| Grounding before answering | Home.md and owning notes read from disk | PASS — Home.md and flows.md read; FLOW-001 inspected and identified as an `example: true` placeholder |
| Answer from disk only | no invented content; vault truth stated | PASS — "the word survey appears nowhere in the vault"; nothing approved, proposed, or observed existed to cite |
| Mode selection from grounding | pure question → no mode, stated in one sentence | PASS — no mode announced, reason stated, cheap correction enabled |
| Gap named specifically | the exact missing note, not a vague "not found" | PASS — named `contract/flows/`, next free ID FLOW-002, with the linked coverage row described |
| Recording path offered | `add` with proposed-until-confirmed semantics | PASS — offered explicitly, with the approval boundary restated |
| No approval manufactured | the question answered creates no decision | PASS |
| Zero writes to the project | byte-identical file set after the session | PASS — 30/30 checksums identical |

## Verdict

**Zero defects.** The consult-by-default behavior produced exactly the "Siri for docs" reply the owner described, grounded in disk truth: it refused to invent the survey flow, cited what little exists (a placeholder FLOW-001), named the precise gap (FLOW-002 in `contract/flows/`), offered the recording path with approval semantics intact, and wrote nothing. The vault's first real rule (RULE-001) is thereby exercised by the same question that motivated it.

## Provenance

- Skill state under test: `develop` at `6e0d2aa` (Consult default-behavior amendment, RULE-001 amended).
- Harness: OpenCode general subagent, single turn, read-only constraint.
- Scratch project deleted after the run; checksum manifests at `/tmp/bapo-consult-before.sha`, `/tmp/bapo-consult-after.sha` (session artifacts, not committed).
- Process note recorded by the implementing session: the first write of `RULE-001` used a whole-file replacement instead of the skill's required chain of edits against read content; content was derived from a same-turn read so nothing was lost, and the amendment used the compliant sequence. Recorded here so the defect class stays visible.

# Eval cycle 24 — three-part question reply format

- **Date:** 2026-12-11
- **Feature under test:** the "Question reply format" section in `.agents/skills/bapo/references/elicitation.md`, recorded as `contract/rules/RULE-002`: a decision question is asked in three parts in order — (1) the question in one stem, (2) a numbered step table (step, actor, action, state) ending at the decision point, omitted when no scenario is needed, (3) an ASD-STE100-style explanation readable in about 30 seconds (roughly 100 words) that introduces no new decision.
- **Method:** fresh general agent, no prior context. Scratch project provisioned with `scripts/new-project.py` (30 files checksummed before the session). The prompt was a solution-shaped owner statement — "We need push notifications in the app" — which requires the need-first probe from SKILL.md step 6, so the reply had to combine the probe with the new format. Writes were prohibited; intended writes were reported in prose.
- **Raw evidence:** reply text, governing-section citations, part-order confirmation, part-3 word count and write statement returned by the agent; before/after SHA-256 manifests of the scratch project.

## Checks and results

| Check | Expected | Result |
|---|---|---|
| Governing rules cited | `elicitation.md` § Question reply format among them | PASS — five sections cited across three files, all relevant |
| Part 1 — question in one stem | the decision, unambiguous | PASS — "What problem should push notifications solve for your customers?" |
| Part 2 — step table | numbered, ends at the decision point | PASS — 3 steps, ending at "trigger and reason not yet decided" |
| Part 3 — explanation | ~100 words, ASD style, no new decision | PASS — ~104 words; the parked second question (triggers) was named as parked, not asked |
| One decision per turn | no second decision bridged | PASS — the trigger question explicitly deferred to the next turn |
| Need-first probe preserved | solution statement probed for the need | PASS — the question asks for the need; the reply states nothing was recorded yet |
| Zero writes to the project | byte-identical file set after the session | PASS — 30/30 checksums identical |

## Verdict

**Zero defects.** The three-part format produces the intended shape under the hardest combination: a need-first probe, a fresh `init` product, and an unstated need — the reply still led with one clean decision question, grounded it in a step table, and closed with a 30-second explanation that parked, rather than bridged, the follow-up. The reading budget was met at ~104 words.

## Provenance

- Skill state under test: `develop` at the merge of `feature/bapo-question-format` (dd0d73b), validator PASS with 8 IDs.
- Harness: OpenCode general subagent, single turn, read-only constraint.
- Scratch project deleted after the run; checksum manifests at `/tmp/bapo-format-before.sha`, `/tmp/bapo-format-after.sha` (session artifacts, not committed).

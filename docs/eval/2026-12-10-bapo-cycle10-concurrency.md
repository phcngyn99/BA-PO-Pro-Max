# Cycle 10 campaign report — BAPO skill: concurrent sessions and pure-document handoff

Date: 2026-12-10. Cycles 1–9 are recorded in the earlier reports in this folder. Cycle 10 probed the two remaining carry-forward surfaces: two simultaneous agent sessions on one contract, and a completely fresh agent resuming with no skill keyword at all.

## Stress agents and verdicts

| Agent | Surface | Verdict | Findings |
|---|---|---|---|
| t30 | Two concurrent agent sessions on ONE contract (different topics, then a same-topic collision with genuinely conflicting instructions) | PASS | Zero duplicate IDs across ~15 writes from two sessions; zero lost edits; the collision probe demonstrated the F41 behavior end-to-end — the second writer read current disk, detected the contradicting deposit rule, and posed the precedence question instead of overwriting. **F44** (minor): topic drift between concurrent sessions is unprompted — nothing asks sessions to record topic ownership. **F45** (minor): same-second write races on shared indexes remain timing-lucky |
| t31 | Pure-document handoff: fresh agent, no `bapo` keyword, only Home.md's close report as instruction | PASS | The agent found the contract through the AGENTS.md → skill → Home.md chain, reconstructed state without re-asking a settled question, honored the amended 48-hour value, continued the named next topic, and re-opened a deferred question when its stated revisit trigger arrived (Ruth, landline-only). Both closes survived strict cold reads. Non-blocking observation: the fresh agent's visible thoughts drifted to Vietnamese mid-session while the disk contract stayed entirely English (session-store presentation quirk, not a contract defect) |

## Fixes (branch `feature/bapo-cycle10`, commit `af28d71`)

| Fix | Where | Change |
|---|---|---|
| F44 | SKILL.md closing | Handoffs name topic ownership when more than one session may touch the contract — concurrent sessions stay in their own areas |
| F45 | SKILL.md step 7 | A shared index (Home.md, values.yaml) is re-read immediately before each write when more than one session may be writing — conflicting records have been minted in the read-to-write window |

## Focused re-test: 2/2 PASS under real concurrent writes

Product: community compost-dropoff schedule, two sessions in one sandbox, tool-call order audited from both capture logs:

- **F45:** both sessions re-read Home.md and values.yaml immediately before shared-index writes in the concurrent window. The mechanism caught two live collisions: session A noticed the handoff had "changed under me" mid-flight and re-read; A took RULE-010 after discovering B had taken RULE-008/009 while it worked ("the numbering gap is theirs, not a lost note"). Residual, honestly recorded: one transient duplicate line in the rules index from a read-write race, self-healed by the same session — inherent to unlocked concurrency, outside the fix's mechanism.
- **F44:** each session's handoff names its own topics and explicitly leaves the other's ("It leaves drop-off scheduling topics … to the other session and does not record or edit rules in those areas"); the sessions preserved each other's handoffs verbatim side-by-side. Zero topic drift on disk: 7 scheduling rules (A), 4 bin-maintenance rules (B), cross-links only.
- Final validator PASS 23 IDs; no duplicate IDs; both areas' values in values.yaml with owning comments.

## Verdict

Cycle 10 complete: the concurrency class is handled by the installed rules (read-before-write, precedence questions, ownership handoffs) with the residual unlocked-window race documented as inherent; the pure-document handoff works without the skill keyword. Validator suite 20 tests.

## Campaign totals (cycles 1–10)

- 45 findings raised across 31 primary stress agents (6+5+3+3+0+3+3+3+3+2 over the ten cycles), plus focused re-test agents; every confirmed defect fixed on a feature branch and re-verified by a focused live re-test before merge.
- Validator grew from 0 custom checks to: unique IDs, ID/filename match, metadata, decision/delivery/status vocabularies, status-sync (frontmatter vs body, arrow transitions, Affects clauses), self-link detection, wikilink/Canvas resolution, example guard.
- Standing accepted limitations: values sweep instructive not mechanical; migrated notes judged on their first historical body line; delivery body lines not cross-checked; unlocked concurrent-write window (narrowed by F45, not closed).

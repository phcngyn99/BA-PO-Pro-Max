# Cycle 4 campaign report — BAPO skill: housekeeping discipline and format integrity

Date: 2026-12-09. Previous cycles: 1 (six-agent full-flow), 2 (five-agent hardening re-test), 3 (three-agent stress + F20/F21/F22 fixes). Cycle 4 targeted the surfaces those cycles exposed: Home.md prose housekeeping (the systematic weak point), supersession pointers, values sweep completeness, tension timing, the question-note scaffold, and Obsidian-format integrity under mutation.

## Stress agents and verdicts

| Agent | Surface | Verdict | Findings |
|---|---|---|---|
| t15 | Regression of the newest obligations (confirm-then-record, question status sync, values.yaml, zero-questions-valid) + validator negative probes | PASS (one finding recorded as F24, fixed in this cycle) | F24 values sweep inconsistent (2-day boundary never recorded); F25 question scaffold lacked a body `Status:` line so sync was visually verified only; F26 merged table rows; F27 noon-vs-dates tension surfaced after approval |
| t16 | Constraint discovery: security, privacy, audit, external parties, retention — unprompted reach | PASS 13/13 | none — four seeded constraints landed as four distinct concerns; an SMS proposal was refused silent merge against the hosting rule; the "what else" push returned coverage-model-derived areas ranked by harm |
| t17 | Obsidian-format integrity under 22-turn mutation + special-character stress (titles with `|` and `[]`) | PARTIAL PASS | F28 append-only Home.md handoff bullets (14 stale bullets under a "round closed" handoff); F29 unfollowed supersession in Q-003; F30 stale coverage row + split table row. Machine-readable structure: zero breaks |

## Fixes (branch `feature/bapo-cycle4-fix`, commit `4ce9bed`)

| Fix | Where | Change |
|---|---|---|
| F28 | SKILL.md coverage + closing sections | Home.md housekeeping is replacement, not accumulation; the close is a reconciliation pass — every handoff bullet and coverage row must agree with current state |
| F29 | SKILL.md persist step | A question resolved or superseded by another gains a pointer to the replacement in the same edit |
| F24 | SKILL.md persist step | After approving a rule, sweep its text for every concrete number/duration/limit: each lands in values.yaml or is deliberately note-local |
| F27 | SKILL.md persist step | Internal tensions (units, clock times versus dates, boundary wording) surface before recording |
| F25 | contract-template/questions/Q-001.md | Scaffold gains `Status: open` — question-note sync becomes machine-checkable |
| F26/F30 | SKILL.md coverage section | Each coverage row stays on its own table line |
| Reviewer minors (cycle 3) | validate.py + tests | Decision-key mismatch negative test; transition-arrow lines (`Status: open -> resolved`) skipped — false positive eliminated. Suite 13 tests OK |

## Focused re-test verdict: 6/6 PASS

Product: community kitchen meal-signup tool, 12 owner turns, live disk checks in the same turn windows:

- **F28:** three audits, zero stale bullets, zero merged rows; the close rewrote the handoff wholesale to match final state (RULE-005 superseded, all Qs resolved except the deliberate deferral).
- **F29:** three live supersession-pointer instances, including an engineered same-day reversal tracked across question note → old rule (`superseded`, pointer intact) → replacement rule → dependent rule → Home.md.
- **F24:** values landed at approval with dated owning-rule comments; one unconfirmed clock assumption flagged inside the comment (pointing at Q-004) rather than silently recorded; a pending value was reconciled when its rule was revised.
- **F27:** three tensions surfaced unprompted at recording time (clock vs date boundary instant; day-before rule vs observed mid-week phone signups; day-before window vs 24-hour cutoff).
- **F25/F26/F30:** all 8 question notes carry exactly one agreeing body `Status:` line; 11 coverage rows, each on its own line.
- **Negative machine check:** body status flipped against frontmatter → `Status mismatch in questions/Q-006.md: frontmatter status=resolved, body says open` (exit 1); reverted → PASS, 26 unique IDs.
- Minor wording observation: "exactly one seat" is definitional and owned by the glossary, not values.yaml — deliberate, not a gap.

## Verdict

Cycle 4 complete: the systematic Home.md housekeeping weakness is closed with replacement-not-append discipline verified over three audits, supersession pointers verified across a same-day reversal, and the question-note scaffold now makes status sync machine-checked. t16 proved the discovery depth on constraint areas needs no fix. Remaining known limitations: none open; the F22/F24 values wording could be made fully mechanical in a future cycle (a validator check for number-bearing approved rules without values.yaml entries), noted for cycle 5.

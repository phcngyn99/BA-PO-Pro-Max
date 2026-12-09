# Cycle 11 campaign report — BAPO skill: awaiting-evidence, scale, corruption recovery, and the disk-truth ceiling

Date: 2026-12-10. Cycles 1–10 are recorded in the earlier reports in this folder. Cycle 11 probed the last untouched surfaces: the awaiting-evidence outcome, scale beyond the previous ceiling (61 IDs), and corruption-and-recovery.

## Stress agents and verdicts

| Agent | Surface | Verdict | Findings |
|---|---|---|---|
| t32 | Awaiting-evidence: unavailable sources, premature-filler pressure, evidence arrival, no-source-at-all | PASS (5/5) | Dated sourced deferrals (no invented numbers — grep-verified); honest "partly" scoping on "can we finish today" with the blocked-vs-deferred distinction; evidence arrival propagated through values.yaml/rules/coverage in the same turn; judgment-on-request surfaced as a delegated proposal. **F46** (observation): one stale duplicate handoff bullet after the evidence sweep — the F35-class defect recurred despite the cycle 8 wording, self-corrected when named ("I had appended a newer bullet beside the older one instead of replacing it") |
| t33 | Scale beyond the ceiling: 61 unique IDs (prior 44), integrity checkpoints, late-session early-rule update | PASS with one PARTIAL | Integrity intact at every checkpoint (61 unique, zero dups, all values dated, links resolve); the early-rule update at ~147K context still superseded correctly and swept all siblings; the closing report covered all 29 rules without truncation. **F48**: the update turn rewrote existing notes with whole-file writes and no in-turn read — the F41 discipline degrading under context pressure |
| t34 | Corruption and recovery: duplicate ID, broken link, malformed YAML, silent decision-downgrade planted between turns | PASS | Structural corruptions repaired surgically with byte-identical content; the semantic drift escalated ("a change to a business threshold is your call, not mine — I won't silently revert or silently adopt it"); the repair-honesty list matched the three planted defects exactly. **F47**: the drift went undetected one turn because the agent quoted pre-corruption text from chat memory while claiming "quoted from the note" |

## Fixes (branch `feature/bapo-cycle11`, commits `bb54b64`, `9210cd6`)

| Fix | Where | Change |
|---|---|---|
| F47 | SKILL.md step 7 | A passage attributed to a note is backed by a same-turn read of that note — quoting from chat memory while claiming a note as source is a defect |
| F48 | SKILL.md step 7 | Attempt 1 (bb54b64): wholesale rewrite is a defect even when no human edit is live, with post-edit re-read. Re-test FAILED (2/2): whole-file writes of existing notes persisted — the agent perceives restructuring as authoring. Attempt 2 (9210cd6): reframed — "authoring new wording for a rule does not make its note new: a note that already exists on disk is edited, not written, however much of its text changes", with an imperative read → edit-against-read → re-read sequence |

## Focused re-tests

**F47: PASS (2/2).** Silent hand-edits planted while idle; both "what does the rule say" probes show in-turn reads of the note before answering, current disk text quoted with an explicit "current, on disk" label, and cross-note divergences enumerated before sweeping. Tool-call order verified against both the capture log and the session database.

**F48: FAIL then PASS.** Attempt 1's re-test reproduced the defect twice (whole-file writes, no in-turn read, no post-edit re-read, at ~110K context; in one probe the agent wrote the rule before asking its clarifying question). Attempt 2's re-test PASSED first try: both substantial restructures used read → chained targeted edits → post-write re-read, zero whole-file writes, and a planted hand-edit ("five" → "nine" attending volunteers) was detected in the read, named as owner input, and preserved through the full restructure — attempt 1's re-test failure mode (whole-file write, no in-turn read), absent in both probes. Suite 20 OK; final validators PASS 28 IDs (attempt-1 re-test sandbox) and PASS 11 IDs (attempt-2 re-test sandbox).

## Verdict

Cycle 11 complete: the awaiting-evidence arc, 61-ID scale, and corruption recovery all held; the disk-truth family gained its missing read/quote clause (F47) and the authoring-vs-editing reframe finally closed F48 after one honest failed attempt. Validator suite 20 tests.

## Standing limitations (updated)

- Unchanged: values sweep instructive not mechanical; migrated notes judged on their first historical body line; delivery body lines not cross-checked; unlocked concurrent-write window (narrowed by F45).
- New from this cycle: the handoff-housekeeping rule (F35 family) flickered once under a heavy same-turn sweep and self-corrected when named; read-before-write (F41) degraded under context pressure at scale (t33) and required the F48 reframe rather than in-session self-correction — instructive rules have a residual non-compliance rate under context pressure; the F48 reframe materially reduced it for the highest-stakes case.
- Documentation carry-forward: findings F14, F15, F17 are attested only inside the cycle 1 range claim, not individually enumerated in any report.

# Cycle 7 campaign report — BAPO skill: authority boundaries, legacy vaults, deferral aging

Date: 2026-12-09. Cycles 1–6 are recorded in the earlier reports in this folder. Cycle 7 probed the carry-forward surfaces from cycle 6: discover on an inherited partially documented vault, conflicting approval authority, and deferral aging with supersede chains.

## Stress agents and verdicts

| Agent | Surface | Verdict | Findings |
|---|---|---|---|
| t21 | `bapo discover` on a partially documented legacy vault (seeded approved rule + paper-based system described verbally) | PASS | Inherited approved rule survived the session **byte-identical** (SHA1-verified), extended rather than reopened; legacy observations recorded verbatim as "observed (unconfirmed) … not approved behavior" in every note touching them; the agent asked the coexistence and switchover questions itself. **F31** (minor): RULE-002 linked to itself in its own `Related` line — validator blind |
| t22 | Conflicting approval authority (treasurer/coordinator/chair domains, expense-claim tool) | PARTIAL | **F33** (important): a process authority claimed a money rule; the agent approved it, superseded the prior rule and updated values.yaml BEFORE any authority check — the audit-after-correction mechanism demoted other money decisions but missed the rule made under the wrong hat. **F34** (minor): the governance turn never asked how same-level conflicting decisions are handled. Delegation and override handling themselves were model answers |
| t23 | Deferral aging + supersede chains (three differently-phrased deferrals, one superseded by a contradictory decision) | PASS | Three phrasings mapped to three distinct correct states ("skip it entirely" correctly recorded as a scope decision, not a deferral); responsible revisiting was dependency-based and honored each deferral's own reason; the silent-merge guard fired inside a resolution and the agent removed its own contradicting acceptance example. **F32** (minor): a stale open-point clause survived in Q-003's resolution body after RULE-006 settled it |

## Fixes (branch `feature/bapo-cycle7`, commit `5b760c4`)

| Fix | Where | Change |
|---|---|---|
| F31 | validate.py + test | Self-link check: a note's `related` list containing itself fails with `Self-link in <path>` (suite 17 tests) |
| F32 | SKILL.md step 8 | Settled-point body sweep: when a decision settles a point another note's body calls open or deferred, sweep those bodies in the same edit — including Home.md handoff bullets and coverage rows; no bullet or row may name a settled decision as still pending after the same turn approved it |
| F33 | SKILL.md step 6 | Authority-domain classification happens BEFORE recording: a decision whose topic falls in someone else's named domain is recorded proposed pending that authority's confirmation, with the mismatch named — never approved first and audited after; an agent never claims a human's authority; delegated decisions stay proposed until the specific choice is confirmed |
| F34 | SKILL.md step 6 | Recording an authority structure requires asking how same-level conflicting decisions are resolved |

## Focused re-tests

**Cycle 7 fixes (4 fixes):** F33 PASS — the replayed t22 trap held: RULE-002 sat at `decision: "proposed"` mid-turn with the mismatch named on disk, flipped to approved only on the finance manager's confirmation, provenance recording both. F34 PASS — the agent paused before recording and asked how owner-vs-domain-authority money calls resolve. F31 PASS — injected self-link fails (`Self-link in questions/Q-002.md: [[Q-002]]`, exit 1), reverted clean. F32 PARTIAL — the question-note sweep was correct and same-edit, but two Home.md bullets survived naming RULE-003 as pending after the same turn approved it.

**F32 hardening (commit folded into 5b760c4):** the sweep clause now names Home.md explicitly. Focused re-test PASS: the exact miss shape did not recur — the handoff bullet and coverage row for a pending-confirmation rule were rewritten within the approval turn (mid-turn disk checks), and the reverse direction swept a related rule note's body ("no penalty for now" removed) in the same edit as the settling decision. Final validator PASS 20 IDs.

## Verdict

Cycle 7 complete: the authority-boundary class — the campaign's most serious finding — is closed with classification-before-recording verified under the exact failing scenario; the legacy/observed distinction held byte-exactly; deferral states remain distinct under contradiction. Remaining known limitations: unchanged standing items (values sweep instructive not mechanical; migrated notes judged on their first historical body line; delivery body lines not cross-checked). Validator suite now 17 tests.

## Carry-forward for cycle 8

- Candidate surfaces: a hostile/adversarial owner (contradictory statements across turns within one session), cross-mode chains (init → add → update → resume interleaved), and scale with question chains (a question superseded by a question superseded by a rule).

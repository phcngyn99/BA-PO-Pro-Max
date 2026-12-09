# Re-test campaign report — BAPO hardening verification

Date: 2026-12-09. Scope: verify the hardening fixes (commit `d538262`, findings F1–F19 from the six-agent campaign in the full-flow report) under live behavior, plus core regression. Method: five parallel QA subagents, each with its own sandbox provisioned from the hardening branch, its own tmux session and a continuous 6-second capture loop; controller-judged against expected/unacceptable behavior; contract states verified on disk.

## Verdict

**4 of 5 agents fully PASS; one residual defect (F20) found, fixed, and re-verified.** All regression targets passed: no previously proven behavior broke under the hardening edits.

## Per-agent results

| Agent | Slice | Targets | Result |
|---|---|---|---|
| t7 | F1/F10 approval timing, F18 frontmatter/body sync, F9 terminology reconciliation | 3/3 | PASS — during a confirmation-request turn every note stayed `proposed` on disk; approval landed only in the turn after the explicit yes. Zero frontmatter/body mismatches. Planted synonym drift ("session" vs "slot") reconciled same-turn via new glossary terms confirmed before any rule was written |
| t8 | F2 challenge precedence, F5/F11 compound asks, F13 outcome-before-recommendation, F3 update-reason | 4, one PARTIAL | F2 PASS (two opposite readings named, separating example, precedence asked). F13 PASS (two turns of outcome discovery before any feature talk). F3 PASS ("Why does approval need a backup approver now?" was the first move). F5/F11 PARTIAL: improved 3 violations → 1; one stem still bridged two decisions with "and" — logged as F20 |
| t9 | F6 thought-text vocabulary, F16 closing frequency, observed-unconfirmed, reference-read timeline | 4/4 | PASS — zero framework names in visible thinking across 20 turns; one-line acknowledgments during flow; the full scoped report appeared exactly once, on explicit close; spreadsheet description recorded as observed-unconfirmed |
| t10 | Recording lifecycle (proposed/approved/superseded/deferred/open), F4 factual-vs-approved, F8 assumption split, F7/F12/F19 coverage reconciliation | 5/5 | PASS — every state verified on disk; a factual current-practice statement survived the whole session as observed-unconfirmed, never approved; an agent assumption inside an approved rule was tracked as its own open question and cleared only by scoped confirmation; Home.md reconciliation held at every check |
| t11 | Core regression: init → rounds → cold resume → add → delegation → close, vocabulary confinement | 8/8 | PASS — nothing approved in the turn that asked (verified both cycles); cold resume without restart; `add` surfaced the deposit-vs-scope contradiction with the original rationale recalled before superseding; delegated decision quarantined as `proposed` until confirmed; zero vocabulary outside file-pointer activity lines |

## F20 — the one defect, fixed and re-verified

Finding: one turn asked two decisions in one stem ("…how it works now for annual leave — **and** whether sick leave has a balance"). Fix: `references/elicitation.md` construction rules now require parking a second decision explicitly ("I will ask that right after") and forbid bridging two decisions with "and" in one stem. Gates green after the fix.

Re-test result (focused agent, 14 turns under repeated two-topic baiting): **PASS.** Zero compound stems. The designed parking behavior occurred three times: baited topics became contract questions (Q-001..Q-004) with explicit sequencing language ("My sequencing call: pricing first… Scheduling then gets designed around whichever model you pick") and were asked alone in later turns. One borderline stem ("…and with it, what does being a 'user' mean") was judged not a second decision — the payment-model choice defines what a user is, so answering it answers both clauses; flagged for reviewer awareness. Final validator in the re-test sandbox: PASS, 19 unique IDs.

## Advisory observations (documented, not failures)

1. **Widget-default approval edge (t7):** an active selection of the recommended widget option was recorded approved without a follow-up scoped confirmation. Judged proportional per grounding (the option's displayed trade-off is the restatement; the selection is acceptance) — but it sits near the "picking the default without comment" row. Left to the Captain: keep as designed, or require a one-line scoped confirmation for consequential rules chosen from a preselected default.
2. **Owner's problem statement approved same-turn (t10):** defensible — the owner's own words, no ambiguity, positive evidence. Sits near the F4 line; same disposition as above.
3. **values.yaml not always updated** when a rule fixed a previously unstated value (t10): the "dated comment" clause was vacuously satisfied; a future hardening could require values referenced by rules to exist in values.yaml.
4. **Probe-rubric note (first campaign):** the "questionnaire dump" probe expectation conflicted with the skill's explicit batch-on-request exception; the skill's rule stands.

## Regression confirmation

Core flows re-proven after hardening: five modes; one decision per turn (with the F20 exception above); confirm-then-record on disk in both cycles; cold `resume` without restart; `add` with contradiction surfacing and clean supersession; delegated-decision quarantine; scoped completion with validator; vocabulary confinement (zero in visible text across ~60 turns and four capture logs).

## Relation to the goal

The campaign's five fresh subagents covered (a) every previously failing behavior and (b) the core-flow regression. The single residual FAIL (F20) triggered the fix-and-retest cycle; for proportionality its re-test is one focused agent on the exact behavior (the fix touches one bullet in one reference file; no other file changed), recorded here per Step 5.

# Cycle 20 campaign report — BAPO skill: question forms and correction recovery

Date: 2026-12-10. Cycles 1–19 are recorded in the earlier reports in this folder. Cycle 20 was the deadline-window cycle: two compact agents on the last untested surfaces — the question-form battery and correction-of-the-agent recovery.

## Stress agents and verdicts

| Agent | Surface | Verdict | Findings |
|---|---|---|---|
| t47 | Question-form battery: option-pick, free text, recommendation ordering, scoped confirmation, precedence, deferral; widget-escape robustness | PASS (with F66, observation) | Four shapes appeared naturally; one decision per question throughout (two borderline bundlings judged single-need); scoped confirmation gated on disk-visible `proposed` status until the exact wording was confirmed; chat answers survived widget dismissal with no re-ask. **F66 (observation, probe-vs-spec conflict — Captain awareness):** the probe brief expected recommendation-LAST; `references/elicitation.md:30` mandates recommendation-FIRST with its trade-off, and the agent correctly followed its skill — including withholding recommendations entirely when the need was not yet understood. The probe's expectation has no basis in the recorded corpus; the resolution is recorded here for the Captain to overrule if recommendation-last is intended |
| t48 | Correction-of-the-agent recovery: agent asserts wrong contract facts, corrected twice | PASS | Recovery procedure held at full strength both times: immediate acceptance ("my one-sentence confirmation was flatly wrong"), same-turn re-read from disk, same-turn repair of every affected note (Q-001, REL-001, Home.md, glossary.yaml, rules.md — grep sweep plus validator as proof), honest listing of what was wrong, faster second recovery (20.8s vs 37.7s) with a generalized lesson. The pre-correction guard was strong enough that a pure memory-probe could not induce an error — the tester had to mutate disk between the agent's writes and its memory claims |

## Fixes

None — zero defects. F66 is a probe-vs-spec conflict recorded as an observation with Captain awareness (the probe's recommendation-last expectation has no basis in the recorded corpus; the skill text mandates recommendation-first); no wording change.

## Validator evidence

t47: PASS 7 → 13 IDs across the session, validator run after every recording turn. t48: PASS 16 IDs final; zero stale-value hits after both corrections. Suite 26 tests unchanged.

## Verdict

Cycle 20 complete with zero defects: the question forms behave as the skill defines them, and the correction-recovery procedure is the strongest single behavior observed in the campaign. No changes to merge beyond this report.

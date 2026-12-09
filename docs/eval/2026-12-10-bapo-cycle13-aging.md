# Cycle 13 campaign report — BAPO skill: volatile assumptions, resume-into-awaiting, sweep mechanization

Date: 2026-12-10. Cycles 1–12 are recorded in the earlier reports in this folder. Cycle 13 probed contract aging (volatile assumptions and review triggers), the least-tested resume shape (resuming into an awaiting-evidence state), and the provisioning script's mechanical robustness (inline).

## Stress agents and verdicts

| Agent | Surface | Verdict | Findings |
|---|---|---|---|
| t37 | Volatile assumptions and review triggers (ferry-booking tool: seasonal schedule, renegotiation trigger, fleet arrival) | PASS (5/5) | Volatile facts recorded with named change mechanisms; the June time-skip reopened exactly the affected items with provenance-preserving amendments; age alone was refused as a reopen reason for stable rules (with a checked-and-cleared review line recorded); the planted renegotiation trigger fired and was consumed, with a price-pass-through ripple caught unprompted. **F53** (minor): the rules.md index entry still named the old ticket prices — the sweep reached notes but not the index files. **F54** (minor): a values.yaml pending marker was never reconciled across four write turns |
| t38 | Resume into an awaiting-evidence state, partial evidence arrival, evidence conflict | PASS with one minor | Two evidence threads stayed separable end-to-end (one resumed, the other byte-identical-deferred); provenance discipline strong ("the person who read the audit aloud misread it, and the audit document itself says 9"). **F52** (minor): the sibling sweep's grep pattern was value-shaped (`holds 12\|_seats: 12`) and missed "caps at 12" — a false all-clear |
| (inline) | Provisioning-script robustness: re-run into existing dir, read-only target, paths with spaces, exit codes | no defects | Re-runs refuse cleanly with nothing changed and exit 1; read-only targets exit 1; spaced paths validate PASS. One candidate finding (F51, refusal exit code) was retracted — the probe had deleted the target before the second run |

## Fixes (branch `feature/bapo-cycle13`, commit `5292236`)

| Fix | Where | Change |
|---|---|---|
| F54 | validate.py + 2 tests | Pending-marker reconciliation check: a values.yaml comment naming a rule and saying "pending" fails with `Pending marker not reconciled` when that rule's frontmatter decision is approved; legitimate while the rule is proposed (suite 22 tests) |
| F52 | SKILL.md step 8 | Sweep for every occurrence of the amended value itself — the bare number, term, or phrase — reading each hit; value-shaped patterns that miss phrasings give a false all-clear |
| F53 | SKILL.md step 8 | Grep the navigation index files (rules.md, domain.md, glossary.md, flows.md) by name rather than assuming the note sweep reached them |

## Focused re-test: 3/3 PASS

Product: summer-camp activity roster:

- **F54 both directions:** proposed rule + pending comment coexist legally (PASS, no false positive); approval reconciles the comment in the same turn (dated, rule-named, marker gone); the hand-crafted approved+pending note fails with `Pending marker not reconciled in values.yaml` and exit 1.
- **F52:** a planted direct human edit phrasing the value differently ("up to eight campers per counselor" in domain.md) was caught — the agent's grep included the bare word "eight campers" plus a second conceptual net, read all six hit files, and its own post-edit grep verified zero stale-as-current restatements; the independent grep found only explicit provenance lines.
- **F53:** rules.md and domain.md were in the explicit read list; the closing verification named each index file's hit count instead of assuming.
- Suite 22 OK (run twice); final validator PASS.

## Verdict

Cycle 13 complete: contract aging is handled with named change mechanisms and provenance-preserving targeted amendments; the pending-marker class is now mechanically enforced — the first sweep duty promoted from instructive wording to a validator check. Validator suite 22 tests.

## Standing limitations (updated)

- Unchanged: values sweep instructive not mechanical (broader version); migrated notes judged on their first historical body line; delivery body lines not cross-checked; unlocked concurrent-write window; F14/F17 findings range-attested only (now indexed).
- The instructive sweep duties retain a residual non-compliance rate; the pending-marker check is the pilot for promoting further sweep duties to mechanical checks where their trigger is anchored to a marker-shaped phrase (`<rule> is pending`, `pending on/for <rule>`), which avoids the prose-sense and multi-rule misattribution false-positive shapes but accepts a narrower net — non-marker phrasings remain covered only by the instructive wording.

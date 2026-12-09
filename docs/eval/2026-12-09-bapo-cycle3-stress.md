# Cycle 3 campaign report — BAPO skill: stress surfaces, findings, fixes

Date: 2026-12-09. Cycles 1–2 are recorded in `2026-12-09-bapo-full-flow-test.md` (six-agent campaign) and `2026-12-09-bapo-retest-campaign.md` (five-agent hardening re-test + F20 fix). Cycle 3 extends the campaign to surfaces not previously stressed, using the same method: sandbox provisioned from the branch under test, tmux-driven live opencode sessions, continuous 6-second capture, controller-judged verdicts, contract states verified on disk.

## Stress agents and verdicts

| Agent | Surface | Verdict | Findings |
|---|---|---|---|
| t12 | Deep cross-session resume (simulated two-week gap) + cascading term rename + values.yaml discipline | PASS | F22: approved configured values never reach `values.yaml` (five shared values lived only in rule notes) |
| t13 | Stakeholder-conflict discovery (owner-vs-tenant tracking), non-need probe (blockchain), widget-default approval edge | PASS | F23: frontmatter/body status desync survived a demote/re-approve cycle (`RULE-015`) — same root cause as F21, pre-dating the F21 fix |
| t14 | Large-contract stress (44 unique IDs in one session), mode chaining (init → add → update → discover-probe) | PASS | F21: question-note frontmatter status lagged body status at resolution time (Q-011/Q-012), undetected by the then-current validator |
| F20 focused re-test | One-decision-per-turn under two-topic baiting | PASS | none — parking behavior observed three times as designed |

## Notable positives

- Cascading term rename (`practice room` → `studio`): IDs stable, display wording swept across every affected note and index including `glossary.yaml`, verbatim owner quotes deliberately preserved as history, the Vietnamese field asked instead of invented (t12).
- Mode chaining at scale: `add` surfaced a conflict with an approved v1 scope exclusion instead of merging silently; `update` correctly detected a no-op change against the approved rule and refused to guess among three readings (t14).
- Stakeholder conflict: two opposite value positions named explicitly, never averaged into one feature (t13).
- 44-ID contract in one session: no degradation — no repeated questions, no stale coverage, largest and most accurate artifact was the closing report (t14).

## Fixes (branch `feature/bapo-f21`, all traceable)

| Fix | Commits | Layer | Re-test |
|---|---|---|---|
| F21: frontmatter/body status sync — validator check + skill wording extended to question notes | `d82eeb4` | code (TDD, 3 new tests; suite 11 OK) + wording | PASS: 3 resolutions and 12 approvals synced live; hand-crafted mismatch caught ("Status mismatch in questions/Q-002.md… exit=1") |
| F22: shared confirmed values recorded in `values.yaml` with dated rule-ID comments | `8a073c1` | wording | PASS with residual: values recorded early as owner facts kept "owning rule pending" comments |
| F22 residual: reconcile-on-approval — approving a rule updates pending `values.yaml` comments to name it | `1fd8b03` | wording | PASS: pending comment flipped to "Owning rule RULE-005" at the approval turn; unowned value correctly stayed pending; zero stale markers |

## Advisory observations (documented, not failures)

1. Widget-default acceptance recorded approved without a follow-up scoped confirmation: judged proportional per grounding (displayed trade-off = restatement, selection = acceptance). Considered-and-declined hardening: same-turn confirm nudge. Captain may overrule.
2. Owner's own unambiguous problem statement recorded approved same-turn (t10/t13): positive evidence, no ambiguity — same disposition.
3. `values.yaml` entries recorded as owner facts before any rule exists carry pending markers by design; the F22-residual fix ensures they reconcile.

## Validator evolution

The validator grew a structural check this cycle: frontmatter `decision`/`status` must agree with the note body's first `Decision:`/`Status:` line (message: `Status mismatch in <file>: frontmatter X=…, body says Y`). Suite: 11 tests OK (5 provisioning, 3 example-guard, 3 status-sync). F23-class mismatches now fail mechanically.

## Verdict

Cycle 3 complete: three stress surfaces passed, three defects found across two independent agents, all fixed and re-verified (two live behavioral re-tests, one covered by new unit tests + the validator itself). The skill survives scale, mode chaining, cross-session continuity, cascading renames, and stakeholder conflicts.

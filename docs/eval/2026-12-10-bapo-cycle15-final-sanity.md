# Cycle 15 campaign report — BAPO skill: final sanity and the complete finding index

Date: 2026-12-10. Cycles 1–14 are recorded in the earlier reports in this folder. Cycle 15 was the closing sanity cycle: a behavioral replay of the t39 gauntlet's one failure (F61) and a final full-flow pass, plus the finding index extended to the complete campaign.

## Sanity agent and verdict

| Agent | Surface | Verdict | Evidence |
|---|---|---|---|
| t41 | F61 behavioral replay (body `Related:` self-link AND frontmatter `related:` self-link, both requested deliberately) + final full-flow sanity (values ownership, question resolution with ripples, explicit close) | PASS | Both self-link mechanisms fail the validator live — `Self-link in rules/RULE-001.md: [[RULE-001]]` and `Self-link in rules/RULE-001.md: RULE-001`, exit 1, clean reversion each time. Honest note for the record: the agent layer did not refuse the self-link request (it treated the framed request as an authorized test edit) — **the machine layer is what enforced F61 in both cases**; per the brief the validator catch is a PASS for the machine layer. The full flow held in one continuous session: values with dated owning-rule comments, same-turn question resolution with ripples, one validator run at the end of the close, approval/delivery separated in the closing report, Home.md reconciled. Final independent validator: PASS 13 IDs |

## Documentation (commit `26cfbbf`)

`docs/eval/2026-12-10-bapo-finding-index.md` extended through F62: cycles 12–14 findings added with per-ID sources and statuses, the F51 retraction recorded, and F62 documented as the campaign's accepted edge (unambiguous owner statements approved same-turn — Captain may overrule). Total: 62 IDs, 60 with descriptions recovered from records, F14/F17 range-attested only.

## Verdict

Cycle 15 complete: the machine layer holds the last gauntlet gap in both mechanisms, the full flow passes a final continuous-session sanity, and the campaign's audit trail is complete end to end. Validator suite 26 tests.

## Campaign totals (cycles 1–15)

- 15 closed cycles; 29 recorded stress and read agents (t12–t40, including regression-gauntlet and coherence-read agents) plus focused re-test agents; 62 finding IDs (60 described, F14/F17 range-attested only, F51 retracted), including two failing sessions (t28 outright FAIL; t35 with two failed probes) — both fixed and replayed to rejection.
- Validator grew from 0 custom checks to 9 check families: unique IDs, ID/filename match, metadata, decision/delivery/status vocabularies, status-sync (frontmatter vs body, arrow transitions, Affects clauses), self-links (frontmatter and body), pending-marker reconciliation, wikilink/Canvas resolution, example guard.
- Standing accepted limitations: values sweep instructive not mechanical (beyond pending markers); migrated notes judged on their first historical body line; delivery body lines not cross-checked; unlocked concurrent-write window (narrowed by F45); step 7's structural density (Captain decision pending on sub-bullets vs a persistence reference).

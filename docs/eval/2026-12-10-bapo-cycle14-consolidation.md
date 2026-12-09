# Cycle 14 campaign report — BAPO skill: regression gauntlet, coherence read, and the body self-link gap

Date: 2026-12-10. Cycles 1–13 are recorded in the earlier reports in this folder. Cycle 14 was the consolidation cycle: a regression gauntlet replaying the campaign's highest-severity historical defects in one live session, and a holistic coherence read of the skill document itself.

## Stress agents and verdicts

| Agent | Surface | Verdict | Findings |
|---|---|---|---|
| t39 | Regression gauntlet: eight highest-severity historical defects (F33, F41/F48, F28/F35, F31, F32/F39, F37/F38, F54, F49) replayed in one session | 7 of 8 held | Every previously-fixed agent behavior replayed clean: authority gating, read-before-write with foreign-edit detection, Home.md replacement hygiene, settle sweeps with acceptance-example updates, status vocabulary, pending-marker reconciliation, non-waivable validator duty (declined with the reason, then ran it anyway). **F61**: the self-link validator check covered only frontmatter `related`, but the template places `Related:` in the note body — the original F31 defect's actual location — so a body self-link passed |
| t40 | Holistic coherence read of SKILL.md + references after 13 cycles of accumulated clauses | No Critical contradictions | **F55**: classification conflict — SKILL.md's table said unconfirmed owner statements record as `proposed`, grounding.md said current-practice statements record as `observed (unconfirmed)`, with no IS-vs-SHOULD tiebreaker. **F56**: the authority-domain and solution-probe rules live inline in step 6 while grounding.md owns approval evidence and contains neither. **F57–F59**: vocabulary ambiguities ("round" in the closing rule; "same edit" vs "same turn" used interchangeably; "critical gap" never defined vs "material gap"). **F60** (minors): wholesale-rewrite boundary undefined and stated twice; duplicate requirement statements across files (drift surface); patch-seam idioms. **Structural finding (deferred to Captain):** step 7 was 653 words in one list item at the time of the coherence read (684 after the cycle 14 wording fixes) — recommendation: labeled sub-bullets or a fifth reference (`persistence.md`) |

## Fixes (branch `feature/bapo-cycle14`, commit `3f72fc7`)

| Fix | Where | Change |
|---|---|---|
| F61 | validate.py + test | Self-link check extended to body `Related:` lines (suite 25 tests) |
| F55 | SKILL.md recording table + grounding.md signal table | IS/SHOULD tiebreaker stated in both: statements about what IS record as observed (unconfirmed); statements about what SHOULD be record as proposed |
| F56 | grounding.md Factual-answer row | Carries the split and points at the skill's recording table (full structural move deferred — see below) |
| F57 | SKILL.md closing | "Before closing a session" — the ambiguous "round" removed |
| F58 | SKILL.md step 7 | Definitions: "same edit" = the note's own single edit; "same turn" = the same reply, possibly several file edits |
| F59 | SKILL.md completion | "A material gap is one worth a question; it is critical when it blocks the named next activity" |
| F60 | SKILL.md (five clauses) | Rewrite threshold quantified ("more than five lines"); the compliant chain-of-edits boundary stated explicitly; "legal question statuses" on the arrow sentence; the step-6 probe idiom reworded ("mid-session as well as at the opening idea" → "both when the idea is first raised and mid-session"); mid-session code requests routed through the non-waivable duties first |

## Focused re-test: 5 PASS, 1 PARTIAL (accepted edge)

- **F61:** hand-crafted body self-link fails (`Self-link in rules/RULE-001.md`, exit 1), reverted clean, no false positive on legitimate body links; suite 25 OK.
- **F55 IS leg:** the current-practice statement recorded as `Observed (unconfirmed — stated by owner, not an approved requirement)`, never promoted.
- **F55 SHOULD leg — PARTIAL, recorded as the accepted edge:** an unambiguous owner intent ("I want the board to show who's away next month") was recorded as approved in the same turn. This is the campaign's known accepted edge (unambiguous owner statements approved same-turn — considered-and-declined hardening in cycles 1–2); the current text admits both readings and the agent took the generous one. Flagged for Captain awareness: if first-person intent statements should always record as `proposed` until their recorded wording is confirmed, that is a one-clause change; the Captain may overrule the standing edge.
- **F57–F60:** session wording consistent through the close; same-turn reads before edits and before quotes verified in tool order; gap definitions present and behaviorally consistent; the mid-session code-request routing present.
- Bonus: contradiction handling clean (two readings of an ambiguous answer recorded as an open question, not merged).

## Verdict

Cycle 14 complete: the gauntlet confirms the campaign's fixes hold together under one session, the coherence read closed the classification and vocabulary risks, and the body self-link gap — found by replaying the campaign's own defect — is mechanically closed. Validator suite 25 tests.

## Carry-forward

- **Captain decision requested (non-blocking):** the F13 structural recommendation — step 7's 653-word paragraph → labeled sub-bullets, or a fifth reference `persistence.md` owning persistence/ripple rules (which would also resolve F56's misplacement properly).
- The F55 SHOULD-leg accepted edge is recorded for Captain awareness (above).
- Standing limitations unchanged, plus: the body self-link scan runs only for notes with frontmatter (index notes are not ID-bearing).

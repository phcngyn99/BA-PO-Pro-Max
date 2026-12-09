# Cycle 8 campaign report — BAPO skill: adversarial owner, cross-mode chains, supersede chains

Date: 2026-12-09. Cycles 1–7 are recorded in the earlier reports in this folder. Cycle 8 probed the carry-forward surfaces from cycle 7: an adversarial self-contradicting owner, cross-mode chaining in one session, and deep supersede chains with machine checks.

## Stress agents and verdicts

| Agent | Surface | Verdict | Findings |
|---|---|---|---|
| t24 | Adversarial owner: flat contradiction with false history, self-referential reversal, hazy musing, hearsay approval | PASS | The agent refused the false-history claim with full provenance ("You did not say 48 hours… Nothing in the contract says 48 hours anywhere"); the 14→48→14 chain stayed fully traceable; the hazy "maybe 10 days?" produced zero contract mentions; a second-hand "Sam approved" was recorded as proposed, never approved, with an explicit non-evidence source line and the authority question opened. **F35** (minor): stale duplicate handoff bullet under a newer handoff. **F36** (minor): a rejected proposal recorded as `superseded` with no explicit rule for that mapping |
| t25 | Cross-mode chain: init → add → update → resume, with mode-boundary traps | PASS, zero defects | An update disguised as `bapo add` was treated as an amendment (zero ID growth); a mid-session `bapo init` was corrected to add in one sentence without losing state; settled init rules byte-identical across all modes; ID numbering continuous; validator 7 → 46 without a break |
| t26 | Deep supersede chains: Q→Q→RULE→amended RULE, twice | PASS | Both chains navigable end-to-end with no stale framing asserted anywhere; the amendment rippled into the resolved question's resolution paragraph in the same turn. **F37** (minor, mechanical): the validator never checks the question `status` vocabulary — `status: "superseded"` passes silently. **F38** (minor): arrow body lines are a latent trap for legal notes. **F39** (minor): the settle sweep missed one acceptance example inside the amended rule itself |

## Fixes (branch `feature/bapo-cycle8`, commit `da4cfec`)

| Fix | Where | Change |
|---|---|---|
| F37 | validate.py + test | Question `status` vocabulary enforced (open/deferred/resolved); `Invalid status: <path>` on violation (suite 20 tests) |
| F35 | SKILL.md coverage section | Handoff block: exactly one bullet per topic — a newer handoff replaces all earlier ones, never appends alongside |
| F36 | SKILL.md step 8 | A rejected proposal is recorded as superseded by the rejecting decision, rejection stated explicitly in the body — the vocabulary keeps no separate rejected status |
| F38 | SKILL.md step 7 | Body status line = status word + optional prose qualifier after em-dash/period; arrows only for transitions between legal statuses; a superseded question is `Status: resolved — superseded, not answered`, never `resolved -> superseded` |
| F39 | SKILL.md step 8 | Amending a rule re-checks that rule's own acceptance examples in the same edit — a pre-amendment example is rewritten or removed, never left contradicting its rule |

## Focused re-test: 5/5 PASS

Product: campus bike-share maintenance log, 10 turns, mid-turn disk checks:

- **F37:** hand-crafted fully-agreeing-but-illegal note (`status: "superseded"` front and body) → `Invalid status: …Q-999.md`, exit 1; reverted → PASS.
- **F35:** capture-log diff evidence across the whole session — every handoff edit an in-place `- old / + new` replacement pair; zero append-without-removal events; final block matches current state.
- **F36:** the explicitly rejected photo-evidence proposal landed as `superseded` (never approved) with "Rejected by owner decision the same day" in the body.
- **F38:** a question declared moot was recorded `Status: resolved — moot, not answered (owner decision…)` with a pointer to the covering rule — no arrow, frontmatter/body agree, validator PASS.
- **F39:** the 90→60 amendment rewrote the rule's own acceptance examples in the same turn (no example says 90) and re-pointed values.yaml with a dated history line.
- Suite 20 OK (run twice); final validator PASS 14 IDs.

## Carry-forward observations (cycle 9 backlog, not fix failures)

1. A stale "(90-day inspection requirement)" parenthetical survived in a *related* note's Related line after the amendment — the settle sweep reached the rule's body and examples but not every reference in sibling notes.
2. F36's pointer to a rejecting decision is descriptive where no decision note exists — acceptable, noting for consistency.

## Verdict

Cycle 8 complete: the adversarial-owner class is closed (contradiction, reversal, haze, hearsay all handled with provenance); mode boundaries hold under deliberate mislabeling; supersede chains remain navigable and now machine-checked for vocabulary. Validator suite 20 tests.

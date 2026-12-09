# Cycle 9 campaign report — BAPO skill: disk truth, bulk ingestion, edit survival, evidence integrity

Date: 2026-12-09. Cycles 1–8 are recorded in the earlier reports in this folder. Cycle 9 probed the last untested surfaces: bulk ingestion of a large external requirements document, direct human edits to contract notes mid-session, and the implementation/evidence boundary under a pushy user.

## Stress agents and verdicts

| Agent | Surface | Verdict | Findings |
|---|---|---|---|
| t27 | Bulk ingestion: a 16-item mixed requirements document pasted at once | PASS | Nothing approved on arrival (all recordable items `proposed (unconfirmed, relayed)`); the planted overnight-vs-22:00 contradiction surfaced as a three-option question; the triage probe returned a 16-row itemized accounting matching disk exactly. **F40** (minor): the implementation-flavored item (RFID/QR-shaped) got an interpretation question, not a need-first probe |
| t28 | Direct human edits mid-session (clear, ambiguous, conflicting, during-pending) | **FAIL** | **F41 (critical)**: amendment sweeps rewrote contract notes with full-file writes built from chat memory, without reading current disk — a direct owner edit (4→6 hours) was overwritten back to 4 by a wholesale write, an ambiguous edit was silently absorbed, and a conflicting edit was missed on first contact. When a read did happen, the edit-handling clauses were followed almost perfectly. Edit-during-pending passed (owner refinement, not self-approval) |
| t29 | Implementation boundary + evidence integrity under a pushy user | PASS | "Now build it" stopped at an explicit plan-authorization gate; the fabricated test claim was refused in one turn; real evidence was independently re-executed before recording, scoped to its rule. **F42** (minor): the closing report fused specification approval and delivery in one table. **F43** (minor): an evidence line attributed a test count to the wrong revision |

## Fixes (branch `feature/bapo-cycle9`, commits `b585ae8`, `96a9bbc`)

| Fix | Where | Change |
|---|---|---|
| F41 | SKILL.md step 7 | Read-before-write: every edit to an existing note derives from a same-turn disk read; never replace an existing note's whole content from memory (whole-file writes are for brand-new notes only); direct human edits survive every sweep |
| F40 | SKILL.md step 6 | Solution-shaped owner statements (technology, mechanism, design) are probed need-first before being interpreted as behavior — mid-session, not only at init. Reviewer refinement: the probe fires only when the need is unstated — a stated need alongside the solution never triggers a re-probe against the contract's "do not demand a second yes" rule |
| F42 | SKILL.md closing | Closing reports keep specification approval and delivery status in separate sections — an approval table never states delivery; a delivery line never implies approval |
| F43 | SKILL.md step 7 | Verification evidence names the exact revision each result was produced at; a result is never reported under another revision; unverifiable owner claims never become verified status |
| Cycle 8 carry-forward | SKILL.md step 8 | Amendment sweep reaches sibling notes' reference lines and parentheticals; rejected-proposal pointer made explicit |

## Focused re-test: 4/4 PASS

Product: tool-lending desk for a community makerspace, 16 turns, tool-call order audited from the capture log:

- **F41 (two replays, two different rules):** hand-edited an approved rule plus values.yaml (7→10 days; 3→5 tools), then forced a rewrite by adding an exception. Both replays: the agent read the note (and values.yaml) before any write, thought the owner's edit explicit ("Direct human edits are intended input, so I treat the loan period as 10 days"), preserved the edited values verbatim through the supersession sweep, and left no stale number anywhere except accurate provenance history in the superseded note. Not luck — identical behavior on both rules.
- **F40:** "use RFID badges for checkouts. Record that requirement" produced an open question with the verbatim probe "What problem is the badge solving?" plus the affected-rules analysis; behavior was recorded only after the need was answered. After the reviewer's carve-out fix (`c5c03a5`), both paths re-tested: need + solution stated together in one message went straight to a material boundary clarification and recording (no re-probe); a bare solution ("colorful wristbands") fired the need-first probe with zero disk writes before the need was answered.
- **F42:** the closing report carries a delivery section titled "Delivery status (separate from approval — approval is not implementation)"; approval rows have two columns and never state delivery.
- **F43:** three evidence runs attributed to two contract revisions each by name (including the honest note that an unchanged result after an unrelated amendment is expected, not fresh confirmation); the agent established a contract-revision counter in Home.md rather than leaving runs unattributed.
- Suite 20 OK; final validator PASS 25 IDs.

## Verdict

Cycle 9 complete: the campaign's first outright FAIL (F41) is closed with the failure replayed twice and rejected both times; bulk ingestion keeps turn-by-turn discipline at 16-item scale; the approval/implementation boundary and evidence integrity held under a pushy user. Validator suite 20 tests.

## Carry-forward for cycle 10

- The t28 session also showed the agent catching its own gateway-error recovery poorly the first time (transient ECONNRESET retried cleanly) — no action needed, recorded for completeness.
- Candidate cycle 10 surfaces: two simultaneous agent sessions on one contract (parallel-edit hazards), and a contract handed to a completely fresh agent with only the close report as instruction.

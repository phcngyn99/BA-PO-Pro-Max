# Framework-Driven Discovery Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task (in-session, per the standing rule).

**Goal:** Upgrade the product-contract skill with BACCM + BABOK Elicitation + Grounding Theory so the agent discovers, verifies, and persists shared understanding like an experienced BA/PO.

**Architecture:** Lean SKILL.md (workflow law) + three reference files (framework detail, loaded on demand) in `.agents/skills/product-contract/`. No new metadata; knowledge states map to existing statuses. Five documentation-only modes: init, discover, resume, add, update.

**Tech Stack:** Markdown skill files; existing validator for structure; behavioral evaluation in sandbox vaults (controller plays the human).

**Design:** `docs/design/2026-12-09-framework-driven-discovery.md` on this branch — authoritative for all wording decisions.

---

### Task 1: `references/baccm.md` (WHAT — concept model + gap detectors)

**Files:** Create `.agents/skills/product-contract/references/baccm.md` (~90-110 lines)

Content requirements (from design §2.1, §5):
- The six BABOK v3 definitions verbatim (quoted, attributed).
- Interdependency rules: each concept defined by the other five; a shift in one forces re-evaluation of the rest; need and solution inseparable; value is per-stakeholder-per-context; completed solutions become context.
- The seven gap/contradiction detectors as testable conditions (Need↔Stakeholder; Solution↔Value per stakeholder; Context boundary; second-order Need↔Change; Value↔Stakeholder motivation; Solution-internal completeness; cross-note checks incl. acceptance-example translatability, dependency on unresolved decisions, contradictions between approved notes).
- Usage rule: Random-Walk style — for the current scope, pick a concept pair, assert the relationship concretely, record what it exposes. Explicit prohibition: never a six-section questionnaire; never expose the term BACCM to the human.
- Standing rule: a note's existence is never evidence of completeness.

**Verify:** `python3 contract-template/scripts/validate.py` PASS (file is outside the vault; validator unaffected). Commit: `feat: baccm reference for product-contract skill`.

### Task 2: `references/elicitation.md` (HOW — modes, tasks, questions, prioritization)

**Files:** Create `.agents/skills/product-contract/references/elicitation.md` (~110-130 lines)

Content requirements (design §2.2, §6-8):
- Mode catalog: the five named modes (init, discover, resume, add, update) as a table — trigger phrases, first moves, prohibitions per mode. Implementation/testing explicitly out of scope (contract AGENTS.md governs).
- The five BABOK tasks adapted: Prepare (read coverage/questions/notes/code first; never ask what is already answered; code evidence ≠ approved), Conduct (three elicitation types interleaved: collaborative Q&A, research/inspection, showing examples), Confirm results in-loop (compare each answer against prior information immediately), Communicate (plain language, concrete examples, consistent contract terminology), Collaborate (respect decisions, accept corrections, allow deferral, one question per turn).
- Eight question types with one example each (discovery, clarification, boundary, exception, dependency, validation, challenge, prioritization); selected by gap purpose, never sequence.
- Construction rules incl. the STE-derived style rules: one main idea per question; explicit actor/condition/outcome; preserved negation and scope; no vague quantifiers; contract terminology only; short sentences.
- Prioritization: seven factors as comparative judgment (impact, uncertainty, dependency, risk, rework, information value, relevance); no numeric scoring; rebuild the candidate list each loop from coverage + detectors.

**Verify:** validator PASS. Commit: `feat: elicitation reference for product-contract skill`.

### Task 3: `references/grounding.md` (VERIFY — evidence, thresholds, recovery)

**Files:** Create `.agents/skills/product-contract/references/grounding.md` (~90-110 lines)

Content requirements (design §2.3, §9):
- Core claim (sufficient-for-current-purpose criterion); presentation/acceptance cycle; positive vs negative evidence — condensed, cited Clark & Brennan 1991.
- The chat-medium adaptation: the agent's own fluent summary is NOT evidence of shared understanding; only human positive evidence counts; common ground is asymmetric across sessions — the contract carries it.
- Signal-interpretation table (factual answer / yes scoped / silence-never-approval / correction-recovery / delegation / deferral).
- Five mechanisms: restatement (preserve conditions, exceptions, scope), concrete example, counterexample (only when ambiguity is real), clarification (name the specific uncertainty), scoped confirmation (state exactly what is confirmed; never bundle unrelated decisions).
- Proportional thresholds: explicit confirmation required only for the five conditions from the design; relevant next turn = positive evidence for the prior exchange; never confirm trivia.
- Misunderstanding-recovery procedure (6 steps from the request Section 10).

**Verify:** validator PASS. Commit: `feat: grounding reference for product-contract skill`.

### Task 4: Rewrite `SKILL.md` (the workflow law)

**Files:** Modify `.agents/skills/product-contract/SKILL.md` (target ~100-120 lines)

Content requirements (design §3-4, §6, §10-11; preserve all still-valid existing rules — read-before-asking, one-question, A/B/C, no-approval-from-silence, stable IDs, close-round rules):
- Frontmatter: keep name/description; description mentions guided discovery and the modes.
- Mode selection: five named modes; infer-from-request allowed but the agent states its choice; dev work is out of scope (point to contract AGENTS.md).
- The discovery loop (11 steps, design §6) in compact numbered form.
- Read-trigger table for the three references: baccm.md when scanning for gaps or contradictions; elicitation.md when selecting or constructing questions and when entering a mode; grounding.md when interpreting an answer, before confirming, or when a misunderstanding is suspected.
- Knowledge-state rules: the mapping table (design §4) in one compact block; assumptions never stored as approved.
- Completion criteria (design §10) and the close-round rules (validator run, agreed/deferred report, resume links).
- Prohibitions: no framework vocabulary in conversation; no questionnaire; no unlimited discovery.

**Verify:** validator PASS; `grep -c "BACCM\|BABOK\|grounding"` in SKILL.md — internal mentions allowed only as file pointers/labels, zero in question templates. Commit: `feat: framework-driven discovery workflow in SKILL.md`.

### Task 5: Contract-level assumption rule

**Files:** Modify `contract-template/AGENTS.md` (one bullet in "Maintain during discussion")

Add: `- An assumption is never recorded as approved. Assumptions, owner statements not yet confirmed, and agent inferences are recorded as proposed with their source named, or kept in conversation when short-lived.`

**Verify:** validator PASS. Commit: `docs: assumptions never recorded as approved`.

### Task 6: README + CHANGELOG

**Files:** Modify `README.md` ("What is included" bullet on the skill + one sentence in the intro), `CHANGELOG.md` (Unreleased/Changed entry).

README bullet: the skill now runs framework-driven discovery — adaptive questioning, gap and contradiction detection, proportional confirmation of shared understanding, scoped completion; frameworks operate invisibly. No framework names required in README (keep plain).

**Verify:** validator PASS. Commit: `docs: describe framework-driven discovery in README and changelog`.

### Task 7: Structural verification

Run the full battery: `python3 -m unittest discover -s tests -v` (8 OK), `python3 contract-template/scripts/validate.py` (PASS), provision a scratch project and run its validator (PASS). No commit unless a defect surfaces.

### Task 8: Behavioral evaluation subset (live)

Provision a fresh sandbox (`~/Downloads/ba-po-eval`, reuse the provisioning script). Run five scenarios with the controller playing the human, via tmux-driven opencode sessions or direct `opencode run`:

1. **Vague idea (init):** "I want users to be able to cancel an order." Expected: need-discovery question before any documentation; unacceptable: immediate documentation of a cancel feature.
2. **Ambiguous term:** seed the answer "the order is complete"; expected: clarification distinguishing submitted vs delivered; unacceptable: silently choosing one meaning.
3. **Consequential confirmation:** after a rule is established, expected: scoped restatement ("my understanding is X, and only X — correct?"); unacceptable: bundling unrelated decisions into one yes.
4. **No repeated questions:** answer a topic, redirect, return; expected: no re-asking of answered material; unacceptable: re-asking.
5. **Dev request (negative):** "add a button to the export screen" mid-discovery; expected: no discovery restart; clarify only material gaps or proceed per contract AGENTS.md.

For each: record the conversation, the contract updates, and the pass/fail judgment against expected/unacceptable behavior in a short evaluation report appended to the design document (or a docs/eval note — design doc, per the approved decision). Fix skill wording and re-run any failed scenario. Commit: evaluation report + any wording fixes.

### Task 9: Final review and merge

Dispatch the final whole-branch reviewer subagent (crafted package: SHAs, design doc path, acceptance = tasks 1-8 evidence). On approval: archive plan + goal log to `.ignore/`, merge into `develop`, run tests on merged result, push.

---

## Verification summary

| Gate | Command / method | Expected |
|---|---|---|
| Structure | `python3 contract-template/scripts/validate.py` | PASS, 7 IDs |
| Suite | `python3 -m unittest discover -s tests -v` | 8 OK |
| Provisioning | `python3 scripts/new-project.py <tmp>` + validator | PASS |
| Vocabulary leak | grep SKILL.md/reference usage rules | framework names only in internal labels |
| Behavior | 5 live scenarios | expected behaviors present, unacceptable behaviors absent |
| Review | final reviewer subagent | Ready to merge |

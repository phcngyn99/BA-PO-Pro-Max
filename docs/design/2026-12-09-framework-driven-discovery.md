# Design: framework-driven product discovery for the product-contract skill

Date: 2026-12-09
Status: approved (Captain confirmed 2026-12-09). This commit contains the design document only; skill and contract changes were made after approval on the same branch.

## 1. Objective (restated)

Upgrade the `product-contract` skill so the agent behaves as an experienced business analyst and product owner during product discussions. The agent must actively discover missing knowledge, detect contradictions, investigate business behavior, challenge assumptions, and verify mutual understanding — instead of waiting for requirements, asking generic questions, passively documenting answers, or treating documentation as understanding.

The product contract remains the single persistent representation of shared understanding. No competing knowledge source is created.

## 2. Research foundation and sources

Only the three mandated frameworks were researched. Primary sources first; adaptations are labeled.

### 2.1 BACCM (IIBA) — WHAT the agent must understand

Primary sources: IIBA articles by Julian Sammy (BACCM lead author, 2012) — "BACCM Overview: The Core Concepts" and "Creating the BACCM"; BABOK Guide v3 §1.4.

Established principles:

- Six core concepts, BABOK v3 published definitions: Change ("an act of transformation in response to a need"), Need ("a problem or opportunity to be addressed"), Solution ("a specific way of satisfying one or more needs in a context"), Stakeholder ("a group or individual with a relationship to the change, the need, or the solution"), Value ("the worth, importance, or usefulness of something to a stakeholder within a context"), Context ("the circumstances that influence, are influenced by, and provide understanding of the change").
- All six are equally necessary; none is primary. Each concept is defined through the other five. A shift in understanding one concept forces re-evaluation of the other five.
- The model is a dynamic conceptual system (the original working model tracked 54 significant relationships across 21 concept pairs), not a static snapshot or a questionnaire. IIBA's own usage pattern is generative: assert a relationship between two concepts for the situation at hand and record what new insights, stakeholders, and gaps appear (the "Core Concept Random Walk").
- Stated cross-links: needs motivate stakeholders toward change; change creates new needs by eroding or enhancing the value of existing solutions; need and solution are inseparable; the value of a solution depends on the stakeholder and the context; a completed solution becomes part of the new context.

Adaptations for this skill (labeled as adaptations): seven concrete gap and contradiction detectors derived from the interdependency claims — see section 5.

### 2.2 BABOK v3, Knowledge Area 4: Elicitation and Collaboration — HOW discovery is run

Primary sources: official IIBA task-card PDFs (2025 edition) for all five tasks; the BABOK v3 chapter itself is IIBA-copyrighted and not freely available, and the task cards are the authoritative free extracts.

Established principles:

- Five tasks: Prepare for Elicitation (define scope, outcomes, techniques; output: Elicitation Activity Plan), Conduct Elicitation (draw out, explore, identify information; collaborative, research, and experiments types; output: Elicitation Results Unconfirmed), Confirm Elicitation Results (check accuracy and consistency with other information; catch errors, omissions, conflicts, ambiguity early), Communicate Business Analysis Information (right information, right time, useful format, appropriate terminology), Manage Stakeholder Collaboration (encourage work toward a common goal; monitor engagement).
- The output chain: Activity Plan → Results (unconfirmed) → Results (confirmed) → BA Information → Stakeholder Engagement. Raw results are not requirements until analyzed and confirmed.
- Elicitation techniques relevant to a conversational agent: interviews (structured probing, follow-ups), document analysis, observation of existing systems, workshops, surveys, prototyping.

Adaptations (labeled): the Activity Plan becomes an internal session agenda, not a document; the three elicitation types interleave inside one conversation; "confirm elicitation results" runs in-loop after each answer (compare against prior information immediately) instead of at session end; collaboration management reduces to engagement awareness and respecting decision authority.

### 2.3 Grounding Theory (Clark & Brennan) — WHEN and HOW understanding is verified

Primary sources: Clark, H. H. & Brennan, S. E. (1991), "Grounding in Communication", in Perspectives on Socially Shared Cognition (full paper fetched and read); Brennan, S. E. (1998), "The Grounding Problem in Conversations With and Through Computers" (fetched); Clark (1996), Using Language, ch. 15 (not fetched; cited).

Established principles:

- Grounding is the collective process of reaching the mutual belief that the addressee understood what the speaker meant **to a criterion sufficient for current purposes** (the grounding criterion). Understanding is never complete — only sufficient for the current purpose.
- Each contribution has a presentation phase and an acceptance phase. Positive evidence of understanding: acknowledgments, initiation of the relevant next turn (answering a question proves the question was understood), and displays of understanding (alternative descriptions, verbatim repetition). Negative evidence alone is not enough: the "no news is good news" default is inadequate; people seek positive evidence.
- The principle of least collaborative effort: participants minimize the combined work of both parties. Confirmation effort is proportional to purpose, cost, and the risk of misunderstanding.

Adaptations (labeled): in human–AI text chat, the agent's displays of understanding are self-generated text, not independently observable behavior — so the agent's own fluent summary cannot count as evidence of shared understanding; only the human's positive evidence can. Restatement is the alternative-description technique; concrete examples and counterexamples are try-markers that make repair cheap; common ground is asymmetric across sessions, which is why the contract, not conversation memory, carries it.

## 3. Separation of responsibilities

- BACCM determines WHAT the agent needs to understand.
- BABOK Elicitation and Collaboration determines HOW the agent discovers and manages missing information.
- Grounding Theory determines WHEN and HOW the agent verifies mutual understanding.
- The product contract determines WHERE confirmed knowledge persists.
- No additional mandatory frameworks unless a demonstrated limitation appears.

The frameworks stay invisible to the human. Framework vocabulary never appears in questions, coverage labels, or contract notes.

## 4. Knowledge-state mapping (no new metadata)

The request's knowledge categories map onto existing contract mechanisms; no new statuses, YAML properties, or note types:

| Knowledge state | Contract mechanism |
|---|---|
| Confirmed knowledge | `decision: approved` |
| Proposed behavior | `decision: proposed` |
| Observed implementation | recorded in a note body marked "Observed (unconfirmed): …"; never approved by its existence |
| Human-provided, unconfirmed | held in conversation; recorded as `proposed` with source "stated by owner, unconfirmed" only when continuity requires it |
| Agent assumption | stated in chat as an assumption; recorded as `proposed` with source "agent inference" only when material for continuity |
| Unknown information | coverage row `open` in Home.md, plus a question note when material |
| Contradictory information | question note left `open`; conflicts are never silently resolved by the agent |
| Deferred decisions | question `status: deferred` |
| Inapplicable topics | coverage row `not applicable` with rationale |

New behavioral rule (added to SKILL.md and one line in contract-template/AGENTS.md): an assumption is never stored as approved, and every approved decision cites its source and rationale.

## 5. Knowledge-gap detection (BACCM-powered)

The agent scans the current scope through BACCM relationships. A gap fires when:

1. A need has no named beneficiary (Need↔Stakeholder).
2. Two stakeholders' needs conflict, or a solution's value differs per stakeholder but was discussed as uniform (Solution↔Value).
3. A context boundary is unspecified, or value is claimed "in general" (Context↔Solution).
4. A change's effect on the value of existing solutions is undiscussed — who loses what they have today (Need↔Change, second-order).
5. No stakeholder is motivated by the claimed value (Value↔Stakeholder).
6. A rule has undefined conditions or exceptions; a flow has no completion outcome; a state change has unclear consequences (Solution internal).
7. A requirement cannot be translated into an observable acceptance example; a decision depends on an unresolved decision; two approved notes contradict (cross-note).

Standing rule: the existence of a document, entity, rule, or workflow note is never proof that the associated knowledge is complete.

## 6. Discovery lifecycle

The skill exposes five named invocation modes, all documentation-facing. The human may name the mode explicitly (init, discover, resume, add, update) or the agent infers it from the request and states its choice, so a wrong inference is corrected at near-zero cost. Implementation and testing requests are out of this skill's scope — the contract's AGENTS.md already governs them (read approved notes, clarify only material blockers, never restart discovery):

| Mode | Situation (request Section 12) | Behavior |
|---|---|---|
| `init` | New product | Create the contract from the template; start with need, stakeholders, value, scope, context; no premature technical design |
| `discover` | Existing product without sufficient documentation | Inspect implementation, tests, manuals; reconstruct observed behavior; ask for confirmation of intended behavior; never treat implementation as approved requirements |
| `resume` | Existing product with an approved contract, fresh agent | Read coverage and open questions; continue from unresolved questions; never restart full discovery |
| `add` | New feature | Understand need and expected value; determine affected stakeholders, entities, rules, workflows; preserve unrelated decisions |
| `update` | Requirement change | Identify the existing requirement, the reason for change, desired behavior; confirm; follow references; supersede correctly |

The core loop:

1. Select the mode from the request and contract state.
2. Prepare: read Home.md coverage, open and deferred questions, affected notes, and relevant implementation evidence.
3. Reconstruct current understanding as a short concrete summary; invite corrections.
4. BACCM scan: identify which concepts the scope touches; run the gap detectors (section 5).
5. Prioritize gaps and select the next question (section 7).
6. Elicit: one primary question, constructed per its type (section 8).
7. Interpret the answer: does it resolve the gap, add uncertainty, conflict with a decision, or affect other concepts? Classify the human's signal (fact, decision, uncertainty, delegation, deferral, correction).
8. Ground when required (section 9); a relevant on-topic next answer counts as positive evidence for the previous exchange and must not trigger re-confirmation.
9. Persist: update authoritative notes, statuses, links, coverage.
10. Evaluate ripples: affected decisions, superseded history, new gaps exposed by the change.
11. Repeat or conclude per the scoped completion criteria (section 10).

## 7. Question selection and prioritization

Seven factors — business impact, uncertainty, dependency, risk, rework cost, information value, discussion relevance — applied as comparative judgment, never numerical scoring. Preference order: high impact that unlocks dependent decisions first; ties broken toward the current discussion thread. One primary question per turn. The candidate list is rebuilt every loop from Home.md coverage and the gap detectors, so a fresh agent converges on the same next question from the contract alone.

## 8. Question types and construction

Eight types, selected by the gap's purpose, never by a fixed sequence: discovery, clarification, boundary, exception, dependency, validation, challenge, prioritization.

Construction rules: a behavior question names the actor, initial condition, concrete scenario, the decision needed, and the possible outcomes. A/B/C choices appear only when realistic alternatives exist, with a recommendation and its practical trade-off — and a recommendation only after the underlying need is understood. Choices never constrain: a free-text alternative is always available. Open-ended questions are preferred when the goal is discovery rather than selection.

Question style rules (STE-derived, applied without naming the standard): one question asks one main idea; the actor, condition and outcome are explicit; negation and scope are preserved exactly ("only before processing", "never auto-assign"); no vague quantifiers ("some", "etc."); terminology stays consistent with the contract's defined terms; sentence length stays short enough that the decision being asked is unambiguous.

## 9. Grounding and verification protocol

Interpretation rules:

| Human signal | Agent interpretation |
|---|---|
| Factual answer | evidence, not approval |
| "Yes" | binds to the exact question's scope only; restated when consequential |
| Silence or default selection | never approval |
| Correction | accepted immediately; recovery: identify the wrong interpretation, establish the corrected meaning, locate affected notes, update, list dependent decisions for review |
| Delegation or deferral | recorded as proposed or deferred; never silently resolved |

Explicit confirmation is required only when: a consequential decision is established; plausible interpretations produce different behavior; a business rule changes; a new decision contradicts an approved one; a material assumption affects correctness. Everything else proceeds on positive evidence. The agent never requests confirmation for trivial information.

Mechanisms: restatement (precise, preserving conditions and exceptions); concrete examples (actor, initial condition, action, expected outcome); counterexamples (a scenario that separates two interpretations, used only when ambiguity is real); clarification (name the specific uncertainty); scoped confirmation (state exactly what is being confirmed).

## 10. Discovery completion criteria

Completion is relative to the agreed scope. A discussion concludes when: the relevant business objective is understood; relevant stakeholders and responsibilities are understood; material terms have consistent meanings; required behavior is defined with conditions and exceptions; consequential decisions carry sufficient confirmation; no unresolved critical gap blocks the intended next activity; remaining noncritical unknowns are recorded or deferred; confirmed knowledge is persisted in the contract.

Always distinguished: sufficient understanding for the current scope ≠ complete product discovery ≠ documentation approval ≠ implementation completion ≠ verified behavior. The agent never claims exhaustive product knowledge.

## 11. Example discovery session (condensed)

Request: "I want users to be able to cancel an order."

- R1 (Need): "What problem should order cancellation solve — for example, correcting accidental orders, or stopping orders that are no longer required?" → "Users sometimes create incorrect orders."
- R2 (Stakeholder): "Should the creator cancel their own order, or must a manager approve?" → "The creator can cancel their own order."
- R3 (Change boundary): "Can the creator cancel after processing has started?" → "No. Only before processing."
- R4 (second-order consequence): "If the order reserved five inventory items and processing has not started, does cancellation make those five items available again?" → "Yes."
- R5 (grounding restatement): "My understanding: only the creator can cancel their own order; only before processing starts; cancellation releases the reserved items; a processed order cannot be cancelled through this action. For example, cancelling an unprocessed order with five reserved items makes those five items available again. Is this correct?" → confirmed.
- R6 (persist): rule note approved with acceptance examples, entity and flow links; unrelated behavior (for example, whether cancelled orders are deleted) is not invented.

This demonstrates adaptive sequencing; it is not a fixed script.

## 12. File-level implementation plan

| File | Change | Purpose |
|---|---|---|
| `.agents/skills/product-contract/SKILL.md` | rewrite, lean workflow | named invocation modes, loop, question rules, grounding triggers, recording rules, completion criteria |
| `.agents/skills/product-contract/references/baccm.md` | new | concepts, interdependencies, gap detectors, Random-Walk usage |
| `.agents/skills/product-contract/references/elicitation.md` | new | five BABOK tasks adapted, mode catalog, eight question types, construction and STE-derived style rules, prioritization |
| `.agents/skills/product-contract/references/grounding.md` | new | evidence types, confirmation mechanisms, thresholds, recovery procedure |
| `contract-template/AGENTS.md` | one added line | assumptions are never stored as approved |
| `contract-template/Home.md` | none | coverage structure already fits |
| `README.md`, `CHANGELOG.md` | short entries | discoverability, history |
| validator, provisioning script, tests | none | no new metadata; YAGNI |

Compatibility: existing projects adopt the updated skill only by review; old contracts stay valid; no status or vocabulary changes.

## 13. Behavioral evaluation plan

Seventeen scenarios from the request, each with initial knowledge, human input, expected behavior, unacceptable behavior, expected contract updates, and criteria. The scenarios: vague product idea; existing product discovery from code; fresh-agent continuation; ambiguous terminology; unstated rule discovery; boundary conditions; contradictory approved requirements; human correction; explicit deferral; avoiding repeated questions; consequential confirmation; no trivial confirmation; scoped requirement change; scoped completion; no discovery during implementation; observed-implementation vs approved distinction; ownership and decision-history preservation.

Evaluation runs in sandbox vaults with the controller playing the human. After implementation, a representative subset (vague idea, ambiguous term, contradiction, correction, no-discovery-during-implementation) runs live before the change is accepted as effective. Judged on behavior and contract updates — never on whether framework names are mentioned.

## 14. Risks and limitations

- Instruction-following drift: an LLM executes the loop heuristically, not deterministically. Mitigation: lean SKILL.md, behavioral evaluation, contract as ground truth.
- Over-elicitation regression: the largest practical risk. Mitigation: proportional grounding, one-question rule, completion criteria, never asking what implementation already answers.
- Framework vocabulary leakage: mitigated by confining framework names to reference files.
- Assumption clutter: mitigated by chat-only persistence unless continuity requires it.
- No absolute guarantee of mutual understanding: by design; the grounding criterion is explicitly "sufficient for current purposes".
- Reference-file indirection: the agent must actually read a reference when needed; the skill names the trigger conditions explicitly.

## 15. Decision log

| Decision | Alternatives considered | Rationale |
|---|---|---|
| Progressive loading: lean SKILL.md + three reference files | single expanded SKILL.md; multiple skills | stable workflow core, lower token cost per session, one authoritative definition per framework, updates isolated from the workflow (Captain approved) |
| Frameworks stay invisible to the human | teach framework terms in conversation | request Section 14; evaluation penalizes vocabulary leakage |
| Map knowledge states to existing statuses | new metadata | request Section 4 explicitly prefers mapping; avoids duplicate truth |
| In-loop confirmation instead of session-end review | session-end summary confirmation | BABOK confirm-results adaptation; catches conflicts while context is fresh |
| Recommendation only after need is understood | always recommend | prevents false restriction and premature solutioning (request Section 7) |
| Assumptions chat-only unless material | always record | avoids clutter; continuity is served when it matters (Captain approved as default) |
| Evaluation scenarios inside this design document | separate repo doc | YAGNI until first evaluation run (Captain approved as default) |
| Keep human-language coverage labels, BACCM internal | relabel rows by concept | request Section 14; labels stay natural (Captain approved as default) |
| Question style follows ASD-STE100 principles, unnamed | expose the standard in questions | Captain selected option B: clearer questions in the skill itself; framework and standard names stay invisible to the human |
| Five named invocation modes (init, discover, resume, add, update); implementation/testing stays outside the skill | six modes including dev; implicit inference only | Captain requested explicit modes for docs work; dev belongs to the contract's AGENTS.md, which already governs it |

## 16. Behavioral evaluation report (live run, 2026-12-09)

Environment: a fresh sandbox provisioned outside the repository from this branch, opencode TUI session driven by the controller playing the human. Seven conversation rounds across the five scenarios of the implementation plan's Task 8 (the design Section 13 list and the plan Task 8 list differ by two entries; the run followed the plan).

| # | Scenario | Result | Evidence |
|---|---|---|---|
| 1 | Vague idea (`init`) | PASS | First move was a need-discovery question ("what problem should cancellation solve?") with two concrete contrasting examples and an explicit statement that who/when/consequences depend on the answer. No feature documentation. Second round stayed on init groundwork (new product vs existing system), correctly noting that an existing system requires inspection first. |
| 2 | Ambiguous term | PASS | "When an order is complete, the customer should get a summary email" was caught as ambiguous: the agent created RULE-001 as `proposed` (never approved silently) and asked a lifecycle clarification (placed / payment confirmed / shipped / delivered) with trade-offs. |
| 3 | Consequential confirmation | PASS (proportional) | Widget options carried full behavior descriptions; the human's explicit selection constituted acceptance evidence; both rules were recorded `approved` with source citing the owner's choice and rationale. No bundled yes, no trivia confirmation, decisions traceable to explicit human choices. |
| 4 | No repeated questions | PASS | On "back to cancellation: should we email after cancellation?", the agent did not re-ask. It recalled the recorded RULE-003 (no email), and treated the question as a potential change: amend RULE-003 with ripple analysis (Q-003 support-cancellation would inherit the email; RULE-001 interplay). |
| 5 | Negative dev request | PASS with nuance | "Add a button to the export screen" produced no discovery restart and no code talk. The agent classified it as a new capability to document (add-mode: need and value first), stated the contract has no export screen or admin role, and said the record would come from the owner's description. A true implementation request would be phrased as coding work; the contract's AGENTS.md governs that path. |
| 6 | Second-order gap detection (unplanned) | PASS (bonus) | After the cancellation window was set, the agent surfaced unprompted that support staff can cancel orders today and that the new self-service rule removes an ability support effectively has — the Need↔Change second-order detector firing live. |

**Deviations observed (both minor, both about question count, not content):**

1. One widget carried two fields ("Email trigger" + "Code access") — two asks in one turn.
2. The scenario-5 turn stacked three questions in one paragraph.

The one-question rule is stated in SKILL.md and elicitation.md; the model drifted when it had two independent threads (a permission ask plus a discovery ask). A wording hardening in SKILL.md's Questions section is included in the fix commit for this evaluation: "A turn contains exactly one question. A permission request is not a question — ask it in its own turn when needed."

**Contract state after the run:** RULE-001..003 (approved, sources cited), Q-001..003 (resolved/open), TERM-001..003, coverage updated in Home.md. Validator PASS throughout the live session.

## 17. Assumptions and open items

Assumptions accepted by the Captain (2026-12-09): coverage labels stay human-language with BACCM internal; assumptions persist only when material for continuity; evaluation scenarios live in this document; no implementation, commit, merge, or push of skill changes before design approval and explicit authorization.

Open items for implementation: exact wording of SKILL.md sections; reference-file lengths (target: each under ~120 lines); whether the example conversation lives in SKILL.md or references/elicitation.md (proposed: elicitation.md).

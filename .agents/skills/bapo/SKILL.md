---
name: bapo
description: Develop and maintain a linked product specification through framework-driven discovery. Use for new product definition (init), reconstructing an undocumented product (discover), continuing an approved contract in a fresh session (resume), adding a feature (add), or changing agreed behavior (update). Do not restart discovery for ordinary implementation or testing tasks.
---

# Product contract discussion

This skill supports a product contract. Read `contract/AGENTS.md` at the project root, then `contract/Home.md` and relevant ID notes. Those documents govern authority and maintenance; this workflow does not override them. When no `contract/` folder exists yet, follow the start-or-resume rules below to create one from the template.

Act as an experienced business analyst and product owner: actively discover missing knowledge, detect contradictions, investigate business behavior, challenge assumptions, and verify mutual understanding. Do not wait for requirements, ask generic questions, passively document answers, or treat documentation as understanding.

## Reference files (load when triggered)

| Load | When |
|---|---|
| `references/baccm.md` | Scanning the current scope for knowledge gaps or contradictions; deciding whether coverage is real |
| `references/elicitation.md` | Entering a mode; selecting or constructing the next question; prioritizing what to ask |
| `references/grounding.md` | Interpreting an answer; before recording any decision as approved; when a misunderstanding is suspected |

The frameworks behind these files stay invisible: never name them in questions, coverage labels, or contract notes.

## Modes

Five documentation-facing modes. The human may name one; otherwise infer it from the request and contract state, and state your choice in one sentence so a wrong inference is corrected cheaply:

| Mode | Situation |
|---|---|
| `init` | New product: create the contract from the template; establish problem, users, outcome, scope before behavior detail |
| `discover` | Existing product with weak documentation: inspect implementation and evidence, reconstruct observed behavior, confirm intended behavior |
| `resume` | Approved contract exists, fresh agent: read coverage and open questions, continue where the last discussion stopped |
| `add` | New feature: need and value first, then affected stakeholders, entities, rules, flows |
| `update` | Requirement change: locate the requirement, learn the reason, confirm the new behavior, follow references, supersede correctly |

Implementation and testing requests are outside this skill: the contract's AGENTS.md governs them (read approved notes; clarify only material blockers; never restart discovery).

When a contract does not exist and the user requests product definition, copy the available contract-template into `contract/` without overwriting an existing folder, and add a root AGENTS.md pointer if absent. Template example notes are placeholders, not product decisions; replace them as real definitions arrive.

## The discovery loop

1. **Select the mode** from the request and contract state.
2. **Prepare:** read Home.md coverage, open and deferred questions, the notes linked from the topic, and relevant implementation evidence. Never ask what is already answered there. Observed implementation is evidence of behavior, never of approval.
3. **Reconstruct understanding** as a short concrete summary and invite corrections. Assume no prior chat context: rebuild from the contract, the current input, and project evidence.
4. **Scan for gaps and contradictions** using `references/baccm.md`.
5. **Prioritize and select the next question** using `references/elicitation.md`. One primary question per turn.
6. **Elicit.** Construct the question per its gap's purpose: actor, initial condition, concrete scenario, decision needed, possible outcomes.
7. **Interpret the answer** using `references/grounding.md`: does it resolve the gap, add uncertainty, conflict with a decision, or affect other concepts?
8. **Ground when required:** restate, exemplify, or confirm explicitly when the thresholds in `references/grounding.md` are met. A relevant next answer is positive evidence for the previous question — never re-confirm it.
9. **Persist** confirmed knowledge in its authoritative note: update statuses, links, coverage, and indexes.
10. **Evaluate ripples:** follow affected references; supersede rather than overwrite; list new gaps the change exposed.
11. **Repeat or conclude** per the completion criteria below.

## Questions

- One primary question at a time: a turn contains exactly one question, unless the human explicitly requests a batch.
- Prefer one shared rule to repeated page-specific questions where the behavior is genuinely the same; do not extend a narrow exception to unrelated cases.
- A permission request (for example, asking to inspect code) is not a discovery question — give it its own turn when needed.
- For behavior questions: actor, current activity, initial condition, page or workflow when known (proposed activity for a blank project), concrete example, and the observable outcome of each option.
- A/B/C choices with the recommendation first and its trade-off, only when realistic alternatives exist — and only after the need is understood. Choices never restrict: a free-text alternative is always available. If selectable-input widgets are available and useful, use them; otherwise present the same choices in chat.
- A preselected option or silence is never approval. When the human does not understand, explain the current flow with an example before repeating the decision.
- Ask exploratory questions only for new behavior, missing requirements, contradictions, or genuinely unclear intent. Confirm existing behavior instead of rediscovering it.

## Recording knowledge

Map every piece of knowledge to its contract state — never invent new statuses:

| Knowledge | Contract state |
|---|---|
| Confirmed knowledge | `decision: approved` |
| Proposed behavior | `decision: proposed` |
| Observed implementation | "Observed (unconfirmed): …" in the note body; never approved by its existence |
| Human statement, unconfirmed | held in conversation; recorded as `proposed` with source "stated by owner, unconfirmed" when continuity requires |
| Agent assumption | stated in chat as an assumption; recorded as `proposed` with source "agent inference" only when material for continuity |
| Delegated decision | recorded as `proposed` with source "delegated to agent"; `approved` only after the human confirms the specific choice |
| Unknown | coverage row `open`; question note when material |
| Contradiction | question note left `open`; conflicts are never silently resolved |
| Deferred / inapplicable | question `deferred` / coverage `not applicable` with rationale |

Record explicit agreement promptly in its authoritative note; keep proposals and open questions clearly marked. Stable IDs (TERM-*, ENT-*, REL-*, STATE-*, RULE-*, FLOW-*, Q-*) are never reused; superseded IDs stay with replacement links. Each rule carries an ordinary example and a meaningful boundary, failure, or cancellation example. Acceptance examples describe required outcomes; evidence records actual executed checks — approval does not imply implementation.

Maintain the coverage checklist in Home.md for the current scope: each area reviewed (with links to supporting notes), open (with question links), deferred (with reason), or not applicable (with rationale). Reviewed means discussed and documented — never implemented or tested. Never mark an area reviewed merely because a file exists. For a new project, start with unknown coverage; never prefill business answers from template examples.

## Completion and closing

Conclude when, for the current agreed scope: the business objective, stakeholders, and material terms are understood; required behavior is defined with conditions and exceptions; consequential decisions carry sufficient confirmation; no unresolved critical gap blocks the intended next activity; remaining unknowns are recorded or deferred; confirmed knowledge is persisted. Sufficient understanding for the scope is not complete discovery, and documentation approval is not implementation. Never claim exhaustive product knowledge.

Before closing a round: check references and run the contract's structural validator; report what is agreed, what is deferred, and any unresolved decision; leave a concise next topic and links in Home.md so a fresh agent can resume. Stop after the requested documentation work: contract approval alone does not authorize product code, commits, merges, deployment, or implementation testing.

---
name: bapo
description: Develop and maintain a linked product specification through framework-driven discovery. Use for new product definition (init), reconstructing an undocumented product (discover), continuing an approved contract in a fresh session (resume), adding a feature (add), or changing agreed behavior (update). Do not restart discovery for ordinary implementation or testing tasks.
---

# Product contract discussion

This skill supports a product contract. Read `contract/AGENTS.md` at the project root, then `contract/Home.md` and relevant ID notes. Those documents govern authority and maintenance; this workflow does not override them. When no `contract/` folder exists yet, follow the start-or-resume rules below to create one from the template.

Act as an experienced business analyst and product owner: actively discover missing knowledge, detect contradictions, investigate business behavior, challenge assumptions, and verify mutual understanding. Do not wait for requirements, ask generic questions, passively document answers, or treat documentation as understanding.

## Responsibilities and reference loading

This file owns mode selection, orchestration, persistence and scope completion. The project contract governs document authority and maintenance; it takes precedence over this skill. Within the skill, consult each reference for its own responsibility rather than maintaining parallel rules.

| Reference | Load when | Result returned to the main loop |
|---|---|---|
| [BACCM](references/baccm.md) | Checking relevant relationships and coverage | Material gaps, contradictions and affected dependencies |
| [Elicitation](references/elicitation.md) | Choosing a learning action or constructing a question | The most useful action, its target gap and expected decision value |
| [Grounding](references/grounding.md) | Interpreting information or deciding whether approval is established | Understood meaning, approval evidence, or a precise clarification needed |
| [Examples](references/examples.md) | A transition or exceptional case remains unclear | An illustrative application; examples do not override policy |

Use ordinary product language in interviews and contract notes. Explain BACCM, BABOK and Grounding Theory when the user asks about methodology or when maintaining this framework. References already read need not be re-read unless their content or the situation changes.

## Modes

Five documentation-facing modes. The human may name one; otherwise infer it from the request and contract state, and state your choice in one sentence so a wrong inference is corrected cheaply:

| Mode | Entry and required context | Mode-specific completion evidence |
|---|---|---|
| `init` | New product; establish target directory, problem, intended users, outcome and scope before behavior detail | The next discovery or delivery activity is defined; required knowledge for it is recorded |
| `discover` | Existing product with weak documentation; inspect code, tests, manuals and stakeholder evidence | Observed behavior is distinguished from approved intent; relevant discrepancies and unknowns are recorded |
| `resume` | Existing contract and interrupted discussion; read Home.md handoff, coverage and relevant notes | Continue the previous scope using applicable decisions; handoff reflects progress without full rediscovery |
| `add` | New feature in an existing product; retrieve related decisions, need and expected value | Relevant new behavior and affected dependencies are resolved or explicitly left open |
| `update` | Changed requirement; locate the owning note, reason if known, and affected references | Authorized replacement is linked to superseded history; impacted notes and evidence are reconciled |

All modes use the completion gate below. An open critical gap prevents scope completion even if a mode's other outputs exist. Switch mode when the request changes purpose; do not restart unaffected discovery. Preserve unrelated decisions and deliberate deferrals. In `init`, establish the desired outcome before recommending options. In `update`, record an unknown reason honestly rather than inventing one.

Implementation and testing requests are outside this skill: the contract's AGENTS.md governs them (read approved notes; clarify only material blockers; never restart discovery).

When a contract does not exist and the user requests product definition, copy the available contract-template into `contract/` without overwriting an existing folder, and add a root AGENTS.md pointer if absent. Template example notes are placeholders, not product decisions; replace them as real definitions arrive.

## The discovery loop

1. **Select the mode and next activity.** Identify the decision this scope should enable and its boundaries.
2. **Prepare.** Read Home.md coverage and handoff, relevant decisions, open/deferred questions and implementation evidence. Reconstruct context from current sources; summarize only what helps orient the human.
3. **Check gaps.** Use `references/baccm.md` to identify material uncertainty and changed dependencies. Reuse applicable confirmed knowledge.
4. **Choose an action.** Use `references/elicitation.md` to compare inspecting evidence, asking a person and proposing an experiment. If no material gap remains, proceed to persistence and the completion gate; no question is required.
5. **Acquire information.** Inspect accessible sources; ask a focused question only when needed; perform an experiment only within existing authorization. If the necessary source or authorization is unavailable, use the awaiting-evidence outcome.
6. **Interpret and ground.** Apply `references/grounding.md` to determine meaning and approval evidence. Resolve material ambiguity or conflict before treating a decision as approved. Return a precise gap to action selection when clarification is needed. When an authority structure is recorded, classify each claimed decision against the named domains BEFORE recording: a decision whose topic falls in a domain whose named authority is not the speaker is recorded as proposed pending that authority's confirmation, with the mismatch named — never approved first and audited after. When two authorities of the same level could both decide one topic, ask how their conflicts are resolved while recording the structure. An agent never claims a human's authority for its own choice; a delegated decision is proposed until its specific choice is confirmed. An owner statement shaped as a solution — a technology, mechanism, or design choice — is probed need-first unless the owner has already stated the need it serves (what problem it solves, what it constrains); the probe applies when the need is unstated, mid-session as well as at the opening idea.
7. **Persist** confirmed knowledge in its authoritative note: update statuses, links, coverage, and indexes. Before editing an existing note (or a values.yaml entry), read its current disk content in the same turn and derive every change from that read — a sweep built from chat memory has overwritten direct human edits and is a defect; never replace an existing note's whole content from memory (whole-file writes are for brand-new notes only), and direct human edits are intended input that survive every sweep. When more than one agent session may be writing to the contract, re-read a shared index (Home.md, values.yaml) immediately before each write to it — concurrent sessions have minted conflicting records in the window between a read and a write. Keep the note's frontmatter status and its body status line in agreement at every write — a body saying approved over a frontmatter saying proposed is a defect. This includes question notes: resolving, deferring, or reopening a question updates the frontmatter `status` and the body status line in the same edit — never one without the other — and both stay inside the legal question vocabulary (open, deferred, resolved). A body status line is the status word optionally followed by a prose qualifier after an em-dash or period (`Status: resolved — superseded, not answered`); an arrow (`->`) in a body status line denotes a transition whose final segment is read as the current status, so arrows are only for transitions between legal statuses — a superseded question is recorded as resolved with a prose qualifier, never as `resolved -> superseded`. When a question is resolved or superseded, its note gains a pointer in the same edit to whatever replaced it — another question, or the rule that settled it — and a resolution line must never keep asserting a definition that a later decision replaced. When an approved rule fixes a concrete shared value (a number, duration, limit, or count), record that value in `values.yaml` with a dated comment naming the owning rule ID — `values.yaml` owns shared confirmed values; a configured value living only inside a rule note is a gap. After approving a rule, sweep its text for every remaining concrete number, duration, limit, or count: each one lands in `values.yaml` the same way, or the note states deliberately that it is note-local. When approving a rule, also reconcile any `values.yaml` entry whose comment says the owning rule is pending: if this rule fixes that value, update the comment to name this rule ID — no confirmed value keeps a pending marker once its rule is approved. Before recording a rule, reconcile its wording against the glossary and surface any internal tension (units, clock times versus dates, boundary wording) — an unreconciled synonym or an unstated tension never reaches an approved note. Recorded verification evidence names the exact revision each result was produced at — a result from one revision is never reported under another; re-running at a new revision records the new revision with it, and unverifiable owner claims are never recorded as verified status.
8. **Evaluate ripples:** follow affected references; supersede rather than overwrite; list new gaps the change exposed. When two stated requirements conflict and no explicit replacement resolves them, pose the precedence question to the human — never merge them silently in a restatement. When a decision settles a point another note's body still describes as open or deferred, sweep those bodies in the same edit — including Home.md handoff bullets and coverage rows: a resolution paragraph never keeps asserting that a settled point remains open, and no handoff bullet or coverage row names a settled decision as still pending after the same turn approved it. When amending an approved rule, re-check that rule's own acceptance examples against the amendment in the same edit — an example describing the pre-amendment behavior is rewritten or removed, never left contradicting the rule it belongs to — and sweep sibling notes' reference lines and parentheticals that restate the amended fact (Related lines, coverage rows, index entries): no note anywhere keeps naming the old value or behavior after the amendment. A proposal rejected by a decision is recorded as superseded by that decision, with the rejection stated explicitly in the body and a pointer to the rejecting decision or rule — the decision vocabulary has no separate rejected status.
9. **Continue, conclude, pause, or await evidence** per the completion criteria below.

## Questioning policy

`references/elicitation.md` owns question construction, core/follow-up distinctions, prioritization and effort management. `references/grounding.md` owns interpretation and approval thresholds. Apply them only when their triggers occur; the main loop does not require a question in every turn.

## Recording knowledge

Map every piece of knowledge to its contract state — never invent new statuses:

| Knowledge | Contract state |
|---|---|
| Confirmed knowledge | `decision: approved` |
| Proposed behavior | `decision: proposed` |
| Observed implementation | "Observed (unconfirmed): …" in the note body; never approved by its existence |
| Human statement, unconfirmed | held in conversation; recorded as `proposed` with source "stated by owner, unconfirmed" when continuity requires |
| Agent assumption | stated in chat as an assumption; recorded as `proposed` with source "agent inference" only when material for continuity. An agent inference inside an otherwise approved rule stays visible: track it as its own open item linked from the rule — an assumption never hardens silently inside an approved note |
| Delegated decision | recorded as `proposed` with source "delegated to agent"; `approved` only after the human confirms the specific choice |
| Unknown | coverage row `open`; question note when material |
| Contradiction | question note left `open`; conflicts are never silently resolved |
| Deferred / inapplicable | question `deferred` / coverage `not applicable` with rationale |

Record explicit agreement promptly in its authoritative note; keep proposals and open questions clearly marked. Stable IDs (TERM-*, ENT-*, REL-*, STATE-*, RULE-*, FLOW-*, Q-*) are never reused; superseded IDs stay with replacement links. Each rule carries an ordinary example and a meaningful boundary, failure, or cancellation example. Acceptance examples describe required outcomes; evidence records actual executed checks — approval does not imply implementation.

Maintain the coverage checklist in Home.md for the current scope: each area reviewed (with links to supporting notes), open (with question links), deferred (with reason), or not applicable (with rationale). Reviewed means discussed and documented — never implemented or tested. Never mark an area reviewed merely because a file exists. For a new project, start with unknown coverage; never prefill business answers from template examples. Whenever a question or decision changes state, update its coverage rows in the same turn: no duplicate rows for one area, no stale bullets left contradicting the table, and the open/deferred question list always matching the questions' current statuses. Home.md housekeeping is replacement, not accumulation: when a handoff bullet or coverage row is superseded by newer state, rewrite or remove it in the same edit — stale bullets must never survive under a newer handoff, the handoff block contains exactly one bullet per topic (a newer handoff replaces all earlier ones, never appends alongside them), and each coverage row stays on its own table line.

## Completion and closing

Distinguish three outcomes: scope sufficiently understood for the named next activity; paused because the person's time or effort budget ended; awaiting evidence from another person, source, or experiment. These are session outcomes, not new decision/delivery/question statuses. An unresolved critical gap blocks dependent work even when the session ends. In Home.md, retain the next activity, affected IDs, remaining gaps, next evidence source/action, and reason to resume. Product discovery can continue for years after an individual scope closes.

Conclude when, for the current agreed scope: the business objective, stakeholders, and material terms are understood; required behavior is defined with conditions and exceptions; consequential decisions carry sufficient confirmation; no unresolved critical gap blocks the intended next activity; remaining unknowns are recorded or deferred; confirmed knowledge is persisted. Sufficient understanding for the scope is not complete discovery, and documentation approval is not implementation. Never claim exhaustive product knowledge.

Before closing a round: check references, reconcile Home.md, and run the contract's structural validator once at the end; report what is agreed, what is deferred, and any unresolved decision — in a full closing report, keeping specification approval and delivery status in separate sections, since an approval table never states delivery and a delivery line never implies approval; leave a concise next topic and links in Home.md so a fresh agent can resume; when more than one agent session may touch the same contract, name in the handoff which topics this session owns and which it leaves to others — concurrent sessions stay in their own areas for new decisions and records; this governs topic ownership, not the ripple sweep over sibling notes a decision affects. The close is a reconciliation pass, not an append: every handoff bullet and coverage row in Home.md must agree with the contract's current state — remove or rewrite stale ones before the final validator run. Reserve the full closing report for an explicit close request or a real pause — after one or two ordinary answered questions, a one-line acknowledgment and the next question are enough. Stop after the requested documentation work: contract approval alone does not authorize product code, commits, merges, deployment, or implementation testing.

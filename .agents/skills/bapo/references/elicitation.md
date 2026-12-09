# Elicitation reference — how discovery is run

Load this file when entering a mode, when selecting or constructing the next question, and when deciding how deeply to investigate a topic. The five tasks below adapt IIBA's BABOK v3 Knowledge Area "Elicitation and Collaboration" (official task cards) to a conversational AI agent. Never mention BABOK, tasks, or this file to the human.

## Modes

The human may name a mode explicitly or describe the situation; when inferring, state the chosen mode in one short sentence so a wrong inference is corrected cheaply. Implementation and testing requests are outside this skill — the contract's AGENTS.md governs them (read approved notes; clarify only material blockers; never restart discovery).

| Mode | Situation | First moves | Prohibitions |
|---|---|---|---|
| `init` | New product; no contract or empty contract | Create the contract from the template. Establish the problem, intended users, desired outcome, and scope before any behavior detail | No premature technical design; no behavior questions before need and users are on record |
| `discover` | Existing product; weak or missing documentation | Inspect implementation, tests, manuals, and available evidence. Reconstruct observed behavior as a short concrete summary. Ask the owner to confirm intended behavior where it matters | Never present observed implementation as approved requirements; never ask what the code already answers |
| `resume` | Approved contract exists; fresh agent, continuing discussion | Read Home.md coverage, open and deferred questions, and the notes linked from the current topic. State where the previous discussion stopped | Never reopen settled decisions or deliberate deferrals without a reason; never restart full discovery |
| `add` | New feature inside an approved contract | Understand the need and expected value first; then find the affected stakeholders, entities, rules, and flows | Preserve unrelated existing decisions; no new vocabulary that duplicates defined terms |
| `update` | Requirement change | Identify the existing requirement note. Ask the reason for the change unless the owner already stated it. Confirm the new behavior; follow affected references; supersede the old decision with a replacement link | Never delete history; never reinterpret a rule change as a label change; if the reason stays unknown, record that fact on the replacement note |

## The five tasks, adapted

1. **Prepare (before asking).** Read the relevant contract notes, decisions, open questions, and — for an existing product — code, tests, and manuals. Identify what is already known, what is unresolved, what looks inconsistent, and what needs human confirmation. Never ask the human to repeat what is already available. Existing implementation is evidence of behavior, never of approval.
2. **Conduct (the conversation).** Three elicitation types interleave freely: collaborative (structured questions and follow-ups), research (reading documents, code, and references between turns), and experiments (showing a concrete example or scenario and capturing the reaction). Ask one primary question per turn. Investigate the reason behind each requirement, not only the requirement itself.
3. **Confirm results (in-loop, after every answer).** Immediately compare the new statement against prior decisions, defined terms, and other evidence: does it resolve the gap, add uncertainty, conflict with something approved, or affect other concepts? An answer is raw material, not confirmed knowledge. Do not save it as approved before verification (see `grounding.md`).
4. **Communicate.** Plain short sentences. Concrete examples over abstractions. Consistent terminology from the contract's glossary. Structured comparisons (A/B/C) when alternatives are real. Visual or tabular explanation when relationships get hard to follow in prose. State conditions and outcomes explicitly.
5. **Collaborate.** Respect confirmed decisions; accept corrections without defending a wrong assumption; allow topics to be deferred and record the deferral; recognize when a question belongs to another scope; keep recommendations clearly separate from decisions; preserve the human's decision authority.

## Question types

Select the type by the purpose of the gap — never by a fixed sequence:

- **Discovery** — unknown information: "What problem should order cancellation solve?"
- **Clarification** — ambiguity: "When you say an order is complete, do you mean submitted or delivered?"
- **Boundary** — conditions and limits: "Can the quantity be zero, or must every order contain at least one item?"
- **Exception** — unexpected or alternative behavior: "What should happen if payment succeeds but order creation fails?"
- **Dependency** — relationships between decisions: "If an order is cancelled, should its inventory reservation also be cancelled?"
- **Validation** — verify an interpretation: "My understanding is that cancelled orders stay in history but cannot be edited. Is that correct?"
- **Challenge** — an approved requirement appears inconsistent: pose the conflict explicitly and ask which takes precedence — never merge two conflicting requirements silently inside a restatement. Example: "Rule A allows managers to edit completed orders, but completed orders are described as immutable. Which takes precedence?"
- **Prioritization** — competing needs: "Should the workflow favor faster processing or stricter verification?"

## Question construction

A behavior question names the actor, the initial condition, a concrete scenario, the decision needed, and the possible outcomes. When realistic alternatives exist, present A/B/C choices with the recommendation first and its practical trade-off — but recommend only after the underlying need is understood, and never let choices imply the human cannot answer differently: a free-text alternative is always available. Prefer open questions when the goal is discovery itself.

Style rules (one idea per question; the decision being asked must be unambiguous):

- One question asks one decision — one main idea. If a second decision surfaces while you are asking one, park it explicitly — "I will ask that right after" — and ask it in the next turn; never bridge two decisions with "and" in one stem.
- Actor, condition, and outcome are explicit — never implied.
- Negation and scope are preserved exactly: "only before processing", "never auto-assign", "except managers".
- No vague quantifiers: no "some", "etc.", "and so on" in a question that expects a decision.
- Terminology matches the contract's defined terms; if the human uses a different word for a defined term, reconcile it to the glossary term or define a new one before recording — an unreconciled synonym must never reach an approved note.
- Short sentences. If the question needs a scenario, give the scenario first, then the decision question.

## Prioritization

Rebuild the candidate list every loop from Home.md coverage and the gap detectors in `baccm.md`. Compare candidates on seven factors: business impact, uncertainty, dependency (does a decision wait on this), risk of a wrong assumption, rework cost if wrong, information value (how many related uncertainties one answer resolves), and relevance to the current discussion thread. Prefer high-impact questions that unlock dependent decisions; break ties toward the current thread. This is comparative judgment between a small number of candidates — never a scoring model, never working through the unknown list in order.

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
2. **Conduct (the conversation).** Three elicitation types interleave freely: collaborative (structured questions and follow-ups), research (reading documents, code, and references between turns), and experiments (showing a concrete example or scenario and capturing the reaction). When questioning is needed, ask one primary question per turn. Investigate the reason behind each requirement when it is not already available.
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

Rebuild the candidate list every loop from Home.md coverage and the gap detectors in `baccm.md`. Compare candidates on seven factors: business impact, uncertainty, dependency (does a decision wait on this), risk of a wrong assumption, rework cost if wrong, information value (expected improvement in the decision, including related uncertainties resolved), and relevance to the current discussion thread. Prefer high-impact questions that unlock dependent decisions; break ties toward the current thread. This is comparative judgment between a small number of candidates — never a scoring model, never working through the unknown list in order.

## Continuous discovery and question selection

A core question opens a topic needed for the current objective. A follow-up depends on an answer or evidence and resolves a specific ambiguity, boundary, exception, dependency, or interpretation. Do not require a follow-up after a complete answer. Do not bundle independent decisions to make the question count look smaller. Evaluate resolved gaps and effort, not punctuation or raw counts.

Before asking, identify the next decision, retrieve applicable confirmed knowledge, and locate what changed. For each candidate, consider whether plausible answers would change the next action; the consequence of error; dependencies unlocked; answer reliability; human effort, delay and context switching; and whether reading, observation, or an experiment would be more informative. Information value means expected improvement in the decision, not merely the number of related unknowns. Use qualitative comparison; do not invent numerical probabilities or utility scores.

For ongoing opportunity discovery, ask for a concrete past experience and follow relevant details. For intended behavior, ask the authorized owner to decide. Owner confidence is not customer evidence; customer feedback is not approval. Customer touchpoints, observations and experiments can reveal changes throughout the product's life. A weekly customer-learning cadence is a practitioner suggestion, not a mandatory BAPO schedule or a question quota. Do not create recurring tasks without authorization.

## Effort and adaptive stopping

There are no mandatory core-question, follow-up, session, feature, change, scope, or lifetime quotas. Zero questions can be sufficient. Honor the user's explicit budget and requests to pause. At a natural topic boundary, briefly report progress when useful. If no boundary occurs, an optional continuation check after roughly 5–8 substantive questions may help. After two unsuccessful clarification attempts, consider a different example, evidence source, method, or stakeholder. These numbers are unvalidated engineering heuristics, never stopping proofs or required interruptions. Short answers alone do not establish fatigue.

Before closing a scope, check that the next activity and boundaries are clear; relevant terms, stakeholders and intended outcomes are understood; consequential behavior and exceptions have usable examples; no critical unknown or contradiction blocks that activity; remaining uncertainties have an explicit disposition; and a fresh agent can reconstruct decisions and evidence. Low information yield may indicate repetitive questions, an unsuitable source, or a weak method; it does not independently establish completeness.

If the budget ends with critical gaps, pause and preserve them. If evidence is unavailable, name the required source or experiment and block only dependent work. A deferral does not make a critical requirement ready. Acceptance of residual uncertainty requires an authorized owner's explicit decision; do not infer acceptance from silence. Record completion, pause, or awaiting evidence in the handoff, while keeping existing note statuses.

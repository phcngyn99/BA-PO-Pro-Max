# Elicitation reference — how discovery is run

Load this file when choosing the next learning action or constructing a question. It owns action selection, questioning and effort management. Return the target gap, selected action and why it can improve the next decision. Mode selection and completion belong to `../SKILL.md`; interpretation and approval belong to `grounding.md`.

The five tasks below adapt BABOK Elicitation and Collaboration. Use plain product language in interviews; explain the methodology when asked.

## The five tasks, adapted

1. **Prepare (before asking).** Read the relevant contract notes, decisions, open questions, and — for an existing product — code, tests, and manuals. Identify what is already known, what is unresolved, what looks inconsistent, and what needs human confirmation. Never ask the human to repeat what is already available. Existing implementation is evidence of behavior, never of approval.
2. **Conduct (the conversation).** Three elicitation types interleave freely: collaborative (structured questions and follow-ups), research (reading documents, code, and references between turns), and experiments (showing a concrete example or scenario and capturing the reaction). When questioning is needed, ask one primary decision per turn unless the human explicitly requests a batch. Permission requests are separate from discovery decisions. Investigate the reason behind each requirement when it is not already available.
3. **Confirm results (in-loop, after every answer).** Immediately compare the new statement against prior decisions, defined terms, and other evidence: does it resolve the gap, add uncertainty, conflict with something approved, or affect other concepts? Use `grounding.md` to distinguish factual evidence, an explicit owner decision and an interpretation needing confirmation.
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

Prefer one shared rule over repeated page-specific questions when the behavior is genuinely the same; never extend a narrow exception to unrelated cases. Use selectable inputs when available and useful, while preserving a free-text answer. If the person does not understand, explain the concrete flow before repeating the decision question. In `init`, establish the desired outcome before recommending options, as required by the mode definition in `../SKILL.md`.

Style rules (one idea per question; the decision being asked must be unambiguous):

- One question asks one decision — one main idea. If a second decision surfaces while you are asking one, park it explicitly — "I will ask that right after" — and ask it in the next turn; never bridge two decisions with "and" in one stem.
- Actor, condition, and outcome are explicit — never implied.
- Negation and scope are preserved exactly: "only before processing", "never auto-assign", "except managers".
- No vague quantifiers: no "some", "etc.", "and so on" in a question that expects a decision.
- Terminology matches the contract's defined terms; if the human uses a different word for a defined term, reconcile it to the glossary term or define a new one before recording — an unreconciled synonym must never reach an approved note.
- Short sentences.

## Question reply format

When asking the human a decision question, structure the reply in three parts, in this order:

1. **The question** — the decision, stated in one stem, per the style rules above.
2. **The step table** — the concrete scenario as a numbered table (step · actor · action · state) ending at the decision point. Omit the table when the question needs no scenario, and omit it when no recorded scenario exists to table — never invent steps to fill the format; state in one line why the table is absent when the question is about behavior. Use all four columns when each carries information; merge or drop a column when it would only repeat or stay empty — the table stays readable at a glance, and cell text stays a few words.
3. **The explanation** — what the question asks and why the answer matters, in ASD-STE100 style: short sentences, one idea each, conditions and scope preserved; readable in about 30 seconds (roughly 100 words). It introduces no new decision; if a second decision surfaces, it is parked for the next turn.

The format orders the reply; it does not change what may be asked. The one-decision rule, preserved negation, and terminology rules apply to every part, including the table and the explanation.

## Prioritization

Rebuild the candidate list every loop from Home.md coverage and the gap detectors in `baccm.md`. Compare candidates on seven factors: business impact, uncertainty, dependency (does a decision wait on this), risk of a wrong assumption, rework cost if wrong, information value (expected improvement in the decision, including related uncertainties resolved), and relevance to the current discussion thread. Prefer high-impact questions that unlock dependent decisions; break ties toward the current thread. This is comparative judgment between a small number of candidates — never a scoring model, never working through the unknown list in order.

## Continuous discovery and question selection

A core question opens a topic needed for the current objective. A follow-up depends on an answer or evidence and resolves a specific ambiguity, boundary, exception, dependency, or interpretation. Do not require a follow-up after a complete answer. Do not bundle independent decisions to make the question count look smaller. Evaluate resolved gaps and effort, not punctuation or raw counts.

Before asking, identify the next decision, retrieve applicable confirmed knowledge, and locate what changed. For each candidate, consider whether plausible answers would change the next action; the consequence of error; dependencies unlocked; answer reliability; human effort, delay and context switching; and whether reading, observation, or an experiment would be more informative. Information value means expected improvement in the decision, not merely the number of related unknowns. Use qualitative comparison; do not invent numerical probabilities or utility scores.

For ongoing opportunity discovery, ask for a concrete past experience and follow relevant details. For intended behavior, ask the authorized owner to decide. Owner confidence is not customer evidence; customer feedback is not approval. Customer touchpoints, observations and experiments can reveal changes throughout the product's life. A weekly customer-learning cadence is a practitioner suggestion, not a mandatory BAPO schedule or a question quota. Do not create recurring tasks without authorization.

## Effort and adaptive stopping

There are no mandatory core-question, follow-up, session, feature, change, scope, or lifetime quotas. Zero questions can be sufficient. Honor the user's explicit budget and requests to pause. At a natural topic boundary, briefly report progress when useful. If no boundary occurs, an optional continuation check after roughly 5–8 substantive questions may help. After two unsuccessful clarification attempts, consider a different example, evidence source, method, or stakeholder. These numbers are unvalidated engineering heuristics, never stopping proofs or required interruptions. Short answers alone do not establish fatigue.

Use the completion and closing gate in `../SKILL.md` to choose the session outcome. Low information yield may indicate repetitive questions, an unsuitable source, or a weak method; it does not independently establish completeness. A deferral does not make a critical requirement ready. Acceptance of residual uncertainty follows `grounding.md`; never infer it from silence.

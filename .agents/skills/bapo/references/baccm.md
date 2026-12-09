# BACCM reference — what must be understood

Load this file when scanning a scope for knowledge gaps or contradictions, or when deciding whether existing notes actually cover the product. Return material gaps, contradictions and affected dependencies to the main loop. Action selection belongs to `elicitation.md`; completion belongs to `../SKILL.md`. Use ordinary product language in interviews; explain BACCM when asked about methodology.

## The six concepts

Quoted from the BABOK Guide v3 (IIBA):

- **Change** — "an act of transformation in response to a need"
- **Need** — "a problem or opportunity to be addressed"
- **Solution** — "a specific way of satisfying one or more needs in a context"
- **Stakeholder** — "a group or individual with a relationship to the change, the need, or the solution"
- **Value** — "the worth, importance, or usability of something to a stakeholder within a context"
- **Context** — "the circumstances that influence, are influenced by, and provide understanding of the change"

## Interdependency rules

- All six are equally necessary. None is primary. Each concept is defined through the other five; a concept is not understood until the others are.
- A shift in understanding one concept forces re-evaluation of the other five. When a decision lands on one concept, check the other five for ripple effects before closing the topic. This is an internal relevance review, not an instruction to re-interview every concept. Reuse unaffected confirmed knowledge; only material gaps become question candidates.
- Need and solution are inseparable: a proposed solution without a stated need is a guess; a stated need without a candidate solution direction is incomplete.
- Value is always value to a specific stakeholder in a specific context. The same solution can add value for one stakeholder and remove it for another.
- Completed solutions become part of the context: every change creates new needs by eroding or enhancing the value of what exists today.
- Business analysis, in IIBA's own composed definition, enables change in a context by defining needs and recommending solutions that deliver value to stakeholders. Requirement = a usable representation of a need; design = a usable representation of a solution.

## How to use this model

Random-Walk usage, after IIBA's own pattern: for the current discussion scope, pick a pair of concepts, state their relationship as a concrete claim about THIS product ("the receptionist is motivated by fewer phone calls"), and record what the claim exposes — unnamed stakeholders, unowned value, missing boundaries. Repeat with a different pair as the discussion moves. The model guides what to investigate next; it is never a six-section questionnaire and never a fixed interview order.

## Gap and contradiction detectors

A knowledge gap exists when any of these conditions holds. Detectors 1–5 come from the interdependency rules; 6–7 check internal and cross-note completeness.

1. **Need↔Stakeholder** — a need has no named beneficiary; or two stakeholders' needs conflict and the conflict has not been surfaced.
2. **Solution↔Value** — the same solution's value was discussed as uniform, but it plausibly differs per stakeholder (one gains, another loses).
3. **Context↔Solution** — a boundary is unspecified (what is inside the change, what is merely surrounding), or value is claimed "in general" without a context.
4. **Need↔Change, second-order** — the change's effect on the value of existing solutions is undiscussed: who loses something they rely on today?
5. **Value↔Stakeholder** — no stakeholder is motivated by the claimed value; the need is stated but likely not held.
6. **Solution internal** — a business rule has undefined conditions or exceptions; a flow has no defined completion outcome; a state change has unclear consequences; a term carries more than one meaning.
7. **Cross-note** — a requirement cannot be translated into an observable acceptance example; a decision depends on another decision that is still unresolved; two approved notes contradict each other; approved requirements differ from observed implementation.

## Standing rules

- The existence of a document, entity, rule, or workflow note is never proof that the associated knowledge is complete. Notes record what was discussed; only coverage review establishes what was not.
- When a detector fires, the finding is a candidate question for prioritization — not an automatic question. Selection follows the prioritization rules in `elicitation.md`.
- Source note: definitions quoted from BABOK v3 (IIBA); interdependency rules are IIBA's; the seven detectors are an adaptation of those rules for conversational discovery with an AI agent.

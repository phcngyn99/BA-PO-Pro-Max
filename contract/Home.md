# Product specification template

Start with [[AGENTS]]. This vault is a specification for humans and AI agents; documentation approval does not mean implementation.

## Browse

- [[glossary|Terms]]
- [[domain|Entities, relationships and states]]
- [[rules|Rules and questions]]
- [[flows|User flows]]
- [[views/Product.canvas|Product relationship map]]

## Review rules

![[views/Rules.base]]

## Review open and deferred questions

![[views/Questions.base]]

## How we work

Discuss a concrete example, record the decision in its ID note, and follow related links. Existing source/rationale, exceptions and acceptance examples are retained. All notes remain readable as files outside Obsidian. Templates contain illustrative placeholders, not approved requirements.

Graph view shows note links. Use a local graph around a rule to inspect its references. Canvas provides a selected labeled map; it is not an exhaustive executable model. Changing terminology does not automatically rewrite prose or application code.

## Discussion workflow

See the [BAPO skill](../.agents/skills/bapo/SKILL.md). [[AGENTS]] selects this workflow for product definition and requirement changes. Development requests read approved notes without restarting discovery.

## Start a project

Copy this folder as contract/ in the target project. The example ID notes illustrate structure only; replace them and update their references as actual product decisions are defined. Keep local app state out of version control.

## Current discovery handoff

BAPO's own specification is under construction; this vault holds real decisions for BAPO itself as they are approved. Do not infer approval or readiness from this section's existence.

- Current scope and intended next activity: recording BAPO's own capabilities as approved rules; next, the remaining feature decisions (help, sync) and the product's objective/users still need their own notes.
- Outcome and reason: paused — the consult rule is recorded; the session's remaining work (skill text, docs, eval) is repository maintenance, not discovery.
- Applicable decisions and affected IDs: [[rules/RULE-001]] (name-mention and `bapo ask` answer from the contract by default, mode chosen from the grounding; approved, implemented); [[rules/RULE-002]] (decision questions follow a three-part reply format: question, step table, 30-second explanation; approved, implemented).
- Remaining gaps and blockers: help and sync are skill policy but not yet recorded as their own rules; the objective/users/outcome of BAPO as a product are undefined in this vault; some rules' Related links still point at template placeholders.
- Next evidence source/action and reason to resume: a `bapo add` session for the next capability decision; resume from this handoff, not from chat memory.

Reuse applicable confirmed knowledge. Review changed assumptions and dependencies without restarting the full product interview.

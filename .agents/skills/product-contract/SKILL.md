---
name: product-contract
description: Develop and maintain a linked product specification through collaborative brainstorming. Use for new product definition, continuing requirements discussions, or changing agreed behavior; do not restart discovery for ordinary implementation or testing tasks.
---

# Product contract discussion

This skill supports a product contract. Read `contract/AGENTS.md` at the project root, then `contract/Home.md` and relevant ID notes. Those documents govern authority and maintenance; this workflow does not override them. When no `contract/` folder exists yet, follow the start-or-resume rules below to create one from the template.

## Start or resume

- For a new product, establish the problem, intended users and desired outcome before defining detailed behavior. Reuse information already supplied instead of asking for it again.
- For an existing product, inspect current contract notes and relevant implementation before asking about existing behavior. Explain what currently happens, distinguish code observations from approved requirements, and ask whether to keep it only where confirmation is needed.
- Resume open questions relevant to the user's topic. Do not reopen settled decisions or deliberately deferred topics without a reason.
- When a contract does not exist and the user requests product definition, copy the available contract-template into contract without overwriting an existing folder. Retain its workflow and maintenance instructions. Replace or remove illustrative ID notes and their references as project definitions are added; template examples are not product decisions. Add a root AGENTS.md pointer without replacing unrelated instructions.

## Build understanding without prior chat context

Assume a future agent has no reliable project-specific chat history. Reconstruct understanding from this contract, current user input and available project evidence. Do not assume missing context means the user must repeat information already documented. Explain your understanding in a short concrete summary and invite corrections before deepening discovery.

For a full product-discovery request, systematically review these areas, adapting depth to the product and agreed scope:

- Problem, business outcome, success criteria, scope and explicit exclusions.
- Users, roles, responsibilities, permissions and collaboration expectations.
- Terminology, entities, identity, ownership, relationships and data sources.
- End-to-end user goals, entry conditions, steps, states and completion outcomes.
- Business rules, calculations, validation, exceptions and cross-flow dependencies.
- Failure, retry, cancellation, undo, deletion, recovery and historical data.
- Navigation, unsaved work, asynchronous processing and conflicting changes where relevant.
- External integrations, operational constraints and relevant accessibility, security, privacy, performance or audit needs.
- Acceptance examples, observable outcomes and intentionally deferred decisions.

Maintain a concise coverage checklist in Home.md for the current discovery scope. Mark each area reviewed with links to supporting notes, open with question links, deferred with the reason, or not applicable with rationale. Reviewed means discussed/documented, not implemented or tested. Never mark an area reviewed merely because a file exists. For a new project, begin with unknown coverage; do not prefill business answers from template examples.

Prioritize gaps that change the core workflow or correctness. Ask about missing or contradictory information; confirm existing behavior rather than rediscovering it. Cover normal, boundary and failure paths without mechanically asking every possible edge case. Consolidate genuinely shared rules. A narrow requirement change reviews affected areas; it does not restart full-product discovery.

Before calling the current scope clear, review the coverage checklist and trace each agreed user goal through its actors, entities, rules, outcomes and acceptance examples. State remaining open or deferred items honestly. Do not promise exhaustive understanding of an unspecified product. Leave a concise next topic and links in Home.md when pausing so a fresh agent can resume without chat memory. Do not create a tracked goal unless the user explicitly requests one.

## Discuss with concrete choices

Ask one focused question at a time unless the user requests a batch. For behavior questions, include the page URL and step when known, the actor and starting state, a recognizable example, and the observable outcome of each option. For a blank project without pages yet, identify the proposed user activity instead of inventing a current URL.

Label choices A, B and so on; put the recommendation first and explain the practical trade-off. If selectable-input tools are available and useful, use them. If the client does not display the form, provide the same choices in chat. A preselected option or silence is not approval.

When the user does not understand, explain the current flow and a concrete example before repeating the decision. Prefer one shared rule to repeated page-specific questions where the behavior is genuinely the same. Do not extend a narrow exception to unrelated cases.

## Maintain the contract during discussion

Record explicit agreement promptly in its authoritative note. Keep proposals and open or deferred questions clearly marked. Preserve human edits, stable IDs, source/rationale, exceptions and acceptance examples. Link affected entities, rules, flows and questions with wikilinks and flat YAML properties under the contract's maintenance policy.

Before adding a note, check existing owners and duplicates. For a changed decision, follow affected references and preserve superseded IDs with replacement links. Update indexes and selected visual views when needed; do not maintain competing copies of requirements. Use Obsidian Markdown, Bases or Canvas skills when available and relevant; direct file access remains valid without Obsidian running.

For each rule, include an ordinary example and a meaningful boundary, failure or cancellation example. Separate intended outcomes from executed test evidence. Record only confirmed shared terms and values; no automatic variable substitution is implied.

## Close a discussion round

Check references and the contract's structural validator when available. Report what is agreed, what is intentionally deferred and any actual unresolved product decision. Do not equate technical implementation details with missing business decisions or claim the entire product is fully specified.

Stop after the requested documentation work. Contract approval alone does not authorize product code, commits, merges, deployment or implementation testing. A later development task reads the approved relevant notes and follows repository development instructions without restarting full brainstorming.

---
id: "RULE-001"
title: "Name-mention and bapo ask get read-only consult replies"
type: "rule"
decision: "approved"
delivery: "implemented"
tags: ["spec/rule"]
---

# RULE-001 — Name-mention and bapo ask get read-only consult replies

Decision: approved
Delivery: implemented — the Consult section shipped in `.agents/skills/bapo/SKILL.md` on the feature branch merged 2026-12-11.
Source / rationale: Owner decision 2026-12-11 (Captain, this session): users address BAPO by name as an assistant ("bapo tell me about flow 1"), so the trigger is implicit name-mention plus the explicit `bapo ask` command. The owner chose "both" triggers over implicit-only or command-only.
Related: [[../questions/Q-001]] (placeholder, unrelated), TERM-001 placeholder, ENT-001 placeholder

Rule: When the human addresses BAPO by name ("bapo …") or uses the explicit "bapo ask …", the agent treats the message as a request for information from the contract, in addition to any mode the wording implies. The agent answers from disk — reads Home.md and the owning notes for the topic, cites each claim's note ID, and labels what is approved, proposed, or observed.
Exceptions: The reply starts no mode, records nothing, and triggers no discovery; an answered question is not a decision made. When the contract cannot answer, the agent names the specific missing note and offers to record it through `add` or `update`. When the request carries an instruction as well as a question, the agent answers the question and routes the instruction through normal mode selection.

Acceptance examples:
- Given a contract with an approved RULE-* note on a topic, when the human asks "bapo <topic question>", then the reply cites that note ID and labels the claim approved, without starting a mode or writing any file.
- Given a contract with no note covering the asked topic, when the human asks "bapo ask <topic>", then the reply names the specific missing note and offers `add` or `update`, instead of answering from memory.

Evidence: Behavioral — eval cycle 23 (`docs/eval/2026-12-11-bapo-consult-cycle.md`) exercised the reply shape with zero writes; cycle 22 already showed the underlying drift-correction behavior. Acceptance examples have not been executed as automated tests.

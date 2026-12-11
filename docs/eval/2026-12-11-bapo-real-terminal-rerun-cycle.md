# Eval cycle 26 — real-terminal rerun after the cycle-25 amendments

- **Date:** 2026-12-11
- **Feature under test:** the two amendments from cycle 25's findings — (1) the no-invention clause in [[RULE-002]] (step table also omitted when no recorded scenario exists; the reply states in one line why when the question is about behavior), and (2) the consult reply invariants in [[RULE-001]] (cite owning note IDs per claim, label approved/proposed/observed, name what the contract lacks; layout free). Unlike cycle 25, no read-only constraint was imposed: the agents could exercise the full persistence loop.
- **Method:** two fresh projects provisioned (30 files each). Pane 1: "bapo what is the flow when i answer a question in the survey". Pane 2: "We need push notifications in the app." Real `opencode` processes in tmux panes.

## Results

| Check | Pane 1 (consult) | Pane 2 (question format + full loop) |
|---|---|---|
| Grounding reads from disk | PASS — flows.md, FLOW-001, Home.md, full-tree search (zero "survey" mentions) | PASS — terms, rules, domain, REL/STATE, elicitation.md, Home.md |
| Consult invariants ([[RULE-001]]) | PASS — claims cite [[FLOW-001]], [[Home]], [[flows.md]]; observations explicitly labeled "Observed:"; the gap (missing FLOW-* note plus dependent term/entity/rule notes) named; layout free | n/a |
| Step-table no-invention clause | n/a — no decision question asked | PASS — table omitted with the exact one-line reason: "No step table — the contract records no scenario yet; this question creates the first one." No steps invented |
| Three-part format | n/a | PASS — one-stem question, (omitted table + reason), ~80-word explanation that parks, not bridges, the follow-up |
| Full persistence loop | PASS — zero writes (30/30 files unchanged) | PASS — replaced the Q-001 placeholder with a real open question (frontmatter `status: open`, body status line agreeing, "No answer is invented in this note"), updated Home.md coverage and handoff (awaiting evidence), and ran the validator |
| Validator | n/a | PASS (7 unique IDs) — independently rerun by this report, confirming the agent's claim |
| No approval manufactured | PASS | PASS — the owner statement is held as an open question, nothing approved |

## Verdict

**Zero defects.** Both amendments produced exactly the behavior they were written for, under real processes and, for the first time, with writes enabled: the empty-contract question correctly omitted the invented table with the one-line reason, and the consult reply met all three invariants with a free layout. The full loop — question asked, gap recorded as an open question note, coverage and handoff updated, validator run — executed correctly without supervision.

## Environment note

Both agents inherited the global host instructions (including the reply-style rules) because `opencode` loads the user-level configuration in every directory; a provisioned project on a machine without those global rules will not show the same surface style. This is an environment artifact, not a BAPO behavior.

## Provenance

- Skill state under test: `origin/main` at `90d0926` (consult invariants + no-invention clause).
- Harness: tmux session `bapo-test`, panes 0–1, one `opencode run` per pane, writes enabled.
- Scratch projects deleted after the run.

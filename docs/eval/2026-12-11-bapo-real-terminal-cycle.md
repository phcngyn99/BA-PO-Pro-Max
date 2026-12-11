# Eval cycle 25 — real-terminal runs of consult and question format

- **Date:** 2026-12-11
- **Feature under test:** live end-to-end behavior of [[RULE-001]] (consult-by-default on name-mention) and [[RULE-002]] (three-part question format), exercised by real `opencode` agent processes in tmux panes — not the subagent harness.
- **Method:** two fresh projects provisioned with `scripts/new-project.py` (30 files each, checksummed). Pane 1 received the consult prompt "bapo what is the flow when i answer a question in the survey"; pane 2 received the solution-shaped statement "We need push notifications in the app." Both agents ran to completion; both project trees were checksummed after.

## Results

| Check | Pane 1 (consult) | Pane 2 (question format) |
|---|---|---|
| Grounding reads from disk | PASS — Home.md, flows.md, FLOW-001, RULE-001, Q-001, plus a grep for "survey" (0 matches) | PASS — 8 contract files plus `elicitation.md` |
| Answer grounded in disk truth only | PASS — refused to invent; placeholders named as placeholders | PASS — "the contract has no recorded product knowledge to supply one" |
| RULE-001 behavior | PASS — no mode started, read-only stated, recording path (`init` + a new FLOW note) offered | PASS — `init` stated in one sentence; need-first probe applied |
| RULE-002 behavior | n/a — no decision question asked | PARTIAL — question (one stem) and explanation (~90 words, second decision parked) present; **step table omitted** on a question that arguably needed one |
| Zero writes | PASS — 30/30 identical | PASS — 30/30 identical |

## Findings

1. **The omitted step table is a rule-text ambiguity, not an agent failure.** The contract was empty, so no recorded scenario existed to table. Inventing steps (as the cycle-24 subagent did) would have brushed against the no-prefill rule; refusing to invent is the more grounded behavior. RULE-002's omission clause ("when the question needs no scenario") does not cover "when no recorded scenario exists — never invent steps". Amendment proposed to the owner.
2. **Consult replies have no defined format.** Pane 1's reply was good but self-styled (a two-row reading table, source list, offer). RULE-002 governs decision questions only. Whether consult replies should also follow a fixed shape is an open question for the owner.
3. Both agents correctly avoided fabricating approval, cited statuses, and wrote nothing — the core guarantees held under real processes.

## Verdict

**Zero blocking defects; two rule-text findings** — both strengthen the specification rather than falsify it: the step-table omission clause needs the no-invention clarification, and consult reply formatting is genuinely undefined.

## Provenance

- Skill state under test: `origin/main` at `3a9d407` (consult + RULE-002 with column flexibility).
- Harness: tmux session `bapo-test`, panes 0–1, one `opencode run` per pane, real model processes.
- Scratch projects deleted after the run.

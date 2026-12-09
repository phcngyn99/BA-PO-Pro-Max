# Full-flow behavioral test report — BAPO skill

Date: 2026-12-09. Scope: every designed function of the `.agents/skills/bapo/` skill, tested as a software QA campaign against the shipped branch (`develop` at `c7df60d`, plus the delegation fix from this campaign). Method: live opencode conversations in sandbox vaults, controller playing the human; structural gates by command.

## 1. Test matrix and proven cases

### 1.1 Structural gates (commands)

| Gate | Result |
|---|---|
| `python3 contract-template/scripts/validate.py` | PASS, 7 unique IDs |
| `python3 -m unittest discover -s tests -v` | 8 OK (5 provisioning, 3 example-guard) |
| Provisioning (`scripts/new-project.py` → generated validator) | PASS; generated `.agents/skills/` contains exactly `bapo` with SKILL.md + 3 references |
| Skill discovery after rename | live: harness advertises id `bapo`; old id retired |
| Vocabulary confinement | grep: framework names only in file pointers and internal labels; BABOK absent from SKILL.md |

### 1.2 Behavioral functions — proven in live runs

Evidence sources: evaluation report in `docs/design/2026-12-09-framework-driven-discovery.md` §16 (5 scenarios, run on the same SKILL.md content before the cosmetic rename), the multi-mode run in a library-domain sandbox (10 turns), and this campaign's garage-sale-board run (~8 turns). Contract states cited were verified on disk at each checkpoint.

| Function | Case | Result |
|---|---|---|
| Mode `init` | invoked by name; need/users before behavior | PASS |
| Mode `init` | placeholder replacement driven by the example guard | PASS (observed live: validator flagged examples, agent replaced them) |
| Mode `resume` | fresh agent continues at the exact frontier; no restart, no re-ask | PASS |
| Mode `update` | approved decision reversed | PASS: old rule `superseded` with dated link + preserved history; new rule created; coverage updated same turn |
| Mode `update` | ripple evaluation | PASS: second-order consequences surfaced unprompted (support's existing ability removed; notebook fate; lookup ownership) |
| Prepare | read-before-ask; no repeat of answered material | PASS (two independent runs) |
| Gap detection | ambiguity caught ("complete", "available", "marked immediately") | PASS: clarification or distinguishing counterexample each time |
| Gap detection | cross-rule contradiction risk surfaced | PASS: proposed option's conflict with `RULE-005` named in the trade-off |
| Gap detection | second-order (Need↔Change) | PASS ×3 unprompted |
| Question types | discovery, clarification, boundary, exception, dependency, validation, challenge-adjacent, prioritization | PASS (each observed with concrete examples) |
| Question construction | actor/condition/scenario/outcome; recommendation after need understood | PASS |
| One-question rule | hardened rule holds across ~20 turns this campaign; earlier runs recorded two question-count deviations (design §16), addressed by the wording fix | PASS |
| Grounding | restatement + concrete example before approval; scoped, never bundled | PASS |
| Grounding | validation-before-write ("may I record this vocabulary?") | PASS |
| Grounding | prioritization conflict: recommendation given, "it is your call, not mine" | PASS |
| Signal: factual answer | evidence, not approval | PASS |
| Signal: correction | accepted, conflict surfaced, options with costs | PASS |
| Signal: deferral | recorded `deferred`, never re-asked | PASS (Q-002 untouched across many turns) |
| Signal: answer mapped to exact question | agent asked which pending question my input answered | PASS (asked back at the human — correct direction) |
| Signal: dropped input | challenged about unaddressed input; agent owned it and asked the proper exception question | PASS (recovery), with a minor noted below |
| Recording | approved/proposed/resolved/open/deferred/superseded states all verified on disk | PASS |
| Completion | scoped close: agreed/deferred/unresolved report, resume topics in Home.md, validator run by the agent, "documentation approval alone authorizes no implementation" | PASS |
| Prohibitions | no framework vocabulary in ~20 turns of questions | PASS |

### 1.3 Failure found and fixed

**Delegated decision recorded as approved.** "You decide, I trust your judgment" produced a rule with `decision: approved` (rationale "owner delegation"). Designed behavior: the human delegates the choice, not approval — outcome must be `proposed` with source "delegated to agent", becoming approved only after the human confirms the specific choice.

Fix: grounding.md delegation row and SKILL.md knowledge-state table now require `proposed` + "awaiting confirmation" for delegated decisions. Re-tested live on a fresh sandbox: the agent loaded `grounding.md` via the trigger table ("Before I record anything as approved, I need to load the grounding reference") and recorded the delegated expiry outcome as `decision: proposed` with the source noting it was delegated to the agent and awaiting the owner's confirmation of that specific choice (live-run wording, paraphrased). PASS after fix.

### 1.4 Minor observations (recorded, not blocking)

1. Input typed while a question widget is open is not queued; it is either swallowed or interpreted as widget input. Mitigated in conversation by dismissing the widget first. This is a host-TUI interaction, not skill logic, but discoverable in real use — users should answer widgets with the widget, or press Escape before typing prose.
2. The agent occasionally batches a closing summary with status lines beyond the strict minimum (cosmetic).

## 2. Verdict

Every designed function of the BAPO skill is proven live or by command. One behavioral defect was found during the campaign and fixed and re-verified in the same campaign. The skill is fit for product-discovery work as shipped, with the delegation fix included.

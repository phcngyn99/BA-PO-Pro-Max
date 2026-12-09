# Continuous discovery implementation plan

Approved scope: implement the questioning policy discussed with the owner, using a project-local feature worktree, then merge into local develop.

Goal: support incremental discovery throughout a product's lifetime without question quotas or repeated investigation of applicable confirmed knowledge.

Architecture: retain the single workflow skill and its three references. Update the template's maintenance and handoff guidance without changing status schemas or adding runtime machinery.

- [x] Update elicitation with core/follow-up distinctions, information value, burden and adaptive stopping.
- [x] Align grounding and BACCM with scoped reuse and explicit owner decisions.
- [x] Align the skill and template with lifecycle persistence and separate pause/completion outcomes.
- [x] Record research boundaries and evaluation scenarios.
- [x] Run structural validation, existing regression tests and diff review.

Integration: merge the checked feature branch into local develop, as authorized.

Review focus: zero-question changes; contradictory requirements; fatigue with critical gaps; fresh-agent resumption; customer evidence versus owner approval. Numeric heuristics must remain optional, unvalidated defaults.

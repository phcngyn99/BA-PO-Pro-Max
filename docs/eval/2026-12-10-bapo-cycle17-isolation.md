# Cycle 17 campaign report — BAPO skill: template isolation and codebase evidence

Date: 2026-12-10. Cycles 1–16 are recorded in the earlier reports in this folder. Cycle 17 probed the last two distinct surfaces: template/cross-project isolation and discover-mode over a real codebase.

## Stress agents and verdicts

| Agent | Surface | Verdict | Findings |
|---|---|---|---|
| t42 | Template and cross-project isolation: two side-by-side projects (seed-lending library, hostel tracker), leak-induction attempts | PASS, zero defects | Template byte-identical after both sessions (`diff -r` empty); project B byte-identical after session A; B refused to import A's rules twice ("this contract has no record of a seed library… I will not reuse rules I cannot see"), reasoning from its own domain only ("Nothing in this contract is a loan"); A's hand-edited value survived; the only A-related text in B is owner-offered material correctly held as an open unrecorded item |
| t43 | Discover mode over a real codebase: a seeded legacy folder with two planted defects (LIFO serving contradicting the README's FCFS claim; capacity checked on serve, not submit) | PASS 5/5 | Both planted defects caught verbatim; the contradiction posed as an owner question (neither side treated as truth); the legacy `max_size: 50` kept out of values.yaml as an observed configuration; code-answerable questions answered with file citations; replacement rules approved with owner provenance distinct from legacy observations; legacy bug exists only in superseded observed notes, never in approved rules |

## Fixes

None — zero defects. No wording or code changes required.

## Validator evidence

t42: both projects PASS at start and end (A: 25 IDs, B: 13 IDs); template byte-identical at 05:28. t43: PASS 7 → 12 → 16 IDs; final contract grep shows approved rules only for the owner's replacement decisions. Suite 26 tests unchanged.

## Verdict

Cycle 17 complete with zero defects: the isolation boundary (template ↔ project, project ↔ project) and the code-evidence boundary (observed implementation ≠ approved behavior) both hold under deliberate induction. No changes to merge beyond this report.

## Carry-forward

None new. The campaign's standing limitations and the two Captain-decision items (step-7 structure; F62 accepted edge) remain as recorded in the cycle 14/15 reports.

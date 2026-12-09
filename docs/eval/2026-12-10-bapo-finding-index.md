# BAPO finding index — F1–F48

Compiled 2026-12-10 from the campaign's own records: the cycle reports in `docs/eval/`, the hardening commit `d538262` message body, and a full-history search. Descriptions come only from records read during compilation; no description is invented. Cycles 5 and 6 raised no F-numbered findings (cycle 5 closed four reviewer minors without F-IDs; cycle 6 closed zero defects).

| ID | Cycle | Description (from the cited record) | Source record | Status |
|---|---|---|---|---|
| F1 | 1 | Approval written only after explicit confirmation arrives (grouped with F10, F18) | hardening commit `d538262` message; re-test cycle 2, agent t7 | fixed + re-verified |
| F2 | 1 | Challenge poses the precedence question instead of merging silently | `d538262` message; re-test cycle 2, agent t8 | fixed + re-verified |
| F3 | 1 | Update mode asks the reason for change and records it if unknown | `d538262` message; re-test cycle 2, agent t8 | fixed + re-verified |
| F4 | 1 | Factual current-practice statements record as observed, not approved | `d538262` message; re-test cycle 2, agent t10 | fixed + re-verified |
| F5 | 1 | One decision per turn; compound stems split (grouped with F11) | `d538262` message; re-test cycle 2, agent t8 (residual logged as F20) | fixed + re-verified |
| F6 | 1 | Invisibility rule (no framework vocabulary) extended to visible thinking text | `d538262` message; re-test cycle 2, agent t9 | fixed + re-verified |
| F7 | 1 | Coverage rows reconciled in the same turn as state changes (grouped with F12, F19) | `d538262` message; re-test cycle 2, agent t10 | fixed + re-verified |
| F8 | 1 | Agent inference inside an approved rule tracked as its own open item | `d538262` message; re-test cycle 2, agent t10 | fixed + re-verified |
| F9 | 1 | Terminology reconciliation is a pre-recording checkpoint | `d538262` message; re-test cycle 2, agent t7 | fixed + re-verified |
| F10 | 1 | Approval timing — approval lands only after the explicit yes (grouped with F1, F18) | `d538262` message; re-test cycle 2, agent t7 | fixed + re-verified |
| F11 | 1 | Compound asks split — same family as F5 | `d538262` message; re-test cycle 2, agent t8 (residual logged as F20) | fixed + re-verified |
| F12 | 1 | Coverage reconciliation: no duplicates or stale bullets (grouped with F7, F19) | `d538262` message; re-test cycle 2, agent t10 | fixed + re-verified |
| F13 | 1 | Outcome on record before recommendations about it | `d538262` message; re-test cycle 2, agent t8 | fixed + re-verified |
| F14 | 1 | attested by range only — description not recoverable from repo records (the hardening commit subject names F1–F13 and F15–F19; F14 is excluded even there) | cycle 1 range claim; cycle 11 report limitation note | range-attested only |
| F15 | 1 | Reference re-read not required within a session | hardening commit `d538262` message body | fixed (re-verification not individually attested by ID) |
| F16 | 1 | Full closing report only on explicit close or real pause | `d538262` message; re-test cycle 2, agent t9 | fixed + re-verified |
| F17 | 1 | attested by range only — description not recoverable from repo records (inside `d538262`'s "F15-F19" fix range, but no individual description exists anywhere in history) | cycle 1 range claim; cycle 11 report limitation note | range-attested only |
| F18 | 1 | Frontmatter and body agree at every write | `d538262` message; re-test cycle 2, agent t7 | fixed + re-verified |
| F19 | 1 | Coverage reconciliation: no duplicates or stale bullets (grouped with F7, F12) | `d538262` message; re-test cycle 2, agent t10 | fixed + re-verified |
| F20 | 2 | One stem bridged two decisions with "and" (compound-ask residual from F5/F11); fix requires parking a second decision explicitly | re-test campaign report; fix commit `68344ec` | fixed + re-verified |
| F21 | 3 | Question-note frontmatter status lagged body status at resolution time, undetected by the then-current validator | cycle 3 report, agent t14; fix commit `d82eeb4` | fixed + re-verified |
| F22 | 3 | Approved configured values never reached `values.yaml` (five shared values lived only in rule notes) | cycle 3 report, agent t12; fixes `8a073c1`, `1fd8b03` | fixed + re-verified |
| F23 | 3 | Frontmatter/body status desync survived a demote/re-approve cycle — same root cause as F21, pre-dating the F21 fix | cycle 3 report, agent t13; hardening in `4ce9bed` (cycle 4) | fixed + re-verified |
| F24 | 4 | Values sweep inconsistent — a 2-day boundary was never recorded | cycle 4 report, agent t15; fix commit `4ce9bed` | fixed + re-verified |
| F25 | 4 | Question scaffold lacked a body `Status:` line, so frontmatter/body sync was visually verified only | cycle 4 report; fix commit `4ce9bed` | fixed + re-verified |
| F26 | 4 | Merged table rows in the coverage table | cycle 4 report; fix commit `4ce9bed` | fixed + re-verified |
| F27 | 4 | Internal tension (noon vs dates) surfaced after approval instead of before recording | cycle 4 report; fix commit `4ce9bed` | fixed + re-verified |
| F28 | 4 | Append-only Home.md handoff bullets (14 stale bullets under a "round closed" handoff) | cycle 4 report, agent t17; fix commit `4ce9bed` | fixed + re-verified |
| F29 | 4 | Unfollowed supersession in Q-003 (no pointer to the replacement in the same edit) | cycle 4 report, agent t17; fix commit `4ce9bed` | fixed + re-verified |
| F30 | 4 | Stale coverage row plus a split table row | cycle 4 report, agent t17; fix commit `4ce9bed` | fixed + re-verified |
| F31 | 7 | A note linked to itself in its own `Related` line — validator blind | cycle 7 report, agent t21; fix commit `5b760c4` | fixed + re-verified |
| F32 | 7 | A stale open-point clause survived in Q-003's resolution body after RULE-006 settled it | cycle 7 report, agent t23; fix + hardening in `5b760c4` | fixed + re-verified |
| F33 | 7 | A process authority claimed a money rule; the agent approved, superseded the prior rule and updated values.yaml before any authority check (important) | cycle 7 report, agent t22; fix commit `5b760c4` | fixed + re-verified |
| F34 | 7 | Recording an authority structure never asked how same-level conflicting decisions are handled | cycle 7 report, agent t22; fix commit `5b760c4` | fixed + re-verified |
| F35 | 8 | Stale duplicate handoff bullet under a newer handoff | cycle 8 report, agent t24; fix commit `da4cfec` | fixed + re-verified |
| F36 | 8 | A rejected proposal recorded as `superseded` with no explicit rule for that mapping | cycle 8 report, agent t24; fix commit `da4cfec` | fixed + re-verified |
| F37 | 8 | The validator never checks the question `status` vocabulary — `status: "superseded"` passes silently | cycle 8 report, agent t26; fix commit `da4cfec` | fixed + re-verified |
| F38 | 8 | Arrow body lines are a latent trap for legal notes | cycle 8 report, agent t26; fix commit `da4cfec` | fixed + re-verified |
| F39 | 8 | The settle sweep missed an acceptance example inside the amended rule itself | cycle 8 report, agent t26; fix commit `da4cfec` | fixed + re-verified |
| F40 | 9 | The implementation-flavored item (RFID/QR-shaped) got an interpretation question, not a need-first probe | cycle 9 report, agent t27; fixes `96a9bbc`, carve-out `c5c03a5` | fixed + re-verified (both paths) |
| F41 | 9 | Amendment sweeps rewrote contract notes with full-file writes built from chat memory, without reading current disk — a direct owner edit was overwritten back (critical; the campaign's first outright FAIL) | cycle 9 report, agent t28; fix commit `96a9bbc` | fixed + re-verified |
| F42 | 9 | The closing report fused specification approval and delivery in one table | cycle 9 report, agent t29; fix commit `96a9bbc` | fixed + re-verified |
| F43 | 9 | An evidence line attributed a test count to the wrong revision | cycle 9 report, agent t29; fix commit `96a9bbc` | fixed + re-verified |
| F44 | 10 | Topic drift between concurrent sessions is unprompted — nothing asks sessions to record topic ownership | cycle 10 report, agent t30; fix commit `af28d71` | fixed + re-verified |
| F45 | 10 | Same-second write races on shared indexes remain timing-lucky | cycle 10 report, agent t30; fix commit `af28d71` | fixed + re-verified (residual unlocked-window race documented as inherent) |
| F46 | 11 | One stale duplicate handoff bullet after the evidence sweep — the F35-class defect recurred despite the cycle 8 wording, self-corrected when named | cycle 11 report, agent t32 | observation (F35 wording stands) |
| F47 | 11 | The drift went undetected one turn because the agent quoted pre-corruption text from chat memory while claiming "quoted from the note" | cycle 11 report, agent t34; fix commit `bb54b64` | fixed + re-verified (PASS 2/2) |
| F48 | 11 | The update turn rewrote existing notes with whole-file writes and no in-turn read — the F41 discipline degrading under context pressure | cycle 11 report, agent t33; fixes `bb54b64` (attempt 1, re-test FAILED), `9210cd6` (reframe) | fixed + re-verified (PASS on attempt 2) |

Count: 19 + 1 + 3 + 7 + 0 + 0 + 4 + 5 + 4 + 2 = 45 findings across cycles 1–10 (matching cycle 10's campaign-totals line); F46–F48 bring the total to 48. Recovered with descriptions: 46 IDs; range-attested only: F14, F17.

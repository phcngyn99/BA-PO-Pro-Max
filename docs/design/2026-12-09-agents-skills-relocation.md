# Design: relocate the product-contract skill to `.agents/skills/`

Date: 2026-12-09
Status: approved (Captain confirmed the understanding lock and both design sections)

## Understanding summary

- **What:** Move the product-contract skill from `contract-template/skills/product-contract/SKILL.md` to a template-root `.agents/skills/product-contract/SKILL.md`, add `scripts/new-project.py` that provisions a new project (contract copy + root skill + AGENTS.md pointer) in one command, and add a root `CHANGELOG.md`.
- **Why:** `.agents/skills/` is an auto-discovery path for OpenCode (and other agents honoring the standard), so the skill loads without being installed or manually pointed at; the install script removes error-prone multi-step README setup.
- **Who:** The maintainer and future template adopters.
- **Constraints:** exactly one authoritative skill copy; Python 3 stdlib only; no user-specific paths or secrets; every cross-reference updated; validator must pass after each change.
- **Non-goals:** no behavior change to the interview workflow itself; no OpenCode-specific `opencode.jsonc` shipped in the template; no rename of IDs or notes.

## Key facts driving the design

- OpenCode skill discovery scans `.opencode/skills`, `.claude/skills`, `.agents/skills` from the current directory upward to the filesystem root. A skill inside `contract/` is never discovered from a project root session.
- `contract-template/scripts/validate.py` resolves wikilinks only within the vault root, and Obsidian wikilinks cannot target files outside a vault, so the in-vault link to the skill becomes a plain Markdown link with a relative path.
- The previous rule "keep one authoritative workflow skill inside contract-template/skills/product-contract/" is amended by this decision to "inside `.agents/skills/product-contract/`" (Captain's choice, 2026-12-09).

## Decision log

| Decision | Alternatives considered | Why chosen |
|---|---|---|
| Skill lives at project-root `.agents/skills/product-contract/` | thin stub at root; symlink at root; keep current placement | single authoritative copy, genuinely auto-discovered, no symlink fragility |
| Install script delivers both artifacts | two manual copy steps; cloneable starter repo | least error-prone for adopters without adding a new adoption model |
| Script in Python 3 stdlib at `scripts/new-project.py` | bash script | consistent with existing `validate.py`, cross-platform, testable with stdlib `unittest` |
| In-vault links to the skill become plain Markdown links | keep wikilinks with vault-external target | Obsidian wikilinks cannot resolve outside a vault; validator would flag them broken |
| Pointer marker-based append to existing `AGENTS.md` | overwrite; skip silently | preserves human content, idempotent |
| Changelog in Keep a Changelog 1.1, entry `Unreleased` | versioned entry | no release process exists yet in this repo |

## Final design

New template-repo layout:

```text
BA-PO-Pro-Max/
├── AGENTS.md                    (rules updated)
├── CHANGELOG.md                 (new)
├── README.md                    (updated)
├── .agents/
│   └── skills/
│       └── product-contract/
│           └── SKILL.md         (moved; self-reference updated)
├── scripts/
│   └── new-project.py           (new; stdlib only)
├── tests/
│   └── test_new_project.py      (new; stdlib unittest)
└── contract-template/
    ├── AGENTS.md                (pointer retargeted)
    ├── Home.md                  (skill link retargeted)
    └── ... (skills/ removed)
```

`scripts/new-project.py <target-dir>` behavior:

1. Resolve `contract-template/` and `.agents/` relative to the script location.
2. Refuse when `<target>/contract/` or `<target>/.agents/skills/product-contract/` already exists.
3. Copy both trees, ignoring `.DS_Store` and `__pycache__`.
4. Append the pointer block to an existing `<target>/AGENTS.md` only when the marker string is absent; create the file otherwise.
5. Support `--dry-run`; never interactive.

Generated project layout after running the script:

```text
<target>/
├── AGENTS.md                    (pointer written or appended)
├── .agents/skills/product-contract/SKILL.md
└── contract/                    (full template copy, validator included)
```

Adoption remains possible without the script: manual copy of both trees plus the pointer, documented in README as the fallback.

Risks accepted: agents working inside this template repository will also see the skill advertised (the skill's own instructions handle a missing `contract/`); adopters of older template copies are unaffected; only new-project setup changes.

# Agents skills relocation Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Make the product-contract skill auto-discoverable at project-root `.agents/skills/product-contract/`, deliver it with a one-command install script, and record the change in a changelog.

**Architecture:** Move the single skill file out of the contract vault to the template root, retarget six reference sites, add a stdlib-only Python provisioning script with unittest coverage, and document everything in README and a Keep a Changelog file.

**Tech Stack:** Python 3 stdlib (shutil, argparse, pathlib, unittest), Ruby YAML (existing validator), git.

Design doc: `docs/design/2026-12-09-agents-skills-relocation.md` (same branch).

---

### Task 1: Move the skill and update its self-reference

**Files:**
- Move: `contract-template/skills/product-contract/SKILL.md` → `.agents/skills/product-contract/SKILL.md`
- Modify: `.agents/skills/product-contract/SKILL.md` line 8

**Step 1: Move the file**

```bash
mkdir -p .agents/skills/product-contract
git mv contract-template/skills/product-contract/SKILL.md .agents/skills/product-contract/SKILL.md
rmdir contract-template/skills/product-contract contract-template/skills
```

**Step 2: Update the self-reference inside SKILL.md**

Replace:

```markdown
This skill lives inside the contract it supports. Read `../../AGENTS.md` relative to this file, then `../../Home.md` and relevant ID notes. Those documents govern authority and maintenance; this workflow does not override them.
```

with:

```markdown
This skill supports a product contract. Read `contract/AGENTS.md` at the project root, then `contract/Home.md` and relevant ID notes. Those documents govern authority and maintenance; this workflow does not override them. When no `contract/` folder exists yet, follow the start-or-resume rules below to create one from the template.
```

**Step 3: Verify the template validator still passes**

Run: `python3 contract-template/scripts/validate.py`
Expected: `PASS: 7 unique specification IDs; ...`

**Step 4: Commit**

```bash
git add -A && git commit -m "refactor: move product-contract skill to .agents/skills/"
```

### Task 2: Retarget in-vault references

**Files:**
- Modify: `contract-template/AGENTS.md` lines 7, 9, 10
- Modify: `contract-template/Home.md` line 29

**Step 1: contract-template/AGENTS.md, line 7** — replace `[the product-contract skill](skills/product-contract/SKILL.md)` with `[the product-contract skill](../.agents/skills/product-contract/SKILL.md)`.

**Step 2: contract-template/AGENTS.md, line 9** — replace "read the template's AGENTS.md and local skill to initialize it safely" with "read the template's AGENTS.md and the project-root skill at `.agents/skills/product-contract/SKILL.md` to initialize it safely".

**Step 3: contract-template/AGENTS.md, line 10** — replace the whole bullet with:

```markdown
- Agents discover the skill automatically from the project root `.agents/skills/` path where the host supports it (for example OpenCode); otherwise it is loaded explicitly through this instruction.
```

**Step 4: contract-template/Home.md, line 29** — replace the wikilink:

```markdown
See [[skills/product-contract/SKILL|Product contract discussion skill]].
```

with a plain Markdown link (wikilinks cannot target files outside the vault):

```markdown
See the [Product contract discussion skill](../.agents/skills/product-contract/SKILL.md).
```

**Step 5: Validate and commit**

Run: `python3 contract-template/scripts/validate.py`
Expected: PASS

```bash
git add -A && git commit -m "docs: retarget contract references to root .agents skill"
```

### Task 3: Update repository-level rules

**Files:**
- Modify: `AGENTS.md` lines 5, 9

**Step 1: Line 5** — replace `contract-template/skills/product-contract/SKILL.md` with `.agents/skills/product-contract/SKILL.md`.

**Step 2: Line 9** — replace the bullet with:

```markdown
- Keep one authoritative workflow skill inside .agents/skills/product-contract/. Do not maintain a second installed copy here.
```

**Step 3: Commit**

```bash
git add AGENTS.md && git commit -m "docs: update repository rules for skill relocation"
```

### Task 4: Install script, test-first

**Files:**
- Create: `tests/test_new_project.py`
- Create: `scripts/new-project.py`

**Step 1: Write the failing tests** (`tests/test_new_project.py`, stdlib unittest, run from repo root):

Coverage required, one test each:

1. `test_creates_contract_and_skill` — run the script's main against an empty temp dir; assert `contract/Home.md` and `.agents/skills/product-contract/SKILL.md` exist, `.obsidian/workspace.json`-style junk (`.DS_Store`) is absent.
2. ` test_writes_pointer_agents_md` — assert the created `AGENTS.md` contains both `contract/AGENTS.md` and `.agents/skills/product-contract/SKILL.md`.
3. `test_appends_pointer_without_duplicates` — pre-create `AGENTS.md` containing `# My Project` plus an unrelated line; run script; assert the original lines survive and the pointer block appears exactly once (count occurrences of the marker).
4. `test_refuses_existing_contract` — pre-create `contract/` containing a file; run script expecting SystemExit with nonzero code; assert the pre-existing file is untouched.
5. `test_dry_run_changes_nothing` — with `--dry-run`, assert neither `contract/` nor `.agents/` exists afterwards.

Invoke the script via `subprocess.run([sys.executable, "scripts/new-project.py", target, ...], cwd=repo_root)` so tests exercise the real CLI.

**Step 2: Run tests, verify they fail**

Run: `python3 -m unittest discover -s tests -v`
Expected: all FAIL / errors (script does not exist).

**Step 3: Write `scripts/new-project.py`**

Requirements: argparse (`target` positional, `--dry-run` flag); resolve template dirs relative to `Path(__file__).resolve().parent.parent`; refuse existing targets with a clear message and exit code 1; `shutil.copytree(src, dst, ignore=shutil.ignore_patterns('.DS_Store', '__pycache__'))`; pointer block:

```text
For product definition and requirement changes, read contract/AGENTS.md
and follow the project-root skill at .agents/skills/product-contract/SKILL.md.
For development or testing, read the relevant approved contract notes;
do not restart full brainstorming.
```

Marker string for idempotence: `.agents/skills/product-contract/SKILL.md`. Dry-run prints planned actions and copies nothing. Print created layout and the validation command `python3 contract/scripts/validate.py` on success.

**Step 4: Run tests, verify pass**

Run: `python3 -m unittest discover -s tests -v`
Expected: 5 tests PASS.

**Step 5: Commit**

```bash
git add scripts/new-project.py tests/test_new_project.py && git commit -m "feat: add new-project provisioning script with tests"
```

### Task 5: Update README

**Files:**
- Modify: `README.md` (sections "Use in a new project" and "Repository layout")

**Step 1: Rewrite "Use in a new project"** to lead with:

```bash
python3 scripts/new-project.py /path/to/your-project
```

Keep a manual fallback subsection: copy `contract-template/` to `contract/`, copy `.agents/` to the project root, add the pointer block to the project's `AGENTS.md` (marker: the skill path line).

**Step 2: Update the layout tree** to include `.agents/skills/product-contract/SKILL.md`, `scripts/new-project.py`, `tests/`, `CHANGELOG.md`, and remove `skills/` from the `contract-template/` subtree.

**Step 3: Validate, commit**

Run: `python3 contract-template/scripts/validate.py` (expected PASS)

```bash
git add README.md && git commit -m "docs: one-command project setup in README"
```

### Task 6: Changelog

**Files:**
- Create: `CHANGELOG.md`

**Step 1: Write** Keep a Changelog 1.1 header and an `## [Unreleased]` section:

- **Added:** `scripts/new-project.py` provisioning script with unittest coverage; root `CHANGELOG.md`.
- **Changed:** product-contract skill relocated to `.agents/skills/product-contract/` for automatic agent discovery; README setup instructions reduced to one command with a manual fallback.
- **Removed:** `contract-template/skills/` (the skill no longer lives inside the contract vault).

**Step 2: Commit**

```bash
git add CHANGELOG.md && git commit -m "docs: add changelog"
```

### Task 7: End-to-end verification

**Step 1: Provision a scratch project**

```bash
python3 scripts/new-project.py /tmp/ba-po-e2e && python3 /tmp/ba-po-e2e/contract/scripts/validate.py
```

Expected: PASS line for the generated project; skill file exists at `/tmp/ba-po-e2e/.agents/skills/product-contract/SKILL.md`; run the script a second time and confirm the refusal message and exit code 1; run with `--dry-run` into a second scratch dir and confirm nothing is created.

**Step 2: Full-suite check**

```bash
python3 -m unittest discover -s tests -v && python3 contract-template/scripts/validate.py && git status --short
```

Expected: 5 tests PASS, validator PASS, clean working tree.

**Step 3: Commit any fixes discovered here; if the tree is already clean, no commit is needed.**

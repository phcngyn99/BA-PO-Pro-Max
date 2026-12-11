#!/usr/bin/env python3
"""Provision a new product project from this template.

Usage: new-project.py TARGET [--dry-run]

Copies contract-template/ to <target>/contract/ and .agents/ to
<target>/.agents/, then points <target>/AGENTS.md at both.
"""
import argparse
import shutil
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
TEMPLATE_CONTRACT = REPO_ROOT / "contract-template"
TEMPLATE_AGENTS = REPO_ROOT / ".agents"
IGNORE = shutil.ignore_patterns(".DS_Store", "__pycache__")

POINTER = """
For product definition and requirement changes, read contract/AGENTS.md
and follow the project-root skill at .agents/skills/bapo/SKILL.md.
For development or testing, read the relevant approved contract notes;
do not restart full brainstorming. Re-read the affected notes from disk
in the same turn as your first implementation edit; an earlier read in
this session does not ground the work.
"""


def refuse(reason: str) -> None:
    print(f"Refusing: {reason}", file=sys.stderr)
    print("Nothing was changed.", file=sys.stderr)
    sys.exit(1)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.strip())
    parser.add_argument("target", help="New project directory to create")
    parser.add_argument("--dry-run", action="store_true", help="Print planned actions only")
    args = parser.parse_args()

    target = Path(args.target).resolve()
    contract_dst = target / "contract"
    agents_dst = target / ".agents"

    if target.exists() and not target.is_dir():
        refuse(f"{target} exists and is not a directory")
    if contract_dst.exists():
        refuse(f"{contract_dst} already exists")
    if agents_dst.exists():
        refuse(f"{agents_dst} already exists")

    agents_md = target / "AGENTS.md"
    MARKER = "bapo/SKILL.md"
    if agents_md.exists():
        existing = agents_md.read_text(encoding="utf-8")
        if MARKER in existing:
            pointer_state = "already-present"
        else:
            pointer_state = "append"
    else:
        pointer_state = "create"
        existing = None

    if args.dry_run:
        print(f"Would create {contract_dst} (from {TEMPLATE_CONTRACT})")
        print(f"Would create {agents_dst} (from {TEMPLATE_AGENTS})")
        if pointer_state == "append":
            print(f"Would append pointer to {agents_md}")
        elif pointer_state == "create":
            print(f"Would create {agents_md}")
        else:
            print(f"Pointer already present in {agents_md}")
        return

    target.mkdir(parents=True, exist_ok=True)
    shutil.copytree(TEMPLATE_CONTRACT, contract_dst, ignore=IGNORE)
    shutil.copytree(TEMPLATE_AGENTS, agents_dst, ignore=IGNORE)

    if pointer_state == "append":
        with agents_md.open("a", encoding="utf-8") as f:
            f.write(POINTER)
        print(f"Appended pointer to {agents_md}")
    elif pointer_state == "create":
        agents_md.write_text(POINTER.lstrip(), encoding="utf-8")
        print(f"Created {agents_md}")
    else:
        print(f"Pointer already present in {agents_md}")

    print(f"Created {contract_dst}")
    print(f"Created {agents_dst}")
    print("Next: validate with  python3 contract/scripts/validate.py")


if __name__ == "__main__":
    main()

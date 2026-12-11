#!/usr/bin/env python3
"""BAPO project tooling — provision and update BAPO projects from this source repository.

Usage:
  bapo.py new TARGET [--dry-run]           Provision a new project.
  bapo.py update TARGET [--check] [--force]  Refresh an existing project's skill copy.

new copies contract-template/ to <TARGET>/contract/, .agents/ to <TARGET>/.agents/,
then points <TARGET>/AGENTS.md at both.

update copies .agents/skills/bapo/ from this repository into
<TARGET>/.agents/skills/bapo/ so provisioned projects track the tagged skill
version. Preflight checks, in order:

- prints the source version (nearest tag or untyped HEAD);
- refuses when the source repository has uncommitted changes (--force overrides);
- refuses when a target skill file differs from the source and was modified
  in the last 5 minutes — an agent session may be mid-edit (--force overrides);
- refuses when a target file contains content the source does not have (or
  adds a file the source lacks) — local customizations (--force overrides).

--check reports the plan and writes nothing. On a real update, the previous
skill copy is backed up to <TARGET>/.agents/skills/.bapo-prev/ before the
overwrite. The target's contract/ is never touched; when it exists, its
structural validator runs afterwards as a read-only confirmation.
"""
import argparse
import shutil
import subprocess
import sys
import time
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
TEMPLATE_CONTRACT = REPO_ROOT / "contract-template"
TEMPLATE_AGENTS = REPO_ROOT / ".agents"
SOURCE_SKILL = REPO_ROOT / ".agents" / "skills" / "bapo"
IGNORE = shutil.ignore_patterns(".DS_Store", "__pycache__")

POINTER = """
For product definition and requirement changes, read contract/AGENTS.md
and follow the project-root skill at .agents/skills/bapo/SKILL.md.
For development or testing, read the relevant approved contract notes;
do not restart full brainstorming. Re-read the affected notes from disk
in the same turn as your first implementation edit; an earlier read in
this session does not ground the work.
"""

MARKER = "bapo/SKILL.md"


def refuse(reason: str) -> None:
    print(f"Refusing: {reason}", file=sys.stderr)
    print("Nothing was changed.", file=sys.stderr)
    sys.exit(1)


def source_version() -> str:
    try:
        describe = subprocess.run(
            ["git", "-C", str(REPO_ROOT), "describe", "--tags"],
            capture_output=True, text=True,
        )
        if describe.returncode == 0:
            return describe.stdout.strip()
        head = subprocess.run(
            ["git", "-C", str(REPO_ROOT), "rev-parse", "--short", "HEAD"],
            capture_output=True, text=True,
        )
        return f"untagged {head.stdout.strip()}" if head.returncode == 0 else "unknown"
    except OSError:
        return "unknown"


def source_is_dirty() -> bool:
    result = subprocess.run(
        ["git", "-C", str(REPO_ROOT), "status", "--porcelain"],
        capture_output=True, text=True,
    )
    return result.returncode == 0 and bool(result.stdout.strip())


def differing_files(target: Path) -> list[Path]:
    return [
        path.relative_to(target)
        for path in sorted(target.rglob("*"))
        if path.is_file()
        and path.name != ".DS_Store"
        and (not (SOURCE_SKILL / path.relative_to(target)).exists()
             or path.read_bytes() != (SOURCE_SKILL / path.relative_to(target)).read_bytes())
    ]



def cmd_new(args: argparse.Namespace) -> None:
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
    if agents_md.exists():
        existing = agents_md.read_text(encoding="utf-8")
        pointer_state = "already-present" if MARKER in existing else "append"
    else:
        pointer_state = "create"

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


def local_customizations(target: Path) -> list[str]:
    """Files whose content the source does not fully contain."""
    flagged = []
    for path in sorted(target.rglob("*")):
        if not path.is_file() or path.name == ".DS_Store":
            continue
        rel = path.relative_to(target)
        source_file = SOURCE_SKILL / rel
        if not source_file.exists():
            flagged.append(f"{rel} (file does not exist in the source)")
            continue
        if path.read_bytes() == source_file.read_bytes():
            continue
        source_lines = set(source_file.read_text(encoding="utf-8").splitlines())
        target_lines = path.read_text(encoding="utf-8").splitlines()
        extra = [line for line in target_lines if line.strip() and line not in source_lines]
        if extra:
            preview = "; ".join(extra[:2])
            flagged.append(f"{rel} ({len(extra)} line(s) not in source, e.g. {preview})")
    return flagged


def cmd_update(args: argparse.Namespace) -> None:
    if not SOURCE_SKILL.is_dir():
        refuse(f"source skill not found at {SOURCE_SKILL}")

    version = source_version()
    print(f"Source version: {version}")

    if not args.force and source_is_dirty():
        refuse(
            "the source repository has uncommitted changes — you would ship "
            "uncommitted state; commit and push (or tag) first, or pass --force"
        )

    project = Path(args.target).resolve()
    target = project / ".agents" / "skills" / "bapo"
    if not target.is_dir():
        refuse(f"{target} does not exist — provision first with: bapo.py new {args.target}")

    changed = differing_files(target)
    if not args.force and changed:
        recent = [
            rel for rel in changed
            if time.time() - (project / ".agents" / "skills" / "bapo" / rel).stat().st_mtime < 300
        ]
        if recent:
            names = ", ".join(str(rel) for rel in recent[:3])
            refuse(
                f"{names} modified within the last 5 minutes — an agent session "
                "may be mid-edit; pass --force to override"
            )

    flagged = local_customizations(target)
    if flagged:
        print("Local customizations detected (content the source lacks):")
        for item in flagged:
            print(f"  - {item}")
        if not args.force:
            refuse("overwriting would lose them; pass --force to overwrite deliberately")
        print("--force given: they will be overwritten.")

    if args.check:
        print(f"Check only. {target} would be refreshed from {SOURCE_SKILL} ({version}).")
        return

    backup = project / ".agents" / "skills" / ".bapo-prev"
    if backup.exists():
        shutil.rmtree(backup)
    shutil.copytree(target, backup, ignore=IGNORE)
    print(f"Previous skill copy backed up to {backup}.")

    shutil.copytree(SOURCE_SKILL, target, dirs_exist_ok=True, ignore=IGNORE)
    print(f"Updated {target} from the source repository ({version}).")

    contract = target.parent.parent.parent / "contract"
    validator = contract / "scripts" / "validate.py"
    if validator.is_file():
        result = subprocess.run(
            [sys.executable, str(validator)],
            cwd=contract, capture_output=True, text=True,
        )
        output = (result.stdout + result.stderr).strip()
        print(f"Contract validator: {output.splitlines()[-1] if output else result.returncode}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.strip())
    sub = parser.add_subparsers(dest="command", required=True)

    p_new = sub.add_parser("new", help="Provision a new project")
    p_new.add_argument("target", help="New project directory to create")
    p_new.add_argument("--dry-run", action="store_true", help="Print planned actions only")
    p_new.set_defaults(func=cmd_new)

    p_update = sub.add_parser("update", help="Refresh an existing project's skill copy")
    p_update.add_argument("target", help="Provisioned project directory")
    p_update.add_argument("--check", action="store_true", help="Report the plan; write nothing")
    p_update.add_argument("--force", action="store_true", help="Overwrite local customizations")
    p_update.set_defaults(func=cmd_update)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Update an existing project's BAPO skill copy from this source repository.

Usage: update-skill.py TARGET [--check] [--force]

Copies .agents/skills/bapo/ from this repository into
<TARGET>/.agents/skills/bapo/ so provisioned projects track the tagged
skill version. Safety rules:

- A target file is treated as locally customized when it contains content
  that the source does not have (or adds a file the source lacks). The
  update refuses in that case; --force overwrites deliberately.
- --check reports the plan and writes nothing.
- The target's contract/ is never touched. When it exists, its structural
  validator runs afterwards as a read-only confirmation.
"""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SOURCE_SKILL = REPO_ROOT / ".agents" / "skills" / "bapo"
IGNORE = shutil.ignore_patterns(".DS_Store", "__pycache__")


def refuse(reason: str) -> None:
    print(f"Refusing: {reason}", file=sys.stderr)
    print("Nothing was changed.", file=sys.stderr)
    sys.exit(1)


def local_customizations(target: Path) -> list[str]:
    """Files whose content the source does not fully contain."""
    flagged = []
    for path in sorted(target.rglob("*")):
        if not path.is_file() or path.name in {".DS_Store"}:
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


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.strip())
    parser.add_argument("target", help="Provisioned project directory")
    parser.add_argument("--check", action="store_true", help="Report the plan; write nothing")
    parser.add_argument("--force", action="store_true", help="Overwrite local customizations")
    args = parser.parse_args()

    if not SOURCE_SKILL.is_dir():
        refuse(f"source skill not found at {SOURCE_SKILL}")

    target = Path(args.target).resolve() / ".agents" / "skills" / "bapo"
    if not target.is_dir():
        refuse(f"{target} does not exist — provision first with scripts/new-project.py")

    flagged = local_customizations(target)
    if flagged:
        print("Local customizations detected (content the source lacks):")
        for item in flagged:
            print(f"  - {item}")
        if not args.force:
            refuse("overwriting would lose them; pass --force to overwrite deliberately")
        print("--force given: they will be overwritten.")

    if args.check:
        print(f"Check only. {target} would be refreshed from {SOURCE_SKILL}.")
        return

    shutil.copytree(SOURCE_SKILL, target, dirs_exist_ok=True, ignore=IGNORE)
    print(f"Updated {target} from the source repository.")

    contract = target.parent.parent.parent / "contract"
    validator = contract / "scripts" / "validate.py"
    if validator.is_file():
        result = subprocess.run(
            [sys.executable, str(validator)],
            cwd=contract, capture_output=True, text=True,
        )
        output = (result.stdout + result.stderr).strip()
        print(f"Contract validator: {output.splitlines()[-1] if output else result.returncode}")


if __name__ == "__main__":
    main()

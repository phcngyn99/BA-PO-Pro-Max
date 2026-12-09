"""Tests for scripts/new-project.py. Run from the repo root:
python3 -m unittest discover -s tests -v
"""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPT = REPO_ROOT / "scripts" / "new-project.py"
MARKER = ".agents/skills/product-contract/SKILL.md"


def run_script(target, *args):
    return subprocess.run(
        [sys.executable, "scripts/new-project.py", str(target), *args],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )


class NewProjectTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="new-project-test-"))
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def test_creates_contract_and_skill(self):
        result = run_script(self.tmp)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue((self.tmp / "contract" / "Home.md").is_file())
        self.assertTrue(
            (self.tmp / ".agents" / "skills" / "product-contract" / "SKILL.md").is_file()
        )
        junk = [p.name for p in self.tmp.rglob(".DS_Store")]
        self.assertEqual(junk, [])

    def test_writes_pointer_agents_md(self):
        result = run_script(self.tmp)
        self.assertEqual(result.returncode, 0, result.stderr)
        agents_md = (self.tmp / "AGENTS.md").read_text()
        self.assertIn("contract/AGENTS.md", agents_md)
        self.assertIn(MARKER, agents_md)

    def test_appends_pointer_without_duplicates(self):
        # Scenario A: AGENTS.md exists without the marker -> pointer appended once.
        agents_md = self.tmp / "AGENTS.md"
        agents_md.write_text("# My Project\nSome unrelated line\n")
        result = run_script(self.tmp)
        self.assertEqual(result.returncode, 0, result.stderr)
        text = agents_md.read_text()
        self.assertIn("# My Project", text)
        self.assertIn("Some unrelated line", text)
        self.assertEqual(text.count(MARKER), 1)

        # Scenario B: AGENTS.md already contains the marker -> left byte-identical.
        tmp_b = Path(tempfile.mkdtemp(prefix="new-project-test-"))
        self.addCleanup(shutil.rmtree, tmp_b, ignore_errors=True)
        agents_md_b = tmp_b / "AGENTS.md"
        original = "# My Project\nSkill pointer: .agents/skills/product-contract/SKILL.md\n"
        agents_md_b.write_text(original)
        result = run_script(tmp_b)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(agents_md_b.read_bytes(), original.encode())

    def test_refuses_existing_contract(self):
        contract = self.tmp / "contract"
        contract.mkdir()
        existing = contract / "Home.md"
        existing.write_text("pre-existing content\n")
        result = run_script(self.tmp)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(existing.read_text(), "pre-existing content\n")

        # A target that exists as a FILE is refused too, with nothing changed.
        target_file = self.tmp / "not-a-dir"
        target_file.write_text("i am a file\n")
        result = run_script(target_file)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(target_file.read_text(), "i am a file\n")
        self.assertIn("Refusing:", result.stderr)

    def test_dry_run_changes_nothing(self):
        result = run_script(self.tmp, "--dry-run")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse((self.tmp / "contract").exists())
        self.assertFalse((self.tmp / ".agents").exists())
        self.assertFalse((self.tmp / "AGENTS.md").exists())


if __name__ == "__main__":
    unittest.main()

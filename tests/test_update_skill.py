import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SCRIPT = REPO / "scripts" / "update-skill.py"
SOURCE_SKILL = REPO / ".agents" / "skills" / "bapo"


def run(*args):
    return subprocess.run(
        [sys.executable, str(SCRIPT), *map(str, args)],
        capture_output=True, text=True,
    )


class UpdateSkillTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="update-skill-test-"))
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        (self.tmp / ".agents" / "skills").mkdir(parents=True)
        shutil.copytree(SOURCE_SKILL, self.tmp / ".agents" / "skills" / "bapo")

    def make_stale(self):
        skill = self.tmp / ".agents" / "skills" / "bapo" / "SKILL.md"
        text = skill.read_text(encoding="utf-8")
        skill.write_text(text.replace("## Modes\n", ""), encoding="utf-8")

    def test_refreshes_stale_copy(self):
        self.make_stale()
        result = run(self.tmp)
        self.assertEqual(result.returncode, 0, result.stderr)
        installed = self.tmp / ".agents" / "skills" / "bapo" / "SKILL.md"
        self.assertEqual(
            installed.read_text(encoding="utf-8"),
            (SOURCE_SKILL / "SKILL.md").read_text(encoding="utf-8"),
        )

    def test_check_writes_nothing(self):
        self.make_stale()
        result = run(self.tmp, "--check")
        self.assertEqual(result.returncode, 0, result.stderr)
        skill = self.tmp / ".agents" / "skills" / "bapo" / "SKILL.md"
        self.assertNotIn("## Modes\n", skill.read_text(encoding="utf-8"))

    def test_refuses_local_customization(self):
        skill = self.tmp / ".agents" / "skills" / "bapo" / "SKILL.md"
        skill.write_text(
            skill.read_text(encoding="utf-8") + "\n## Local rule\nDo it my way.\n",
            encoding="utf-8",
        )
        result = run(self.tmp)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("my way", skill.read_text(encoding="utf-8"))
        forced = run(self.tmp, "--force")
        self.assertEqual(forced.returncode, 0, forced.stderr)
        self.assertNotIn("my way", skill.read_text(encoding="utf-8"))

    def test_refuses_missing_skill(self):
        empty = Path(tempfile.mkdtemp(prefix="update-skill-empty-"))
        self.addCleanup(shutil.rmtree, empty, ignore_errors=True)
        result = run(empty)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("new-project", result.stderr)


if __name__ == "__main__":
    unittest.main()

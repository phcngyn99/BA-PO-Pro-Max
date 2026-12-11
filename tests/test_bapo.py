"""Tests for scripts/bapo.py (new + update). Run from the repo root:
python3 -m unittest discover -s tests -v
"""
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPT = REPO_ROOT / "scripts" / "bapo.py"
SOURCE_SKILL = REPO_ROOT / ".agents" / "skills" / "bapo"
MARKER = ".agents/skills/bapo/SKILL.md"


def run_bapo(*args):
    return subprocess.run(
        [sys.executable, "scripts/bapo.py", *map(str, args)],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )


class NewTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="bapo-new-test-"))
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def test_creates_contract_and_skill(self):
        result = run_bapo("new", self.tmp)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue((self.tmp / "contract" / "Home.md").is_file())
        self.assertTrue((self.tmp / ".agents" / "skills" / "bapo" / "SKILL.md").is_file())
        junk = [p.name for p in self.tmp.rglob(".DS_Store")]
        self.assertEqual(junk, [])

    def test_writes_pointer_agents_md(self):
        result = run_bapo("new", self.tmp)
        self.assertEqual(result.returncode, 0, result.stderr)
        agents_md = (self.tmp / "AGENTS.md").read_text()
        self.assertIn("contract/AGENTS.md", agents_md)
        self.assertIn(MARKER, agents_md)

    def test_appends_pointer_without_duplicates(self):
        agents_md = self.tmp / "AGENTS.md"
        agents_md.write_text("# My Project\nSome unrelated line\n")
        result = run_bapo("new", self.tmp)
        self.assertEqual(result.returncode, 0, result.stderr)
        text = agents_md.read_text()
        self.assertIn("# My Project", text)
        self.assertIn("Some unrelated line", text)
        self.assertEqual(text.count(MARKER), 1)

        tmp_b = Path(tempfile.mkdtemp(prefix="bapo-new-test-"))
        self.addCleanup(shutil.rmtree, tmp_b, ignore_errors=True)
        agents_md_b = tmp_b / "AGENTS.md"
        original = "# My Project\nSkill pointer: .agents/skills/bapo/SKILL.md\n"
        agents_md_b.write_text(original)
        result = run_bapo("new", tmp_b)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(agents_md_b.read_bytes(), original.encode())

    def test_refuses_existing_contract(self):
        contract = self.tmp / "contract"
        contract.mkdir()
        existing = contract / "Home.md"
        existing.write_text("pre-existing content\n")
        result = run_bapo("new", self.tmp)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(existing.read_text(), "pre-existing content\n")

        target_file = self.tmp / "not-a-dir"
        target_file.write_text("i am a file\n")
        result = run_bapo("new", target_file)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(target_file.read_text(), "i am a file\n")
        self.assertIn("Refusing:", result.stderr)

    def test_dry_run_changes_nothing(self):
        result = run_bapo("new", self.tmp, "--dry-run")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse((self.tmp / "contract").exists())
        self.assertFalse((self.tmp / ".agents").exists())
        self.assertFalse((self.tmp / "AGENTS.md").exists())


class UpdateTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="bapo-update-test-"))
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        (self.tmp / ".agents" / "skills").mkdir(parents=True)
        shutil.copytree(SOURCE_SKILL, self.tmp / ".agents" / "skills" / "bapo")

    def make_stale(self):
        skill = self.tmp / ".agents" / "skills" / "bapo" / "SKILL.md"
        text = skill.read_text(encoding="utf-8")
        skill.write_text(text.replace("## Modes\n", ""), encoding="utf-8")
        old = time.time() - 3600
        os.utime(skill, (old, old))

    def test_refreshes_stale_copy(self):
        self.make_stale()
        result = run_bapo("update", self.tmp)
        self.assertEqual(result.returncode, 0, result.stderr)
        installed = self.tmp / ".agents" / "skills" / "bapo" / "SKILL.md"
        self.assertEqual(
            installed.read_text(encoding="utf-8"),
            (SOURCE_SKILL / "SKILL.md").read_text(encoding="utf-8"),
        )

    def test_check_writes_nothing(self):
        self.make_stale()
        result = run_bapo("update", self.tmp, "--check")
        self.assertEqual(result.returncode, 0, result.stderr)
        skill = self.tmp / ".agents" / "skills" / "bapo" / "SKILL.md"
        self.assertNotIn("## Modes\n", skill.read_text(encoding="utf-8"))

    def test_refuses_local_customization(self):
        skill = self.tmp / ".agents" / "skills" / "bapo" / "SKILL.md"
        skill.write_text(
            skill.read_text(encoding="utf-8") + "\n## Local rule\nDo it my way.\n",
            encoding="utf-8",
        )
        result = run_bapo("update", self.tmp)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("my way", skill.read_text(encoding="utf-8"))
        forced = run_bapo("update", self.tmp, "--force")
        self.assertEqual(forced.returncode, 0, forced.stderr)
        self.assertNotIn("my way", skill.read_text(encoding="utf-8"))

    def test_refuses_missing_skill(self):
        empty = Path(tempfile.mkdtemp(prefix="bapo-update-empty-"))
        self.addCleanup(shutil.rmtree, empty, ignore_errors=True)
        result = run_bapo("update", empty)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("provision first", result.stderr)

    def test_prints_source_version(self):
        result = run_bapo("update", self.tmp, "--check")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Source version:", result.stdout)

    def test_refuses_dirty_source(self):
        dirty = REPO_ROOT / "_bapo_dirty_test_marker.tmp"
        dirty.write_text("uncommitted\n", encoding="utf-8")
        self.addCleanup(lambda: dirty.exists() and dirty.unlink())
        self.make_stale()
        result = run_bapo("update", self.tmp)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("uncommitted", result.stderr)
        forced = run_bapo("update", self.tmp, "--force")
        self.assertEqual(forced.returncode, 0, forced.stderr)

    def test_refuses_recently_modified_target(self):
        self.make_stale()  # differs from source, mtime set old
        result = run_bapo("update", self.tmp)
        self.assertEqual(result.returncode, 0, result.stderr)  # old mtime passes
        skill = self.tmp / ".agents" / "skills" / "bapo" / "SKILL.md"
        skill.write_text(
            skill.read_text(encoding="utf-8").replace("## Modes\n", ""),
            encoding="utf-8",
        )  # differs from source, mtime is now
        result = run_bapo("update", self.tmp)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("mid-edit", result.stderr)
        forced = run_bapo("update", self.tmp, "--force")
        self.assertEqual(forced.returncode, 0, forced.stderr)

    def test_creates_backup_before_overwrite(self):
        self.make_stale()
        stale_text = (self.tmp / ".agents" / "skills" / "bapo" / "SKILL.md").read_text(encoding="utf-8")
        result = run_bapo("update", self.tmp)
        self.assertEqual(result.returncode, 0, result.stderr)
        backup = self.tmp / ".agents" / "skills" / ".bapo-prev" / "SKILL.md"
        self.assertTrue(backup.is_file())
        self.assertEqual(backup.read_text(encoding="utf-8"), stale_text)


if __name__ == "__main__":
    unittest.main()

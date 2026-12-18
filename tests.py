import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent
SKILLS = sorted((ROOT / "skills").glob("rtp-*"))


class PackTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.links = [self.home / "skills" / s.name for s in SKILLS]

    def invoke(self, *args, ok=True):
        result = subprocess.run(
            [sys.executable, ROOT / "install.py", *args],
            cwd=self.home, env=dict(os.environ, CODEX_HOME=str(self.home)),
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode == 0, ok, result.stderr)
        return result.stdout

    def test_index_and_identity(self):
        readme = (ROOT / "README.md").read_text()
        self.assertEqual(len(SKILLS), 12)
        for folder in SKILLS:
            skill = folder / "SKILL.md"
            self.assertIn(str(skill.relative_to(ROOT)), readme)
            self.assertEqual(skill.read_text().splitlines()[1], f"name: {folder.name}")

    def test_install_repeat_and_remove(self):
        self.invoke()
        self.assertEqual([p.resolve(strict=True) for p in self.links], SKILLS)
        self.assertIn("0 skill links", self.invoke())
        self.links[0].unlink()
        self.links[0].symlink_to(self.home / "unrelated")
        self.invoke("--remove")
        self.assertTrue(self.links[0].is_symlink())
        self.assertFalse(any(os.path.lexists(p) for p in self.links[1:]))
        self.assertIn("0 skill links", self.invoke("--remove"))

    def test_conflict_prevents_partial_install(self):
        conflict = self.links[-1]
        conflict.mkdir(parents=True)
        self.invoke(ok=False)
        self.assertTrue(conflict.is_dir())
        self.assertFalse(any(os.path.lexists(p) for p in self.links[:-1]))
        self.invoke("--remove")
        self.assertTrue(conflict.is_dir())


if __name__ == "__main__":
    unittest.main()

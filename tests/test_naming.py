"""Test the staging check in a throwaway repository, without changing this one."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

CHECK = Path(__file__).resolve().parents[1] / "scripts" / "check_naming.py"
OLD = "Market" + "Sys"


class NamingTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.git("init", "-q")
        self.write("README.md", "# PenNet by Silent Siren")
        self.write("AGENTS.md", "- The product is **PenNet**. The company is **Silent Siren**.")
        self.write("old/reference.txt", OLD + " recorded in the original")
        self.write("old/" + OLD + "/file.txt", "untouched")
        self.write("node.cpp", OLD.upper() + "_NODE_ID, 1")
        self.git("-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                 "commit", "-q", "-m", "fixture")

    def git(self, *args):
        subprocess.run(["git", *args], check=True, cwd=self.root)

    def write(self, path, content):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content + "\n", encoding="utf-8")
        self.git("add", "--", path)

    def check(self, result):
        proc = subprocess.run([sys.executable, str(CHECK)], cwd=self.root,
                              capture_output=True, text=True)
        self.assertEqual(proc.returncode, result, proc.stderr)

    def test_compatibility_and_new_subtree(self):
        self.write("new/a/b/c/PenNet.md", "PenNet by Silent Siren")
        self.write("old/" + OLD + "/PenNet.h", "new content")
        self.write("old/reference.txt", OLD + " recorded in the original\nPenNet")
        self.check(0)

    def test_deep_path(self):
        self.write("new/one/two/" + OLD.lower() + "/a.txt", "PenNet")
        self.check(1)

    def test_renamed_file(self):
        self.git("mv", "old/reference.txt", "old/" + OLD + ".txt")
        self.check(1)

    def test_duplicate_existing_line(self):
        self.write("old/reference.txt", (OLD + " recorded in the original\n") * 2)
        self.check(1)

    def test_actual_index(self):
        self.write("deep/nested/test.txt", "MARKET" + " SYSTEMS")
        (self.root / "deep/nested/test.txt").write_text("PenNet")
        self.check(1)

    def test_existing_macro_with_changed_version(self):
        self.write("node.cpp", OLD.upper() + "_NODE_ID, 2")
        self.check(0)

    def test_cannot_multiply_identifiers(self):
        self.write("node.cpp", (OLD.upper() + "_NODE_ID, 2\n") * 2)
        self.check(1)

    def test_brand_next_to_identifier(self):
        self.write("node.cpp", OLD.upper() + "_NODE_ID, 2 // " + OLD)
        self.check(1)

    def test_fake_evidence(self):
        self.write("docs/startup-recovery-070.md", "Backups/" + OLD + "/new/")
        self.check(1)

    def test_identity(self):
        self.write("README.md", "# Other")
        self.check(1)

    def test_retirement(self):
        self.git("rm", "-q", "old/reference.txt")
        self.check(0)


if __name__ == "__main__":
    unittest.main()

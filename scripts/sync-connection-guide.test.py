"""Integration test for the README guide check, using a disposable checkout."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


class GuideSyncTest(unittest.TestCase):
    def test_docs_entry_points_link_the_existing_guide(self):
        docs = Path(__file__).resolve().parents[1] / "docs"
        self.assertTrue((docs / "connect-a-client.md").is_file())
        for entry in ("README.md", "quickstart.md"):
            with self.subTest(entry=entry):
                self.assertIn(
                    "[Connect a client](connect-a-client.md)",
                    (docs / entry).read_text(encoding="utf-8"),
                )

    def test_check_detects_stale_guide_and_sync_preserves_repo_sections(self):
        source = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "scripts").mkdir()
            (root / "docs").mkdir()
            script = root / "scripts/sync-connection-guide.py"
            shutil.copyfile(source / "scripts/sync-connection-guide.py", script)
            guide = root / "docs/connect-a-client.md"
            shutil.copyfile(source / "docs/connect-a-client.md", guide)
            readme = root / "README.md"
            shutil.copyfile(source / "README.md", readme)

            def run(*args):
                return subprocess.run(
                    [sys.executable, str(script), *args], capture_output=True, text=True
                )

            self.assertEqual(run("--check").returncode, 0)
            before = readme.read_bytes()
            marker = b"<!-- END: OUTEREDGE-CONNECTION-GUIDE -->"
            addition = b"\nDisposable test content.\n"
            guide.write_bytes(guide.read_bytes() + addition)
            stale = run("--check")
            self.assertNotEqual(stale.returncode, 0)
            self.assertIn("README is stale", stale.stderr)
            self.assertEqual(readme.read_bytes(), before)
            self.assertEqual(run().returncode, 0)
            after = readme.read_bytes()
            self.assertIn(addition, after)
            self.assertEqual(before.split(marker)[1], after.split(marker)[1])
            start = b"<!-- BEGIN: OUTEREDGE-CONNECTION-GUIDE -->"
            self.assertEqual(before.split(start)[0], after.split(start)[0])
            self.assertEqual(run("--check").returncode, 0)


if __name__ == "__main__":
    unittest.main()

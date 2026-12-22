"""Offline integration checks for the original iOS helper.

Run on a POSIX development host. A temporary HOME and executable substitute
ensure no real media downloads, package updates, or personal-file cleanup.
"""
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).resolve().parents[1] / "iOS" / "dl_ios.py"
MOCK = """#!/usr/bin/env python3
import pathlib
import sys

args = sys.argv[1:]
if "-F" in args:
    print("18 mp4 640x360 30")
    print("22 mp4 1280x720 30")
    print("140 m4a audio only")
else:
    folder = pathlib.Path(args[args.index("-o") + 1]).parent
    (folder / "mock-video.mp4").write_text("synthetic fixture")
"""

@unittest.skipUnless(os.name == "posix", "Executable mock requires POSIX")
class IOSHelperTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="download-ali-test-")
        self.addCleanup(self.tmp.cleanup)
        self.home = pathlib.Path(self.tmp.name)
        bin_dir = self.home / "bin"
        bin_dir.mkdir()
        stub = bin_dir / "yt-dlp"
        stub.write_text(MOCK, encoding="utf-8")
        stub.chmod(0o755)
        self.environment = dict(os.environ, HOME=str(self.home))
        self.environment["PATH"] = str(bin_dir) + os.pathsep + os.environ.get("PATH", "")
        self.out_dir = self.home / "Documents" / "dl_out"

    def run_helper(self, *args):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            env=self.environment, capture_output=True, text=True, timeout=15
        )

    def test_formats(self):
        result = self.run_helper("https://example.com/sample", "formats")
        self.assertEqual(result.returncode, 0, result.stderr)
        for token in ("original|", "audio_m4a|", "18|", "22|"):
            self.assertIn(token, result.stdout)
        self.assertNotIn("140|", result.stdout)

    def test_original_response(self):
        result = self.run_helper("https://example.com/sample", "original")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("OK:mock-video.mp4", result.stdout)
        self.assertTrue((self.out_dir / "mock-video.mp4").is_file())

    def test_cleanup_isolated(self):
        self.out_dir.mkdir(parents=True)
        (self.out_dir / "fixture.txt").write_text("fixture")
        nested = self.out_dir / "nested"
        nested.mkdir()
        (nested / "fixture.txt").write_text("fixture")
        result = self.run_helper("clean")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(list(self.out_dir.iterdir()), [])

    def test_missing_input(self):
        result = self.run_helper()
        self.assertEqual(result.returncode, 1)
        self.assertIn("ERR:", result.stdout)
        self.assertTrue((self.home / "Documents" / "dl_err.txt").is_file())


if __name__ == "__main__":
    unittest.main()

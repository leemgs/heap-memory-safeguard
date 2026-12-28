"""Regression tests: seeded determinism and the documented script entry point."""
import os
import subprocess
import sys
import unittest

CODE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, CODE)

from hmp.evaluation import run_all  # noqa: E402


class TestReproducibility(unittest.TestCase):
    def test_same_seed_gives_identical_metrics(self):
        a = run_all(seed=7)
        b = run_all(seed=7)
        self.assertTrue(a.equals(b))

    def test_script_imports_hmp_from_scripts_dir(self):
        # Running a file puts its own directory (scripts/) on sys.path, not code/.
        out = subprocess.run(
            [sys.executable, os.path.join(CODE, "scripts", "run_experiments.py"), "--help"],
            cwd=CODE, capture_output=True, text=True,
        )
        if "No module named 'matplotlib'" in out.stderr:
            self.skipTest("matplotlib not installed")
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertNotIn("No module named 'hmp'", out.stderr)


if __name__ == "__main__":
    unittest.main()

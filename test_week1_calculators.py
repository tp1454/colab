import subprocess
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent


def run_script(relative_path: str, stdin: str) -> str:
    proc = subprocess.run(
        [sys.executable, str(REPO_ROOT / relative_path)],
        input=stdin,
        text=True,
        capture_output=True,
        check=True,
    )
    return proc.stdout


class TestWeek1Calculators(unittest.TestCase):
    def test_ex1_calc_addition_output(self):
        out = run_script("week1/ex1_calc.py", "2\n3\n")
        self.assertIn("Calculator Basic", out)
        self.assertIn("c = 2 + 3 = 5", out)

    def test_ex3_calc_circle_output(self):
        out = run_script("week1/ex3_calc.py", "1\n")
        self.assertIn("cv=", out)
        self.assertIn("rt=", out)


if __name__ == "__main__":
    unittest.main()

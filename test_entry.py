import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import main

HERE = Path(__file__).resolve().parent
EXPECTED = "Running late: gave one tourist directions and now 14 of them are following me. I've started doing facts."


def run_once(target: Path) -> bytes:
    env = dict(os.environ, ENTRY_OUTPUT=str(target))
    subprocess.run([sys.executable, str(HERE / "main.py")], env=env,
                   check=True, capture_output=True)
    return target.read_bytes()


class EntryTest(unittest.TestCase):
    def test_exact_line(self):
        self.assertEqual(main.LINE, EXPECTED)

    def test_single_line_within_cap(self):
        self.assertNotIn("\n", main.LINE)
        self.assertNotIn("\r", main.LINE)
        self.assertTrue(1 <= len(main.LINE) <= 140)

    def test_two_runs_byte_identical(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "nested" / "entry.txt"
            first = run_once(target)
            second = run_once(target)
        self.assertEqual(first, second)
        self.assertEqual(first, (EXPECTED + "\n").encode("utf-8"))


if __name__ == "__main__":
    unittest.main()





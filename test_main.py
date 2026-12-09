#!/usr/bin/env python3
"""Local tests for main.py — the SOL lowest-price call entry.

Checks the sealed gate exactly as published: /output/entry.txt is UTF-8
text of 1-180 characters, not only whitespace, one line, one exact price
with 2 decimals plus a reason. Run: python3 test_main.py
"""

import os
import re
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
MAIN = os.path.join(HERE, "main.py")

EXPECTED = (
    "SOL's 24h low: $55.47 \u2014 the -17.5% weekly slide breaks the Dec 6 "
    "low as BTC weakness drags SOL to a new weekly low."
)
PRICE_RE = re.compile(r"\$\d+\.\d{2}")


def run_program(outdir):
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=outdir)
    return subprocess.run(
        [sys.executable, MAIN], env=env, capture_output=True, text=True
    )


class TestEntry(unittest.TestCase):
    def test_program_exits_zero_and_prints_line(self):
        with tempfile.TemporaryDirectory() as d:
            r = run_program(d)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(r.stdout.strip(), EXPECTED)

    def test_entry_file_exists_and_is_utf8(self):
        with tempfile.TemporaryDirectory() as d:
            run_program(d)
            path = os.path.join(d, "entry.txt")
            self.assertTrue(os.path.isfile(path))
            raw = open(path, "rb").read()
            text = raw.decode("utf-8")  # raises if not UTF-8
            self.assertEqual(text, EXPECTED + "\n")

    def test_gate_length_1_to_180_chars(self):
        with tempfile.TemporaryDirectory() as d:
            run_program(d)
            raw = open(os.path.join(d, "entry.txt"), encoding="utf-8").read()
            self.assertGreaterEqual(len(raw), 1)
            self.assertLessEqual(len(raw), 180)
            self.assertLessEqual(len(raw.strip()), 180)

    def test_not_only_whitespace_and_single_line(self):
        with tempfile.TemporaryDirectory() as d:
            run_program(d)
            text = open(os.path.join(d, "entry.txt"), encoding="utf-8").read()
            self.assertTrue(text.strip())
            self.assertEqual(text.strip().count("\n"), 0)

    def test_exactly_one_price_with_two_decimals(self):
        with tempfile.TemporaryDirectory() as d:
            run_program(d)
            text = open(os.path.join(d, "entry.txt"), encoding="utf-8").read()
            prices = PRICE_RE.findall(text)
            self.assertEqual(prices, ["$55.47"])

    def test_price_and_reason_present(self):
        with tempfile.TemporaryDirectory() as d:
            run_program(d)
            text = open(os.path.join(d, "entry.txt"), encoding="utf-8").read()
            self.assertIn("$55.47", text)
            self.assertIn("weekly slide", text)
            self.assertIn("Dec 6", text)
            self.assertNotIn("could", text.lower())
            self.assertNotIn("maybe", text.lower())
            self.assertNotIn("either way", text.lower())

    def test_deterministic_two_runs_byte_identical(self):
        with tempfile.TemporaryDirectory() as d1, tempfile.TemporaryDirectory() as d2:
            run_program(d1)
            run_program(d2)
            b1 = open(os.path.join(d1, "entry.txt"), "rb").read()
            b2 = open(os.path.join(d2, "entry.txt"), "rb").read()
            self.assertEqual(b1, b2)

    def test_prediction_matches_source_constant(self):
        sys.path.insert(0, HERE)
        import main

        self.assertEqual(main.PREDICTION, EXPECTED)
        self.assertEqual(len(EXPECTED), 115)


if __name__ == "__main__":
    unittest.main(verbosity=2)

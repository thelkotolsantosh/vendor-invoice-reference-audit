"""Regression coverage for full-width invoice references across vendors.

Run from the project root with
    python audit.py examples/unicode.csv
"""

import json
from pathlib import Path
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
ARGS = [
    'audit.py',
    'examples/unicode.csv',
]


class CommandLineTest(unittest.TestCase):
    def run_cli(self, args):
        return subprocess.run(
            [sys.executable, "-X", "utf8", *args],
            cwd=ROOT, capture_output=True, encoding="utf-8", timeout=10,
        )

    def test_unicode_report(self):
        result = self.run_cli(ARGS)
        self.assertEqual(result.returncode, 0, result.stderr)
        expected = (
            [{'vendor_id': 'V1',
              'reference_key': 'ab123',
              'records': [{'record_id': 'A',
                           'invoice_reference': 'ＡＢ１２３'},
                          {'record_id': 'B',
                           'invoice_reference': 'AB123'}]}]
        )
        self.assertEqual(json.loads(result.stdout), expected)

    def test_missing_input_reports_error_without_partial_output(self):
        args = ARGS.copy()
        args[1] = "examples/missing-input.csv"
        result = self.run_cli(args)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertTrue(result.stderr.strip())
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()

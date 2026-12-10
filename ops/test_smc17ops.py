"""Run: python3 -m unittest ops/test_smc17ops.py"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from smc17ops import is_infra_failure, parse_tests, ratchet_baseline, regressions  # noqa: E402

CASES = {
    "Build Summary: 3/3 steps succeeded; 47/47 tests passed": (47, 0, 0),
    "Build Summary: 15/15 steps succeeded; 166/195 tests passed (29 skipped)": (166, 0, 29),
    "Build Summary: 7/9 steps succeeded (1 failed); 594/613 tests passed (16 skipped, 3 failed)": (594, 3, 16),
    "Finished in 0.02 seconds\n5 tests, 0 failures": (5, 0, 0),
    "5 tests, 5 failures": (0, 5, 0),
    "Passed!  - Failed:     0, Passed:   392, Skipped:     0, Total:   392, Duration: 16 s": (392, 0, 0),
    "194 passed, 12 skipped in 10.71s": (194, 0, 12),
    "1 failed, 193 passed, 12 skipped in 25.74s": (193, 1, 12),
    "Ran 11 tests in 0.000s\n\nOK": (11, 0, 0),
    "Ran 3 tests in 0.001s\n\nFAILED (failures=1)": (2, 1, 0),
}


class ParseTests(unittest.TestCase):
    def test_mccarthy_suites_sum(self):
        out = parse_tests("=== 51 passed, 0 failed ===\nok\n=== 13 passed, 1 failed ===\n\nALL SUITES GREEN")
        self.assertEqual((out["passed"], out["failed"]), (64, 1))

    def test_toolchain_summaries(self):
        for text, want in CASES.items():
            r = parse_tests(text)
            self.assertEqual((r["passed"], r["failed"], r["skipped"]), want, text)


class Ratchet(unittest.TestCase):
    def test_baseline_only_moves_up(self):
        base = {"r": {"passed": 10, "formula_computed_pct": 70.0, "placeholders": 100}}
        worse = {"repos": {"r": {"gate": {"ok": True, "passed": 8}, "workbooks": {"formula_computed_pct": 60.0, "placeholders": 120}}}}
        self.assertEqual(ratchet_baseline(worse, base)["r"], base["r"])
        better = {"repos": {"r": {"gate": {"ok": True, "passed": 12}, "workbooks": {"formula_computed_pct": 80.0, "placeholders": 90}}}}
        self.assertEqual(ratchet_baseline(better, base)["r"], {"passed": 12, "formula_computed_pct": 80.0, "placeholders": 90})

    def test_failing_gate_does_not_raise_baseline(self):
        base = {"r": {"passed": 10}}
        failing = {"repos": {"r": {"gate": {"ok": False, "passed": 50}}}}
        self.assertEqual(ratchet_baseline(failing, base)["r"]["passed"], 10)


class Infra(unittest.TestCase):
    def test_toolchain_build_failure_is_infra(self):
        res = {"ok": False, "passed": 0, "failed": 0,
               "steps": [{"rc": 1, "tail": ["error: Build failed due to failed dependency"]}]}
        self.assertTrue(is_infra_failure(res))

    def test_a_real_test_failure_is_not_infra(self):
        res = {"ok": False, "passed": 40, "failed": 7, "steps": [{"rc": 1, "tail": ["connection reset"]}]}
        self.assertFalse(is_infra_failure(res))

    def test_infra_neither_opens_nor_closes_issues(self):
        latest = {"repos": {"r": {"gate": {"ok": False, "infra": True}}}}
        self.assertIsNone(regressions(latest, {"r": {"passed": 8}})["r"])



class UnittestSummary(unittest.TestCase):
    def test_combined_failure_keys(self):
        # finance-segway, 2026-12-09: 705 tests with failures and errors was recorded as 0/0.
        t = "....\n" + "-" * 70 + "\nRan 705 tests in 196.372s\n\nFAILED (failures=2, errors=3)\n"
        self.assertEqual(parse_tests(t), {"passed": 700, "failed": 5, "skipped": 0})
        self.assertEqual(parse_tests("Ran 10 tests in 0.1s\n\nOK (skipped=3)\n"), {"passed": 7, "failed": 0, "skipped": 3})
        self.assertEqual(parse_tests("Ran 4 tests in 0.1s\n\nFAILED (errors=1, skipped=1)\n"), {"passed": 2, "failed": 1, "skipped": 1})
        self.assertEqual(parse_tests("Ran 3 tests in 0.0s\n\nOK\n"), {"passed": 3, "failed": 0, "skipped": 0})

if __name__ == "__main__":
    unittest.main()


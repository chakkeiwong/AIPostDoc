#!/usr/bin/env python3
"""Tests for CS72 meta-benchmark validation."""

from __future__ import annotations

import unittest
from pathlib import Path

import validate_cs72_meta_benchmark


ROOT = Path(__file__).resolve().parents[1]
CS72_ROOT = ROOT / "cs72"


class Cs72MetaBenchmarkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.report = validate_cs72_meta_benchmark.validate(
            ROOT,
            CS72_ROOT / "pr01_task_packets",
            CS72_ROOT / "dual_axis_fixtures" / "fixture_manifest.json",
            ROOT / ".tmp_cs72_meta_wrapper_test",
        )

    def test_meta_benchmark_validation_passes(self) -> None:
        self.assertTrue(self.report["passes_cs72_meta_benchmark_validation"])
        self.assertEqual(self.report["vetoes"], [])

    def test_required_checks_all_true(self) -> None:
        for name, passed in self.report["required_checks"].items():
            with self.subTest(name=name):
                self.assertTrue(passed)

    def test_false_positive_false_negative_ledger_empty(self) -> None:
        self.assertEqual(self.report["false_positive_false_negative_ledger"], [])

    def test_component_counts_cover_expected_fixtures(self) -> None:
        counts = self.report["component_counts"]
        self.assertEqual(counts["controls"], 8)
        self.assertEqual(counts["mutations"], 9)
        self.assertEqual(counts["dual_axis_fixtures"], 6)
        self.assertEqual(counts["wrapper_fixtures"], 4)
        self.assertEqual(counts["packet_conditions"], 6)
        self.assertGreaterEqual(counts["leakage_fixtures"], 1)


if __name__ == "__main__":
    unittest.main()


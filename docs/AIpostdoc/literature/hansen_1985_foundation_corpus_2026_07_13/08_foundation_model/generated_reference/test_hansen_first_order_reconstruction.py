#!/usr/bin/env python3
"""Focused tests for the independent Hansen first-order reconstruction."""

from __future__ import annotations

import importlib.util
import math
from pathlib import Path
import sys
import unittest

import numpy as np


MODULE_PATH = Path(__file__).with_name("hansen_first_order_reconstruction.py")
SPEC = importlib.util.spec_from_file_location("hansen_first_order_reconstruction", MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("cannot load reconstruction module")
HANSEN = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = HANSEN
SPEC.loader.exec_module(HANSEN)


class HansenFirstOrderTests(unittest.TestCase):
    def test_steady_states_and_exact_h0(self) -> None:
        divisible = HANSEN.steady_state("divisible")
        indivisible = HANSEN.steady_state("indivisible")
        self.assertAlmostEqual(divisible.hours, 0.3008658008658009, places=13)
        self.assertAlmostEqual(indivisible.hours, 0.3020843350985745, places=13)
        exact_h0 = HANSEN.exact_equal_hours_h0()
        self.assertAlmostEqual(exact_h0, 0.5343241705, places=9)
        self.assertAlmostEqual(
            HANSEN.steady_state("divisible", exact_h0).hours,
            HANSEN.steady_state("indivisible", exact_h0).hours,
            places=12,
        )
        for branch in HANSEN.BRANCHES:
            residuals = HANSEN.steady_state_residuals(HANSEN.steady_state(branch))
            self.assertLessEqual(max(abs(value) for value in residuals.values()), 1e-10)

    def test_unique_stable_policy_and_residuals(self) -> None:
        for branch in HANSEN.BRANCHES:
            policy = HANSEN.solve_policy(branch)
            stable = [root for root in policy.candidate_capital_roots if abs(root) < 1.0]
            unstable = [root for root in policy.candidate_capital_roots if abs(root) >= 1.0]
            self.assertEqual(len(stable), 1)
            self.assertEqual(len(unstable), 1)
            self.assertLessEqual(policy.max_linear_residual, 1e-9)
            self.assertLessEqual(policy.max_nonlinear_jacobian_residual, 1e-7)

    def test_hp_normal_equations_and_nullspace(self) -> None:
        sample = np.sin(np.linspace(0.0, 4.0, 115)) + np.linspace(0.0, 1.0, 115)
        cycle, residual = HANSEN.hp_cycle(sample)
        self.assertEqual(cycle.shape, (115,))
        self.assertLessEqual(residual, 1e-10)
        constant_cycle, _ = HANSEN.hp_cycle(np.ones(115))
        linear_cycle, _ = HANSEN.hp_cycle(np.arange(115, dtype=float))
        self.assertLessEqual(float(np.max(np.abs(constant_cycle))), 1e-10)
        self.assertLessEqual(float(np.max(np.abs(linear_cycle))), 1e-10)

    def test_timing_shift_and_paired_branches(self) -> None:
        shocks = np.random.default_rng(12345).normal(0.0, HANSEN.SHOCK_SD, size=115)
        branch_logs = {
            branch: HANSEN.simulate_logs(HANSEN.solve_policy(branch), shocks)
            for branch in HANSEN.BRANCHES
        }
        for logs in branch_logs.values():
            self.assertEqual(logs["capital_paper"].shape, (115,))
            self.assertEqual(logs["capital_code"].shape, (115,))
            self.assertTrue(np.array_equal(logs["capital_paper"][1:], logs["capital_code"][:-1]))
            self.assertEqual(logs["technology"][0], shocks[0])
            self.assertNotEqual(logs["output"][0], 0.0)
        self.assertTrue(np.array_equal(shocks, shocks.copy()))

    def test_first_order_investment_measurement(self) -> None:
        policy = HANSEN.solve_policy("divisible")
        shocks = np.zeros(4)
        shocks[0] = 0.01
        logs = HANSEN.simulate_logs(policy, shocks)
        ss = HANSEN.steady_state("divisible")
        expected = ss.capital / ss.investment * (
            logs["capital_code"] - (1.0 - HANSEN.DELTA) * logs["capital_paper"]
        )
        self.assertTrue(np.array_equal(logs["investment"], expected))

    def test_exact_h0_policy_uses_exact_calibration(self) -> None:
        exact_h0 = HANSEN.exact_equal_hours_h0()
        for branch in HANSEN.BRANCHES:
            policy = HANSEN.solve_policy(branch, exact_h0)
            self.assertEqual(policy.h0, exact_h0)
            logs = HANSEN.simulate_logs(policy, np.zeros(4))
            self.assertTrue(np.all(logs["output"] == 0.0))

    def test_burn_in_suffix_and_seed_determinism(self) -> None:
        seed = 2026071301
        primary_a = HANSEN._draw_primary_shocks(seed, 2, 115)
        primary_b = HANSEN._draw_primary_shocks(seed, 2, 115)
        self.assertTrue(np.array_equal(primary_a, primary_b))
        prefix_a = HANSEN._draw_burn_prefix(seed, 0, 200)
        prefix_b = HANSEN._draw_burn_prefix(seed, 0, 200)
        self.assertTrue(np.array_equal(prefix_a, prefix_b))
        combined = np.concatenate((prefix_a, primary_a[0]))
        self.assertTrue(np.array_equal(combined[-115:], primary_a[0]))

    def test_target_bands_and_classifier_are_disjoint(self) -> None:
        divisible = HANSEN.target_band("divisible")
        indivisible = HANSEN.target_band("indivisible")
        self.assertAlmostEqual(divisible[0], 0.0411104813, places=9)
        self.assertAlmostEqual(divisible[1], 0.0788895187, places=9)
        self.assertAlmostEqual(indivisible[0], 0.0311104813, places=9)
        self.assertAlmostEqual(indivisible[1], 0.0688895187, places=9)
        batches = {
            branch: [{"D": -0.2} for _ in range(5)]
            for branch in HANSEN.BRANCHES
        }
        pooled = {
            branch: {
                "D_ci_low": -0.3,
                "D_ci_high": -0.1,
                "paper_ci_low": HANSEN.TARGETS[branch]["mean"] - 0.001,
                "paper_ci_high": HANSEN.TARGETS[branch]["mean"] + 0.001,
                "target_band_low": HANSEN.target_band(branch)[0],
                "target_band_high": HANSEN.target_band(branch)[1],
            }
            for branch in HANSEN.BRANCHES
        }
        self.assertEqual(HANSEN.classify_timing(batches, pooled)["verdict"], "STRONG_SUPPORT")

    def test_paired_bootstrap_is_deterministic(self) -> None:
        paper = np.linspace(-0.1, 0.1, 100)
        code = paper + 0.3
        first = HANSEN.bootstrap_timing(paper, code, "divisible", 777, draws=199)
        second = HANSEN.bootstrap_timing(paper, code, "divisible", 777, draws=199)
        self.assertEqual(first, second)
        self.assertTrue(math.isfinite(float(first["D"])))

    def test_aggregation_reports_batches_and_pool(self) -> None:
        rows = []
        for branch in HANSEN.BRANCHES:
            for batch_seed in (1, 2):
                for replication in range(2):
                    row = {
                        "branch": branch,
                        "batch_seed": batch_seed,
                        "sensitivity": "primary_printed_h0_no_burn_in",
                    }
                    for variable in HANSEN.VARIABLES:
                        row[f"sd_{variable}"] = float(batch_seed + replication)
                        row[f"corr_{variable}"] = 0.5
                    row["corr_capital_paper"] = 0.1
                    rows.append(row)
        table = HANSEN._aggregate_table(rows, "primary_printed_h0_no_burn_in")
        self.assertEqual(len(table), 2 * 3 * 6)
        self.assertEqual(
            {row["scope"] for row in table},
            {"batch_1", "batch_2", "pooled_equal_batch_weight"},
        )
        self.assertTrue(all(row["sd_n"] in (2, 4) for row in table))


if __name__ == "__main__":
    unittest.main()

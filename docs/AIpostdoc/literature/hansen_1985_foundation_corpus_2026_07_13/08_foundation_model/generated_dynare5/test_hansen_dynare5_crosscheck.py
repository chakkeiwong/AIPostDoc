#!/usr/bin/env python3
"""Focused tests for the generated-copy Hansen Dynare 5 bridge."""

from __future__ import annotations

import json
import unittest

import numpy as np

import hansen_dynare5_crosscheck as crosscheck


class HansenDynare5CrosscheckTests(unittest.TestCase):
    def test_repository_root_and_inputs_are_resolved(self) -> None:
        self.assertEqual(crosscheck.ROOT.name, "DynareMCP")
        self.assertTrue(crosscheck.SOURCE_MODEL.is_absolute())
        self.assertTrue(crosscheck.SOURCE_MODEL.is_relative_to(crosscheck.ROOT))

    def test_pinned_source_hashes(self) -> None:
        self.assertEqual(crosscheck.verify_sources()["source_sha256"], crosscheck.SOURCE_HASHES)

    def test_phase04_execution_code_provenance_identifies_live_files(self) -> None:
        provenance = crosscheck.phase04_implementation_provenance()
        self.assertEqual(
            provenance["implementation_sha256"],
            crosscheck.sha256_file(crosscheck.IMPLEMENTATION_PATH),
        )
        self.assertEqual(
            provenance["focused_test_sha256"],
            crosscheck.sha256_file(crosscheck.FOCUSED_TEST_PATH),
        )
        self.assertEqual(len(provenance["implementation_sha256"]), 64)
        self.assertEqual(len(provenance["focused_test_sha256"]), 64)

    def test_reviewed_phase03_reference_hash_is_pinned_to_manifest(self) -> None:
        provenance = crosscheck.verify_phase03_reference()
        self.assertTrue(provenance["implementation_hash_pass"])
        self.assertEqual(
            provenance["observed_implementation_sha256"],
            crosscheck.PHASE03_REFERENCE_SHA256,
        )
        self.assertEqual(
            provenance["reviewed_run_manifest_declared_implementation_sha256"],
            crosscheck.PHASE03_REFERENCE_SHA256,
        )

    def test_deterministic_rerun_comparison_accepts_exact_declared_payload(self) -> None:
        first = {
            name: f"hash-{index}"
            for index, name in enumerate(crosscheck.RERUN_SCIENTIFIC_PAYLOADS)
        }
        result = crosscheck.compare_deterministic_payload_hashes(first, dict(first))
        self.assertTrue(result["deterministic_rerun_scientific_hashes_pass"])
        self.assertEqual(
            result["matching_artifact_count"], len(crosscheck.RERUN_SCIENTIFIC_PAYLOADS)
        )

    def test_deterministic_rerun_comparison_rejects_mismatch_or_wrong_inventory(self) -> None:
        first = {
            name: f"hash-{index}"
            for index, name in enumerate(crosscheck.RERUN_SCIENTIFIC_PAYLOADS)
        }
        changed = dict(first)
        changed[crosscheck.RERUN_SCIENTIFIC_PAYLOADS[0]] = "changed"
        changed["unexpected.txt"] = "extra"
        result = crosscheck.compare_deterministic_payload_hashes(first, changed)
        self.assertFalse(result["deterministic_rerun_scientific_hashes_pass"])
        self.assertEqual(result["matching_artifact_count"], len(first) - 1)
        self.assertEqual(result["unexpected_in_rerun"], ["unexpected.txt"])

    def test_generated_model_preserves_source_prefix_and_changes_only_declared_macro(self) -> None:
        source = crosscheck.SOURCE_MODEL.read_text(encoding="utf-8")
        original_hash = crosscheck.sha256_file(crosscheck.SOURCE_MODEL)
        cut = source.index("\ncheck;\nsteady;\nstoch_simul")
        for branch, macro in (("divisible", "0"), ("indivisible", "1")):
            generated, record = crosscheck.generate_model_text(source, branch)
            expected_prefix = source[:cut].replace(
                "@#define indivisible_labor=1",
                f"@#define indivisible_labor={macro}",
            )
            self.assertTrue(generated.startswith(expected_prefix))
            self.assertIn("phase04_paths", generated)
            self.assertIn("mkdir(phase04_output_dir)", generated)
            self.assertIn("catch phase04_helper_exception", generated)
            self.assertIn("phase04_helper_error = phase04_helper_exception.message", generated)
            self.assertIn("phase04_determinacy_result", generated)
            self.assertIn("check(M_, phase04_check_options, oo_)", generated)
            self.assertEqual(record["source_sha256"], crosscheck.SOURCE_HASHES["model"])
        self.assertEqual(crosscheck.sha256_file(crosscheck.SOURCE_MODEL), original_hash)

    def test_full_shocks_match_reviewed_phase03_manifest(self) -> None:
        _, records, seeds, replications, periods = crosscheck.draw_shocks("full")
        manifest = json.loads(crosscheck.PHASE03_SEED_MANIFEST.read_text(encoding="utf-8"))
        self.assertEqual(seeds, tuple(crosscheck.REFERENCE.FULL_SEEDS))
        self.assertEqual((replications, periods), (100, 115))
        self.assertEqual(
            [record["shock_array_sha256"] for record in records],
            [record["shock_array_sha256"] for record in manifest["batches"]],
        )

    def test_log_level_measurement_classification(self) -> None:
        steady = np.array([2.0, 3.0])
        dr_ys = np.log(steady)
        paths = np.repeat(dr_ys[:, None, None], 5, axis=1)
        zero = np.repeat(dr_ys[:, None], 5, axis=1)
        result = crosscheck.classify_measurement(paths, zero, dr_ys, steady)
        self.assertEqual(result["classification"], "log_levels")
        self.assertFalse(result["ambiguous"])
        crosscheck.canonical_json_bytes(result)
        np.testing.assert_allclose(
            crosscheck.to_log_deviations(paths, "log_levels", dr_ys, steady),
            0.0,
        )

        mixed_steady = np.array([0.5, 3.0])
        mixed_log = np.log(mixed_steady)
        mixed_paths = np.repeat(mixed_log[:, None, None], 5, axis=1)
        mixed_zero = np.repeat(mixed_log[:, None], 5, axis=1)
        mixed_result = crosscheck.classify_measurement(
            mixed_paths, mixed_zero, mixed_log, mixed_steady
        )
        self.assertIsNone(mixed_result["scores"]["levels"])
        crosscheck.canonical_json_bytes(mixed_result)

    def test_capital_timing_uses_t_plus_one_state_without_endpoint_loss(self) -> None:
        names = ["c", "w", "r", "y", "h", "k", "invest", "lambda", "productivity"]
        deviations = np.zeros((len(names), 5, 1))
        deviations[names.index("k"), :, 0] = [10.0, 11.0, 12.0, 13.0, 14.0]
        logs = crosscheck.logs_from_dynare_path(deviations, names, 0)
        np.testing.assert_array_equal(logs["capital_paper"], [10.0, 11.0, 12.0, 13.0])
        np.testing.assert_array_equal(logs["capital_code"], [11.0, 12.0, 13.0, 14.0])
        self.assertEqual(logs["output"].size, 4)

    def test_reference_policy_targets_are_stable_and_distinct(self) -> None:
        divisible = crosscheck.REFERENCE.solve_policy("divisible")
        indivisible = crosscheck.REFERENCE.solve_policy("indivisible")
        self.assertAlmostEqual(divisible.stable_capital_root, 0.9528023151153546)
        self.assertAlmostEqual(indivisible.stable_capital_root, 0.9418166596902431)
        self.assertFalse(np.array_equal(divisible.controls, indivisible.controls))

    def test_reference_steady_state_comparison_is_exact(self) -> None:
        names = ["c", "w", "r", "y", "h", "k", "invest", "lambda", "productivity"]
        steady = crosscheck.REFERENCE.steady_state("divisible")
        observed = np.array(
            [
                steady.consumption,
                steady.wage,
                steady.rental,
                steady.output,
                steady.hours,
                steady.capital,
                steady.investment,
                1.0,
                steady.productivity,
            ]
        )
        result = crosscheck.steady_state_comparison("divisible", names, observed)
        self.assertEqual(result["max_abs_difference"], 0.0)

    def test_smoke_shocks_are_paired_and_have_declared_shape(self) -> None:
        shocks, records, seeds, replications, periods = crosscheck.draw_shocks("smoke")
        self.assertEqual(shocks.shape, (115, 2))
        self.assertEqual((len(records), len(seeds), replications, periods), (1, 1, 2, 115))
        self.assertTrue(records[0]["paired_across_branches_and_implementations"])

    def test_phase04_outcome_classifier_has_support_rejection_and_inconclusive(self) -> None:
        def rows(divisible: list[float], indivisible: list[float]) -> list[dict[str, object]]:
            return [
                {"branch": branch, "scope": f"batch_{index + 1}", "D": value}
                for branch, values in (
                    ("divisible", divisible),
                    ("indivisible", indivisible),
                )
                for index, value in enumerate(values)
            ]

        support = crosscheck.phase04_outcome(rows([-1] * 5, [-1] * 5), True, "full")
        rejection = crosscheck.phase04_outcome(rows([1] * 4 + [-1], [1] * 5), True, "full")
        inconclusive = crosscheck.phase04_outcome(rows([-1] * 4 + [1], [1] * 4 + [-1]), True, "full")
        mismatch = crosscheck.phase04_outcome(rows([-1] * 5, [-1] * 5), False, "full")
        self.assertEqual(support[0], "SAME_OBJECT_SUPPORT")
        self.assertEqual(rejection[0], "SAME_OBJECT_REJECTION")
        self.assertEqual(inconclusive[0], "INCONCLUSIVE")
        self.assertEqual(mismatch[0], "METHOD_OR_RUNTIME_MISMATCH")


if __name__ == "__main__":
    unittest.main()

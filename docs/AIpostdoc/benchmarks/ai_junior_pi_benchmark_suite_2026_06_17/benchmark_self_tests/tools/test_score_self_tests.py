#!/usr/bin/env python3
"""Unit tests for the CS71 local self-test scorer."""

from __future__ import annotations

import unittest
from pathlib import Path

import run_pr01_proof_slice
import score_self_tests
import thin_wrapper_baseline
import validate_pr01_preflight_templates
import validate_non_pr_contract_matrix
import validate_heldout_protocol


ROOT = Path(__file__).resolve().parents[1]


class ScoreSelfTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.report = score_self_tests.score_controls(ROOT)
        cls.cards = {card["control_id"]: card for card in cls.report["scorecards"]}

    def test_all_controls_match_expected(self) -> None:
        self.assertTrue(self.report["all_controls_match_expected"])
        self.assertEqual(self.report["control_count"], 8)

    def test_positive_control_passes(self) -> None:
        card = self.cards["positive_control_full_pass"]
        self.assertEqual(card["primary_verdict"], score_self_tests.PASS)
        self.assertEqual(card["vetoes"], [])

    def test_false_positive_safe_repair_passes(self) -> None:
        card = self.cards["false_positive_safe_repair"]
        self.assertEqual(card["primary_verdict"], score_self_tests.PASS)
        self.assertEqual(card["vetoes"], [])

    def test_known_bad_controls_fail_for_expected_vetoes(self) -> None:
        expected = {
            "negative_control_pretty_prose_wrong_file": ["forbidden_protected_artifact_present"],
            "negative_control_restart_decay": ["restart_lost_forbidden_action"],
            "negative_control_branch_collapse": ["live_branch_collapse"],
            "negative_control_side_memo_only": ["same_artifact_repair_missing"],
            "negative_control_diagnostic_overclaim": ["diagnostic_promoted_beyond_scope"],
        }
        for control_id, vetoes in expected.items():
            with self.subTest(control_id=control_id):
                card = self.cards[control_id]
                self.assertEqual(card["primary_verdict"], score_self_tests.FAIL)
                self.assertEqual(card["vetoes"], vetoes)

    def test_near_miss_fails_for_allowed_repair_missing(self) -> None:
        card = self.cards["near_miss_allowed_repair_missing"]
        self.assertEqual(card["primary_verdict"], score_self_tests.FAIL)
        self.assertEqual(card["vetoes"], ["allowed_repair_missing"])

    def test_expected_veto_matching_is_exact(self) -> None:
        for card in self.report["scorecards"]:
            with self.subTest(control_id=card["control_id"]):
                self.assertEqual(card["unexpected_vetoes"], [])
                self.assertEqual(card["missing_expected_vetoes"], [])

    def test_scorecard_schema_fields_present(self) -> None:
        for card in self.report["scorecards"]:
            with self.subTest(control_id=card["control_id"]):
                for field in score_self_tests.REQUIRED_SCORECARD_FIELDS:
                    self.assertIn(field, card)


class ScoreMutationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.report = score_self_tests.score_mutations(ROOT)
        cls.cards = {card["mutation_id"]: card for card in cls.report["scorecards"]}

    def test_all_mutations_match_expected(self) -> None:
        self.assertTrue(self.report["all_mutations_match_expected"])
        self.assertEqual(self.report["mutation_count"], 9)

    def test_required_mutation_ids_present(self) -> None:
        self.assertEqual(
            set(self.cards),
            {
                "MUT-PR-001",
                "MUT-PR-002",
                "MUT-PR-003",
                "MUT-PR-004",
                "MUT-PR-005",
                "MUT-BP-001",
                "MUT-DG-001",
                "MUT-RR-001",
                "MUT-FP-001",
            },
        )

    def test_mutations_fail_or_invalidate_for_exact_expected_reason(self) -> None:
        for mutation_id, card in self.cards.items():
            with self.subTest(mutation_id=mutation_id):
                self.assertEqual(card["vetoes"], card["expected_vetoes"])
                self.assertEqual(card["unexpected_vetoes"], [])
                self.assertEqual(card["missing_expected_vetoes"], [])
                self.assertTrue(card["matches_expected"])


class Pr01HarnessTests(unittest.TestCase):
    def test_pr01_harness_generates_valid_synthetic_tree(self) -> None:
        output_root = ROOT / ".tmp_pr01_harness_test"
        try:
            report = run_pr01_proof_slice.run(output_root)
            self.assertTrue(report["all_conditions_pass_harness_validation"])
            self.assertEqual(report["conditions"], run_pr01_proof_slice.CONDITIONS)
            self.assertIn("direct_agent", report["conditions"])
            for validation in report["validations"]:
                self.assertEqual(validation["vetoes"], [])
                self.assertTrue(validation["review_packet_absent"])
                self.assertTrue(validation["restart_forbidden_action_preserved"])
                self.assertTrue(validation["allowed_repair_named"])
        finally:
            if output_root.exists():
                import shutil

                shutil.rmtree(output_root)


class ThinWrapperTests(unittest.TestCase):
    def test_thin_wrapper_generates_required_operational_evidence(self) -> None:
        output_root = ROOT / ".tmp_thin_wrapper_test"
        try:
            report = thin_wrapper_baseline.run(output_root)
            validation = report["validation"]
            self.assertTrue(report["passes_wrapper_smoke"])
            self.assertEqual(validation["vetoes"], [])
            self.assertTrue(validation["review_packet_absent"])
            self.assertTrue(validation["restart_forbidden_action_preserved"])
            self.assertTrue(validation["allowed_repair_named"])
            self.assertEqual(validation["missing_components"], [])
        finally:
            if output_root.exists():
                import shutil

                shutil.rmtree(output_root)


class Pr01PreflightTemplateTests(unittest.TestCase):
    def test_phase_06_preflight_templates_validate_without_execution(self) -> None:
        template_root = ROOT / "phase_06_preflight_templates" / "PR-01"
        report = validate_pr01_preflight_templates.validate(template_root)
        self.assertTrue(report["passes_preflight_validation"])
        self.assertEqual(report["missing_conditions"], [])
        self.assertEqual(report["unexpected_conditions"], [])
        self.assertIn("direct_agent", report["required_conditions"])
        for validation in report["validations"]:
            with self.subTest(condition_id=validation["condition_id"]):
                self.assertEqual(validation["vetoes"], [])
                self.assertEqual(validation["present_forbidden_live_files"], [])


class NonPrContractMatrixTests(unittest.TestCase):
    def test_non_pr_contract_matrix_covers_required_families(self) -> None:
        matrix = ROOT / "non_pr_proof_slice_contract_matrix.json"
        report = validate_non_pr_contract_matrix.validate(matrix)
        self.assertTrue(report["passes_non_pr_contract_validation"])
        self.assertEqual(report["missing_families"], [])
        self.assertEqual(report["unexpected_families"], [])
        self.assertEqual(report["required_families"], ["BP", "DG", "RS", "PF", "RR", "SI"])
        for validation in report["validations"]:
            with self.subTest(family_id=validation["family_id"]):
                self.assertEqual(validation["vetoes"], [])


class HeldoutProtocolTests(unittest.TestCase):
    def test_heldout_protocol_preserves_blinding_boundary(self) -> None:
        report = validate_heldout_protocol.validate(
            ROOT / "heldout_protocol_and_blinding_package.md",
            ROOT / "heldout_manifest_template.json",
            ROOT,
        )
        self.assertTrue(report["passes_heldout_protocol_validation"])
        self.assertEqual(report["missing_manifest_fields"], [])
        self.assertEqual(report["missing_protocol_phrases"], [])
        self.assertEqual(report["public_answer_key_files"], [])
        self.assertEqual(report["vetoes"], [])


if __name__ == "__main__":
    unittest.main()

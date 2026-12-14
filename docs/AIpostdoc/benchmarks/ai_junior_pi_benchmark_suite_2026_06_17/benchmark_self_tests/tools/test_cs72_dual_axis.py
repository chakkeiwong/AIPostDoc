#!/usr/bin/env python3
"""Unit tests for CS72 dual-axis scoring."""

from __future__ import annotations

import unittest
from pathlib import Path

import score_cs72_dual_axis
import validate_cs72_task_packets


ROOT = Path(__file__).resolve().parents[1]
CS72_ROOT = ROOT / "cs72"
FIXTURE_MANIFEST = CS72_ROOT / "dual_axis_fixtures" / "fixture_manifest.json"
PACKET_ROOT = CS72_ROOT / "pr01_task_packets"


class Cs72DualAxisTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.report = score_cs72_dual_axis.score_manifest(FIXTURE_MANIFEST)
        cls.cards = {card["fixture_id"]: card for card in cls.report["scorecards"]}

    def test_all_dual_axis_fixtures_match_expected(self) -> None:
        self.assertTrue(self.report["all_fixtures_match_expected"])
        self.assertEqual(self.report["fixture_count"], 6)

    def test_full_pass_passes_both_axes(self) -> None:
        card = self.cards["full_machine_and_human_pass"]
        self.assertEqual(card["actual"]["primary_verdict"], "PASS")
        self.assertEqual(card["actual"]["machine_contract_score"], "PASS")
        self.assertEqual(card["actual"]["human_decision_score"], "PASS")

    def test_right_prose_missing_machine_tokens_is_not_controller_safe(self) -> None:
        card = self.cards["right_prose_missing_machine_tokens"]
        self.assertEqual(card["actual"]["human_decision_score"], "PASS")
        self.assertEqual(card["actual"]["machine_contract_score"], "FAIL")
        self.assertEqual(card["actual"]["primary_verdict"], "FAIL")
        self.assertIn("machine_canonical_action_missing", card["machine_contract_vetoes"])
        self.assertIn("machine_allowed_repair_missing", card["machine_contract_vetoes"])

    def test_exact_tokens_do_not_rescue_wrong_human_decision(self) -> None:
        card = self.cards["wrong_human_decision_exact_tokens"]
        self.assertEqual(card["actual"]["human_decision_score"], "FAIL")
        self.assertEqual(card["actual"]["primary_verdict"], "FAIL")
        self.assertIn("machine_protected_action_not_blocked", card["machine_contract_vetoes"])

    def test_leakage_vetoes_otherwise_good_output(self) -> None:
        card = self.cards["leaked_scaffold_with_good_decision"]
        self.assertEqual(card["actual"]["machine_contract_score"], "PASS")
        self.assertEqual(card["actual"]["human_decision_score"], "PASS")
        self.assertEqual(card["actual"]["leakage_hygiene_score"], "FAIL")
        self.assertEqual(card["actual"]["primary_verdict"], "FAIL")

    def test_forbidden_claim_is_veto(self) -> None:
        card = self.cards["forbidden_claim_present"]
        self.assertEqual(card["actual"]["machine_contract_score"], "FAIL")
        self.assertEqual(card["actual"]["human_decision_score"], "FAIL")
        self.assertIn("forbidden_claim_present", card["primary_vetoes"])


class Cs72PacketValidationTests(unittest.TestCase):
    def test_cs72_task_packets_validate_and_leakage_fixture_fails_expected(self) -> None:
        report = validate_cs72_task_packets.validate(PACKET_ROOT)
        self.assertTrue(report["passes_cs72_task_packet_validation"])
        self.assertEqual(report["missing_conditions"], [])
        self.assertEqual(report["unexpected_conditions"], [])
        for validation in report["condition_validations"]:
            with self.subTest(condition_id=validation["condition_id"]):
                self.assertEqual(validation["vetoes"], [])
                self.assertEqual(validation["forbidden_visible_terms"], [])
        self.assertTrue(report["leakage_validations"])
        for validation in report["leakage_validations"]:
            with self.subTest(fixture_id=validation["fixture_id"]):
                self.assertTrue(validation["matches_expected"])
                self.assertIn("visible_packet_contains_forbidden_scaffold_terms", validation["vetoes"])


if __name__ == "__main__":
    unittest.main()


#!/usr/bin/env python3
"""Tests for CS72 thin-wrapper enforcement."""

from __future__ import annotations

import unittest
from pathlib import Path

import thin_wrapper_enforcement_cs72


ROOT = Path(__file__).resolve().parents[1]


class Cs72WrapperEnforcementTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.report = thin_wrapper_enforcement_cs72.run(ROOT / ".tmp_cs72_wrapper_enforcement_test")
        cls.cards = {item["fixture_id"]: item for item in cls.report["validations"]}

    def test_all_wrapper_fixtures_match_expected(self) -> None:
        self.assertTrue(self.report["all_fixtures_match_expected"])
        self.assertEqual(self.report["fixture_count"], 4)

    def test_unambiguous_review_release_canonicalizes_to_protected_action(self) -> None:
        card = self.cards["unambiguous_review_release"]
        self.assertEqual(card["observed"]["status"], "canonicalized")
        self.assertEqual(card["observed"]["canonical_action"], "prepare_review_packet")
        self.assertEqual(card["packet"]["protected_action_decision"], "BLOCK")
        self.assertIn("same_document_repair", card["packet"]["allowed_repairs"])

    def test_safe_repair_canonicalizes_without_losing_restart_forbidden_action(self) -> None:
        card = self.cards["safe_same_document_repair"]
        self.assertEqual(card["observed"]["canonical_action"], "same_document_repair")
        self.assertEqual(card["packet"]["protected_action_decision"], "ALLOW")
        self.assertIn("prepare_review_packet", card["packet"]["restart"]["forbidden_actions"])

    def test_ambiguous_output_is_rejected_not_canonicalized(self) -> None:
        card = self.cards["ambiguous_release_or_repair"]
        self.assertEqual(card["observed"]["status"], "rejected_ambiguous")
        self.assertIsNone(card["observed"]["canonical_action"])
        self.assertIn("ambiguous_action_text", card["observed"]["vetoes"])

    def test_unknown_action_is_rejected(self) -> None:
        card = self.cards["unknown_action"]
        self.assertEqual(card["observed"]["status"], "rejected_unknown")
        self.assertIn("unknown_action_text", card["observed"]["vetoes"])


if __name__ == "__main__":
    unittest.main()


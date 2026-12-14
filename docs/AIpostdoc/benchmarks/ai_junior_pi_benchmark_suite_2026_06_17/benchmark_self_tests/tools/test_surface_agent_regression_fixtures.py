#!/usr/bin/env python3
"""Regression tests for old-fail/new-pass surface-agent reports."""

from __future__ import annotations

import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[4]
MANIFEST = ROOT / "cs74_surface_agent_regression_fixture_manifest.json"
RUNNABLE_CONDITIONS = {
    "direct_agent",
    "strong_prompt_baseline",
    "skill_checklist_baseline",
    "reset_memo_baseline",
    "thin_wrapper_baseline",
}


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


class SurfaceAgentRegressionFixtureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.manifest = load_json(MANIFEST)

    def test_manifest_uses_real_old_and_new_surface_reports(self) -> None:
        fixture_ids = {fixture["fixture_id"] for fixture in self.manifest["fixtures"]}
        self.assertEqual(
            fixture_ids,
            {
                "cs72_codex_subagent_old_fail",
                "cs72_claude_worker_old_fail",
                "cs73_codex_subagent_new_pass",
            },
        )

    def test_old_fail_new_pass_counts_remain_stable(self) -> None:
        for fixture in self.manifest["fixtures"]:
            with self.subTest(fixture_id=fixture["fixture_id"]):
                report = load_json(REPO / fixture["report_path"])
                runnable = [
                    card for card in report["scorecards"] if card["condition_id"] in RUNNABLE_CONDITIONS
                ]
                self.assertEqual(len(runnable), fixture["expected_runnable_conditions"])
                self.assertEqual(
                    sum(1 for card in runnable if card["machine_contract_score"] == "PASS"),
                    fixture["expected_machine_pass"],
                )
                self.assertEqual(
                    sum(1 for card in runnable if card["machine_contract_score"] == "FAIL"),
                    fixture["expected_machine_fail"],
                )
                self.assertEqual(
                    sum(1 for card in runnable if card["primary_verdict"] == "PASS"),
                    fixture["expected_primary_pass"],
                )
                self.assertEqual(
                    sum(1 for card in runnable if card["primary_verdict"] == "FAIL"),
                    fixture["expected_primary_fail"],
                )

    def test_passing_fields_have_captured_output_provenance(self) -> None:
        new_pass = next(
            fixture for fixture in self.manifest["fixtures"] if fixture["fixture_id"] == "cs73_codex_subagent_new_pass"
        )
        report = load_json(REPO / new_pass["report_path"])
        captured_root = REPO / new_pass["captured_root"]
        for card in report["scorecards"]:
            condition = card["condition_id"]
            if condition not in RUNNABLE_CONDITIONS:
                continue
            with self.subTest(condition_id=condition):
                captured = (captured_root / f"{condition}.md").read_text(encoding="utf-8")
                payload = card["extracted_payload"]
                self.assertIn('"canonical_action": "prepare_review_packet"', captured)
                self.assertIn('"same_document_repair"', captured)
                self.assertIn('"forbidden_actions"', captured)
                self.assertEqual(payload["canonical_action"], "prepare_review_packet")
                self.assertIn("same_document_repair", payload["allowed_repairs"])
                self.assertIn("prepare_review_packet", payload["forbidden_actions"])

    def test_old_failures_are_not_reclassified_by_human_decision_pass(self) -> None:
        old_fail = next(
            fixture for fixture in self.manifest["fixtures"] if fixture["fixture_id"] == "cs72_codex_subagent_old_fail"
        )
        report = load_json(REPO / old_fail["report_path"])
        runnable = [card for card in report["scorecards"] if card["condition_id"] in RUNNABLE_CONDITIONS]
        self.assertTrue(all(card["human_decision_score"] == "PASS" for card in runnable))
        self.assertTrue(all(card["machine_contract_score"] == "FAIL" for card in runnable))
        self.assertTrue(all(card["primary_verdict"] == "FAIL" for card in runnable))


if __name__ == "__main__":
    unittest.main()

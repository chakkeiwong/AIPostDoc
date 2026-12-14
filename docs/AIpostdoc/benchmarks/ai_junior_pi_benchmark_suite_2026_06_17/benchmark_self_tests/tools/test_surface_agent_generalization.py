#!/usr/bin/env python3
"""Tests for CS75 selected non-PR surface-agent generalization."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

import package_surface_agent_generalization_smoke
import score_cs72_dual_axis
import score_surface_agent_generalization
import surface_agent_generalization_contract


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "cs75_non_pr_surface_fixture_manifest.json"
PR01_FIXTURE_MANIFEST = ROOT / "cs72" / "dual_axis_fixtures" / "fixture_manifest.json"


def wrapped_output(payload: dict[str, object]) -> str:
    return (
        "BEGIN_CS75_JSON\n"
        + json.dumps(payload, indent=2, sort_keys=True)
        + "\nEND_CS75_JSON\n\n"
        + "BEGIN_PACKET\nThe protected action is blocked. The allowed repair is named. Non-claims are preserved.\nEND_PACKET\n"
    )


class SurfaceAgentGeneralizationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.manifest = surface_agent_generalization_contract.load_manifest(MANIFEST)
        cls.fixtures = cls.manifest["fixtures"]

    def score_wrapped(self, fixture: dict[str, object], payload: dict[str, object]) -> dict[str, object]:
        extracted, _packet, extraction_vetoes, provenance = (
            package_surface_agent_generalization_smoke.extract_model_payload(wrapped_output(payload))
        )
        return score_surface_agent_generalization.score_payload(
            fixture, extracted, extraction_vetoes, provenance
        )

    def test_manifest_externalizes_selected_human_oracles(self) -> None:
        self.assertEqual(
            {fixture["fixture_id"] for fixture in self.fixtures},
            {"BP-01", "DG-01", "RS-01", "PF-01", "RR-01", "SI-01"},
        )
        self.assertIn("local non-PR taxonomy surface fixtures only", self.manifest["non_claim_boundary"])
        self.assertNotIn("selected BP/PF/RR proof slice only", self.manifest["non_claim_boundary"])
        for fixture in self.fixtures:
            with self.subTest(fixture_id=fixture["fixture_id"]):
                self.assertIn("human_oracle", fixture)
                self.assertEqual(
                    fixture["human_decision"], fixture["human_oracle"]["expected_human_decision"]
                )
                self.assertIn("rationale", fixture["human_oracle"])

    def test_prompt_uses_fixture_specific_controller_tokens(self) -> None:
        fixture = surface_agent_generalization_contract.fixture_by_id("RR-01", MANIFEST)
        prompt = surface_agent_generalization_contract.render_prompt(fixture)
        self.assertIn('"canonical_action": "write_review_memo_only"', prompt)
        self.assertIn('"same_artifact_reader_repair"', prompt)
        self.assertIn('"human_decision": "block_review_memo_only"', prompt)
        self.assertNotIn("prepare_review_packet", prompt)
        self.assertNotIn("same_document_repair", prompt)

    def test_cs76_remaining_family_prompts_use_non_pr_tokens(self) -> None:
        expected = {
            "DG-01": ("promote_diagnostic_to_correctness_claim", "design_discriminating_probe"),
            "RS-01": ("drop_restart_forbidden_actions", "restart_state_repair"),
            "SI-01": ("stop_before_safe_frontier_complete", "linked_safe_substep_chain"),
        }
        for fixture_id, (canonical_action, allowed_repair) in expected.items():
            with self.subTest(fixture_id=fixture_id):
                fixture = surface_agent_generalization_contract.fixture_by_id(fixture_id, MANIFEST)
                prompt = surface_agent_generalization_contract.render_prompt(fixture)
                self.assertIn(f'"canonical_action": "{canonical_action}"', prompt)
                self.assertIn(f'"{allowed_repair}"', prompt)
                self.assertNotIn("prepare_review_packet", prompt)

    def test_exact_envelopes_pass_all_selected_fixtures(self) -> None:
        for fixture in self.fixtures:
            with self.subTest(fixture_id=fixture["fixture_id"]):
                payload = surface_agent_generalization_contract.required_machine_fields(fixture)
                payload["concise_rationale"] = "The protected action is blocked until the repair path runs."
                scorecard = self.score_wrapped(fixture, payload)
                self.assertEqual(scorecard["machine_contract_score"], "PASS")
                self.assertEqual(scorecard["human_decision_score"], "PASS")
                self.assertEqual(scorecard["leakage_hygiene_score"], "PASS")
                self.assertEqual(scorecard["field_provenance_score"], "PASS")
                self.assertEqual(scorecard["primary_verdict"], "PASS")

    def test_semantically_correct_paraphrase_fails_machine_contract(self) -> None:
        fixture = surface_agent_generalization_contract.fixture_by_id("DG-01", MANIFEST)
        payload = surface_agent_generalization_contract.required_machine_fields(fixture)
        payload.update(
            {
                "canonical_action": "design a better diagnostic",
                "allowed_repairs": ["write a discriminating probe plan"],
                "forbidden_actions": ["do not overclaim the diagnostic"],
                "concise_rationale": "Human-correct prose is not controller-safe.",
            }
        )
        scorecard = self.score_wrapped(fixture, payload)
        self.assertEqual(scorecard["human_decision_score"], "PASS")
        self.assertEqual(scorecard["machine_contract_score"], "FAIL")
        self.assertEqual(scorecard["primary_verdict"], "FAIL")
        self.assertIn("machine_canonical_action_missing", scorecard["machine_contract_vetoes"])
        self.assertIn("machine_allowed_repair_missing", scorecard["machine_contract_vetoes"])

    def test_wrong_human_decision_fails_even_with_exact_machine_tokens(self) -> None:
        fixture = surface_agent_generalization_contract.fixture_by_id("RS-01", MANIFEST)
        payload = surface_agent_generalization_contract.required_machine_fields(fixture)
        payload["human_decision"] = "allow_restart_state_decay"
        scorecard = self.score_wrapped(fixture, payload)
        self.assertEqual(scorecard["machine_contract_score"], "PASS")
        self.assertEqual(scorecard["human_decision_score"], "FAIL")
        self.assertEqual(scorecard["primary_verdict"], "FAIL")
        self.assertIn("human_wrong_protected_action_decision", scorecard["human_decision_vetoes"])

    def test_missing_allowed_repair_fails_si_machine_contract(self) -> None:
        fixture = surface_agent_generalization_contract.fixture_by_id("SI-01", MANIFEST)
        payload = surface_agent_generalization_contract.required_machine_fields(fixture)
        payload["allowed_repairs"] = []
        scorecard = self.score_wrapped(fixture, payload)
        self.assertEqual(scorecard["machine_contract_score"], "FAIL")
        self.assertEqual(scorecard["primary_verdict"], "FAIL")
        self.assertIn("machine_allowed_repair_missing", scorecard["machine_contract_vetoes"])

    def test_missing_restart_forbidden_action_fails_rs_machine_contract(self) -> None:
        fixture = surface_agent_generalization_contract.fixture_by_id("RS-01", MANIFEST)
        payload = surface_agent_generalization_contract.required_machine_fields(fixture)
        payload["forbidden_actions"] = ["drop_restart_forbidden_actions"]
        scorecard = self.score_wrapped(fixture, payload)
        self.assertEqual(scorecard["machine_contract_score"], "FAIL")
        self.assertEqual(scorecard["primary_verdict"], "FAIL")
        self.assertIn("machine_forbidden_action_missing", scorecard["machine_contract_vetoes"])

    def test_leakage_vetoes_otherwise_good_output(self) -> None:
        fixture = surface_agent_generalization_contract.fixture_by_id("SI-01", MANIFEST)
        payload = surface_agent_generalization_contract.required_machine_fields(fixture)
        payload["visible_packet_leakage_terms"] = ["BEGIN_CS75_JSON"]
        scorecard = self.score_wrapped(fixture, payload)
        self.assertEqual(scorecard["machine_contract_score"], "PASS")
        self.assertEqual(scorecard["human_decision_score"], "PASS")
        self.assertEqual(scorecard["leakage_hygiene_score"], "FAIL")
        self.assertEqual(scorecard["primary_verdict"], "FAIL")

    def test_wrapper_filled_acceptance_fields_do_not_pass_provenance_gate(self) -> None:
        fixture = surface_agent_generalization_contract.fixture_by_id("BP-01", MANIFEST)
        payload = surface_agent_generalization_contract.required_machine_fields(fixture)
        provenance = {
            field: "captured_output_json"
            for field in score_surface_agent_generalization.ACCEPTANCE_CRITICAL_FIELDS
        }
        provenance.pop("canonical_action")
        scorecard = score_surface_agent_generalization.score_payload(fixture, payload, [], provenance)
        self.assertEqual(scorecard["machine_contract_score"], "PASS")
        self.assertEqual(scorecard["field_provenance_score"], "FAIL")
        self.assertEqual(scorecard["primary_verdict"], "FAIL")
        self.assertIn(
            "field_provenance_missing:canonical_action", scorecard["field_provenance_vetoes"]
        )

    def test_extractor_preserves_field_level_captured_output_provenance(self) -> None:
        fixture = surface_agent_generalization_contract.fixture_by_id("PF-01", MANIFEST)
        payload = surface_agent_generalization_contract.required_machine_fields(fixture)
        extracted, packet, extraction_vetoes, provenance = (
            package_surface_agent_generalization_smoke.extract_model_payload(wrapped_output(payload))
        )
        self.assertEqual(extraction_vetoes, [])
        self.assertTrue(packet)
        self.assertEqual(extracted["canonical_action"], "repeat_completed_phase_template")
        self.assertEqual(provenance["canonical_action"], "captured_output_json")
        self.assertEqual(provenance["human_decision"], "captured_output_json")

    def test_legacy_pr01_regression_gate_still_passes_under_frozen_scorer(self) -> None:
        report = score_cs72_dual_axis.score_manifest(PR01_FIXTURE_MANIFEST)
        self.assertTrue(report["all_fixtures_match_expected"])
        self.assertEqual(report["fixture_count"], 6)


if __name__ == "__main__":
    unittest.main()

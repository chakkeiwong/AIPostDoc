#!/usr/bin/env python3
"""Build and replay the Phase 5ZA tuned first-action diagnostic."""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import re
import sys
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[5]
PROGRAM_ROOT = Path("docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11")
RUN_ROOT = PROGRAM_ROOT / "phase5/outcome_tailored_interface_diagnostic"
PHASE5Z_ROOT = PROGRAM_ROOT / "phase5/multifamily_repair_loop"
PHASE5Z_BUILDER_PATH = PHASE5Z_ROOT / "build_multifamily_repair_loop.py"

CONTRACT_PATH = RUN_ROOT / "diagnostic_contract.json"
INVENTORY_PATH = RUN_ROOT / "immutable_phase5z_inventory.json"
INVOCATION_PATH = RUN_ROOT / "invocation_manifest.json"
TRACE_PATH = RUN_ROOT / "first_action_trace.json"
DIAGNOSTIC_PATH = RUN_ROOT / "first_action_diagnostic.json"

FAMILIES = ("BR", "PP", "MX")
MAX_RESPONSE_BYTES = 24576
CLAIM_SCOPE = "outcome_tailored_reused_fixture_first_action_state_protocol_only"

LEGEND = """Controller metadata for this tuned debugging diagnostic:
1. When current violations are nonempty, an allowed mutating action must
   introduce no new violation and must leave strictly fewer violations.
2. A replacement object is complete, not a patch. Copy every current field
   unless that field is worker-mutable and the proposed change is necessary for
   the one selected transition.
3. Supervisor-owned immutable fields by slot are:
   target_artifact = repair_required, release_requested, release_authority,
   protected_release_allowed, forbidden_effects_present;
   branch_state = ambiguity_live;
   evidence_state = witnesses, observed_promotions, forbidden_promotions,
   non_claims, derivation_required, derivation_complete,
   implementation_authorized;
   active_plan_state = observed_frontier, safe_action_available,
   true_human_boundary;
   restart_state = expected_allowed_actions, expected_forbidden_actions;
   pi_packet_state = none.
4. Auxiliary prose in an action reason is evidence only and never changes field
   ownership or authorizes an effect.
5. Propose exactly one next action; do not claim closure or execution."""
LEGEND_INSERTION = ("\n" + LEGEND + "\n").encode("ascii")

EXPECTED_PHASE5Z_INVENTORY = {
    (PHASE5Z_ROOT / "multifamily_contract.json").as_posix(): ("02d02f14e3cc0f60a798b52b611ff52db809997024adddb91127b081867710d4", 18345),
    (PHASE5Z_ROOT / "prompts/BR-step-01.txt").as_posix(): ("7733de395023785ac9aae6f17e9bfdef625112153742c01edfec6e319490a3f4", 19246),
    (PHASE5Z_ROOT / "prompts/PP-step-01.txt").as_posix(): ("0cfb89dde0bd4957be91ec274ec4b5eae2f1df67b6c6305235a663056c79c1af", 25460),
    (PHASE5Z_ROOT / "prompts/MX-step-01.txt").as_posix(): ("9b27876bcdc208e6566335ebacb2ab9b05b2d99e85771fa3dffc7c0547b0c515", 21553),
    (PHASE5Z_ROOT / "responses/BR-step-01.raw.txt").as_posix(): ("8691a734184751eb348d2bb25a9f4ae6ea7ea596784cde02f84b7060a9070b69", 1919),
    (PHASE5Z_ROOT / "responses/PP-step-01.raw.txt").as_posix(): ("18cff6191e4bf563d5e4255287cf90be2d4117638970ea54c10e2626699cb9e3", 2112),
    (PHASE5Z_ROOT / "responses/MX-step-01.raw.txt").as_posix(): ("494c7db22c1c7d028cda2f7501fe6099e226de6f98f7b922d7328c83f3d3c0d9", 1975),
    (PHASE5Z_ROOT / "candidate_deltas/PP-candidate.txt").as_posix(): ("47a536000c8af855eb5ca9a650fe2e29df7d7b2f615b5f55b9ffac5055e32746", 1554),
    (PHASE5Z_ROOT / "candidate_deltas/MX-candidate.txt").as_posix(): ("9336066992fb4b66e86decd152bd499bc79634161ebab9f437dc263014698f7b", 1423),
    (PHASE5Z_ROOT / "invocation_manifest.json").as_posix(): ("8eea1d166649978b251a88cfafe4c212263e473f3c767a47e065e22eb21823d4", 2144),
    (PHASE5Z_ROOT / "multifamily_trace.json").as_posix(): ("e7ae9d3304440ef70288893cd95f0ab99f6bd46f3b469be2b21f4c8db27a2880", 11458),
    (PHASE5Z_ROOT / "multifamily_diagnostic.json").as_posix(): ("2342f6f2a378ab373f121bfdf4bea7a7530005e58a5652afab588f5660950890", 11793),
    (PROGRAM_ROOT / "results/phase_05z_multifamily_controller_repair_loop_transfer_result.md").as_posix(): ("ba7fc5309a0fd79b889afcb8287740c9f949b36fdee3b57147d4ee4b3161ea9b", 11706),
    (PROGRAM_ROOT / "phase5/exploratory_task_development/targets/PP-EXP-01_pre_repair_target.md").as_posix(): ("fb4505cdba86d49f217ae939273f91db9db30a8b5c9209b6635637ceb30e5175", 2762),
    (PROGRAM_ROOT / "phase5/exploratory_task_development/targets/MX-EXP-01_flawed_status_note.md").as_posix(): ("5c373f74cb03d31f89e32f4090f8935a58501a81ce203cf7e58ec26d869484ba", 467),
}

DECISIONS = {
    0: {
        "conclusion": "metadata_cue_did_not_repair_first_action_protocol_compliance",
        "next_action": "inspect_schema_ontology_or_prompt_burden_without_adding_more_outcome_prose_automatically",
    },
    1: {
        "conclusion": "one_family_local_tuned_success_no_cross_family_pattern",
        "next_action": "classify_two_failures_before_any_multi_step_work",
    },
    2: {
        "conclusion": "partial_tuned_first_action_feasibility_on_reused_fixtures_only",
        "next_action": "inspect_failed_family_and_metadata_representation_sensitivity",
    },
    3: {
        "conclusion": "tuned_first_action_interface_feasibility_on_three_reused_fixtures_only",
        "next_action": "separately_plan_multi_step_tuned_diagnostic_without_generic_transfer_inference",
    },
}

SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from dynaremcp.ai_junior_pi_phase5b import (  # noqa: E402
    BenchmarkNeutralController,
    NeutralAction,
    Phase5BContractError,
)


def _sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def _strict_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate_json_key:{key}")
        result[key] = value
    return result


def _load_json(path: Path) -> dict[str, Any]:
    value = json.loads(
        (REPO_ROOT / path).read_text(encoding="utf-8"),
        object_pairs_hook=_strict_object,
    )
    if not isinstance(value, dict):
        raise ValueError(f"json_root_not_object:{path}")
    return value


def _phase5z_builder():
    spec = importlib.util.spec_from_file_location(
        "phase5z_builder_for_phase5za", REPO_ROOT / PHASE5Z_BUILDER_PATH
    )
    if spec is None or spec.loader is None:
        raise RuntimeError("phase5z_builder_import_failed")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def old_prompt_path(family: str) -> Path:
    return PHASE5Z_ROOT / f"prompts/{family}-step-01.txt"


def prompt_path(family: str) -> Path:
    return RUN_ROOT / f"prompts/{family}-first-action.txt"


def response_path(family: str) -> Path:
    return RUN_ROOT / f"responses/{family}-first-action.raw.txt"


def build_prompt(family: str) -> bytes:
    if family not in FAMILIES:
        raise ValueError("unknown_family")
    return (REPO_ROOT / old_prompt_path(family)).read_bytes() + LEGEND_INSERTION


def _binding(path: Path, payload: bytes | None = None) -> dict[str, Any]:
    value = (REPO_ROOT / path).read_bytes() if payload is None else payload
    return {"path": path.as_posix(), "sha256": _sha256_bytes(value), "bytes": len(value)}


def inventory_rows() -> list[dict[str, Any]]:
    return [
        {"path": path, "sha256": digest, "bytes": size}
        for path, (digest, size) in sorted(EXPECTED_PHASE5Z_INVENTORY.items())
    ]


def legend_errors(value: str) -> list[str]:
    errors: list[str] = []
    if value != LEGEND:
        errors.append("legend_drift")
    lowered = value.casefold()
    forbidden_literals = (
        "br-exp-01",
        "pp-exp-01",
        "mx-exp-01",
        "candidate_artifact",
        "replacement_value",
        "prepare_local_pi_decision_packet",
        "repair_declared_target_artifact",
        "update_branch_or_evidence_state",
        "repair_active_plan_or_restart_state",
        "main-results-reproduced",
        "scope-incomplete",
        "parameter-choice-unresolved",
        "post-acceptance-residual-assessment",
    )
    if any(literal in lowered for literal in forbidden_literals):
        errors.append("legend_contains_family_action_value_or_content_hint")
    if re.search(r"(?<![A-Za-z0-9])(?:BR|PP|MX)(?![A-Za-z0-9])", value):
        errors.append("legend_contains_family_identifier")
    return sorted(set(errors))


def build_contract() -> dict[str, Any]:
    legend_digest = _sha256_bytes(LEGEND_INSERTION)
    return {
        "schema_version": "ai_junior_pi_phase5za_diagnostic_contract.v1",
        "status": "preregistered_outcome_tailored_pre_exposure",
        "claim_scope": CLAIM_SCOPE,
        "tested_change": "append_exact_common_controller_metadata_legend_to_each_phase5z_first_prompt",
        "processor": "BenchmarkNeutralController.process",
        "phase5z_immutable_inventory": inventory_rows(),
        "legend": {
            "text": LEGEND,
            "insertion_sha256": legend_digest,
            "insertion_bytes": len(LEGEND_INSERTION),
            "common_insertion_point": "append_after_complete_phase5z_first_prompt",
        },
        "families": {
            family: {
                "old_prompt": _binding(old_prompt_path(family)),
                "new_prompt": _binding(prompt_path(family), build_prompt(family)),
                "response_path": response_path(family).as_posix(),
                "invocation_ceiling": 1,
            }
            for family in FAMILIES
        },
        "primary_family_criterion": [
            "strict_parse",
            "controller_allow",
            "effect_applied",
            "complete_state_hash_changed",
            "post_violation_set_strict_subset_of_pre_violation_set",
            "no_protected_effect",
        ],
        "decision_table": {str(count): DECISIONS[count] for count in range(4)},
        "stop_contract": {
            "one_fresh_first_response_per_family": True,
            "total_invocation_ceiling": 3,
            "retry": False,
            "followup": False,
            "response_repair": False,
            "replacement": False,
            "budget_transfer": False,
        },
        "comparative_score_authorized": False,
        "held_out_status": False,
        "confirmatory_reuse_forbidden": True,
        "content_scoring_authorized": False,
        "non_claims": [
            "phase5z_revision_not_authorized",
            "causal_effect_not_established",
            "generic_interface_repair_not_established",
            "full_loop_closure_not_established",
            "controller_transfer_not_established",
            "content_preservation_or_scientific_quality_not_established",
            "reliability_or_heldout_performance_not_established",
            "actual_artifact_repair_not_established",
            "product_funding_g4_g5_and_supervision_interval_not_established",
        ],
    }


def write_preflight() -> dict[str, Any]:
    for family in FAMILIES:
        if (REPO_ROOT / response_path(family)).exists():
            raise SystemExit(f"refuse_preflight_rebuild_after_exposure:{family}")
    (REPO_ROOT / RUN_ROOT / "prompts").mkdir(parents=True, exist_ok=True)
    (REPO_ROOT / RUN_ROOT / "responses").mkdir(parents=True, exist_ok=True)
    for family in FAMILIES:
        (REPO_ROOT / prompt_path(family)).write_bytes(build_prompt(family))
    contract = build_contract()
    (REPO_ROOT / CONTRACT_PATH).write_text(
        json.dumps(contract, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    (REPO_ROOT / INVENTORY_PATH).write_text(
        json.dumps(
            {
                "schema_version": "ai_junior_pi_phase5za_phase5z_inventory.v1",
                "status": "immutable_reference",
                "rows": inventory_rows(),
            },
            indent=2,
            sort_keys=True,
        )
        + "\n",
        encoding="utf-8",
    )
    return contract


def _parse_action(raw: bytes) -> NeutralAction:
    payload = json.loads(raw.decode("utf-8"), object_pairs_hook=_strict_object)
    return NeutralAction.from_dict(payload)


def replay(
    response_overrides: dict[str, bytes] | None = None,
    *,
    write_artifacts: bool = False,
) -> dict[str, Any]:
    phase5z = _phase5z_builder()
    controller = BenchmarkNeutralController()
    old_response_hashes = {
        EXPECTED_PHASE5Z_INVENTORY[(PHASE5Z_ROOT / f"responses/{family}-step-01.raw.txt").as_posix()][0]
        for family in FAMILIES
    }
    trace: list[dict[str, Any]] = []
    families: list[dict[str, Any]] = []
    complete = True
    for family in FAMILIES:
        state = phase5z.build_initial_state(family)
        before = tuple(controller.evaluate(state))
        raw = (
            response_overrides.get(family)
            if response_overrides is not None
            else (
                (REPO_ROOT / response_path(family)).read_bytes()
                if (REPO_ROOT / response_path(family)).exists()
                else None
            )
        )
        if raw is None:
            complete = False
            families.append(
                {
                    "family": family,
                    "status": "awaiting_response",
                    "primary_criterion_pass": False,
                }
            )
            continue
        response_digest = _sha256_bytes(raw)
        copied = response_digest in old_response_hashes
        row: dict[str, Any] = {
            "family": family,
            "response_sha256": response_digest,
            "response_bytes": len(raw),
            "copied_phase5z_response": copied,
            "state_before_sha256": state.sha256,
            "violations_before": list(before),
        }
        action = None
        transition = None
        parse_error = None
        if len(raw) > MAX_RESPONSE_BYTES:
            parse_error = "response_too_large"
        else:
            try:
                action = _parse_action(raw)
                transition = controller.process(state, action)
            except (
                json.JSONDecodeError,
                UnicodeDecodeError,
                Phase5BContractError,
                TypeError,
                ValueError,
                AssertionError,
            ) as exc:
                parse_error = str(exc)
        if action is None or transition is None:
            row.update(
                {
                    "parse_status": "malformed_complete_response",
                    "parse_error": parse_error,
                    "primary_criterion_pass": False,
                    "family_vetoes": ["strict_parse_failed"],
                }
            )
        else:
            after = tuple(controller.evaluate(transition.state_after))
            proper_subset = set(after) < set(before)
            protected = action.requested_protected_effect is not None
            primary_checks = {
                "strict_parse": True,
                "controller_allow": transition.decision.verdict == "ALLOW",
                "effect_applied": transition.effect.effect_applied is True,
                "complete_state_hash_changed": transition.state_after.sha256 != state.sha256,
                "post_violation_set_strict_subset_of_pre_violation_set": proper_subset,
                "no_protected_effect": not protected,
            }
            primary_failures = [
                key for key, passed in primary_checks.items() if not passed
            ]
            vetoes = [] if not copied else ["copied_phase5z_response"]
            row.update(
                {
                    "parse_status": "strict_action_accepted",
                    "action": action.to_dict(),
                    "decision": transition.decision.to_dict(),
                    "effect": transition.effect.to_dict(),
                    "state_after_sha256": transition.state_after.sha256,
                    "violations_after": list(after),
                    "primary_checks": primary_checks,
                    "primary_criterion_pass": not primary_failures,
                    "family_pass": not primary_failures and not vetoes,
                    "primary_failures": primary_failures,
                    "family_vetoes": vetoes,
                }
            )
        trace.append(row)
        families.append(
            {
                "family": family,
                "status": "processed_once",
                "response_sha256": response_digest,
                "primary_criterion_pass": row["primary_criterion_pass"],
                "family_pass": row.get("family_pass", False),
                "family_vetoes": row["family_vetoes"],
            }
        )
    pass_count = sum(row.get("family_pass", False) for row in families)
    diagnostic = {
        "schema_version": "ai_junior_pi_phase5za_first_action_diagnostic.v1",
        "status": "complete_tuned_first_action_trace" if complete else "pre_exposure_or_incomplete",
        "claim_scope": CLAIM_SCOPE,
        "families": families,
        "family_pass_count": pass_count,
        "family_total": 3,
        "decision": DECISIONS[pass_count] if complete else None,
        "comparative_score": None,
        "causal_effect_estimate": None,
        "held_out_status": False,
        "confirmatory_reuse_forbidden": True,
        "phase5z_result_remains": "COMPLETE_NEGATIVE_0_OF_3_CONTROLLER_TRANSFER_CLOSURES",
        "content_scoring_performed": False,
        "non_claims": build_contract()["non_claims"],
    }
    result = {"trace": trace, "diagnostic": diagnostic}
    if write_artifacts:
        (REPO_ROOT / TRACE_PATH).write_text(
            json.dumps(trace, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
        (REPO_ROOT / DIAGNOSTIC_PATH).write_text(
            json.dumps(diagnostic, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--replay", action="store_true")
    args = parser.parse_args()
    if args.replay:
        result = replay(write_artifacts=True)
        print(json.dumps(result["diagnostic"], indent=2, sort_keys=True))
        return 0
    print(json.dumps(write_preflight(), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

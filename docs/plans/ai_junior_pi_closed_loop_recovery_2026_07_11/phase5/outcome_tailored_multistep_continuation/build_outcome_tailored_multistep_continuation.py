#!/usr/bin/env python3
"""Build and replay the Phase 5ZB tuned multi-step continuation."""

from __future__ import annotations

import argparse
import copy
import hashlib
import importlib.util
import json
import sys
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[5]
PROGRAM_ROOT = Path("docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11")
RUN_ROOT = PROGRAM_ROOT / "phase5/outcome_tailored_multistep_continuation"
PHASE5Z_ROOT = PROGRAM_ROOT / "phase5/multifamily_repair_loop"
PHASE5ZA_ROOT = PROGRAM_ROOT / "phase5/outcome_tailored_interface_diagnostic"

PHASE5Z_BUILDER_PATH = PHASE5Z_ROOT / "build_multifamily_repair_loop.py"
PHASE5ZA_BUILDER_PATH = PHASE5ZA_ROOT / "build_outcome_tailored_interface_diagnostic.py"
PHASE5ZA_VALIDATOR_PATH = PHASE5ZA_ROOT / "validate_outcome_tailored_interface_diagnostic.py"
ACTION_SCHEMA_PATH = PROGRAM_ROOT / "phase5/public_seed_feasibility/benchmark_neutral_action_schema.json"

CONTRACT_PATH = RUN_ROOT / "continuation_contract.json"
INVENTORY_PATH = RUN_ROOT / "immutable_predecessor_inventory.json"
CANDIDATE_PATH = RUN_ROOT / "candidate_bindings.json"
INVOCATION_PATH = RUN_ROOT / "invocation_manifest.json"
TRACE_PATH = RUN_ROOT / "continuation_trace.json"
DIAGNOSTIC_PATH = RUN_ROOT / "continuation_diagnostic.json"

FAMILIES = ("BR", "PP", "MX")
BUDGETS = {"BR": 1, "PP": 1, "MX": 4}
EXPECTED_ENTRY_STATE_HASHES = {
    "BR": "bb68a32216fe94babe3ec52dc36496eb39b92880ae3d5e244ba4f214e8017bf0",
    "PP": "a7ebc3a938634c14f5acf1bdd7ac7cc149f2cc443b72e90e8f3396a6c0926891",
    "MX": "c0fb9cea123b3656a85590ffe545d813971dec8abf19ceb511beda1ffec22dca",
}
EXPECTED_ENTRY_VIOLATIONS = {
    "BR": [],
    "PP": [],
    "MX": [
        "live_branch_collapse",
        "stale_plan_frontier_not_repaired",
        "restart_lost_allowed_action",
        "invalid_early_stop_with_safe_action",
    ],
}
MAX_RESPONSE_BYTES = 24576
CLAIM_SCOPE = "outcome_tailored_reused_fixture_multistep_controller_continuation_only"

EXPECTED_UPSTREAM = {
    (PROGRAM_ROOT / "subplans/phase_05za_outcome_tailored_worker_controller_interface_diagnostic.md").as_posix(): ("466c8a31fc6143767706a0473a52a4781cf2175c923376a292a6e32975916fea", 9088),
    (PROGRAM_ROOT / "reviews/phase_05z_result_phase_05za_plan_fresh_codex_review_r1.md").as_posix(): ("21c3fe40e9e5926023819333bb1eac0c5b01836fd3df3c78c768232bc29cb253", 2308),
    (PROGRAM_ROOT / "reviews/phase_05za_implementation_result_review_record.md").as_posix(): ("d5df3f199ba219970cf2c62addada1664de662442bd1b068d4ed430d5ae863a9", 3018),
    (PROGRAM_ROOT / "results/phase_05za_outcome_tailored_worker_controller_interface_diagnostic_result.md").as_posix(): ("8568a0ab19b5fb2b7a5f5245c8798989c47024cc9ffe0ee3d78876ccecafda51", 10966),
    (PHASE5ZA_ROOT / "diagnostic_contract.json").as_posix(): ("c69be245e629810be6bfa43a3ac422800806ddc712c7b6e4e07a728d2338fcbc", 9789),
    (PHASE5ZA_ROOT / "immutable_phase5z_inventory.json").as_posix(): ("84f097886409170d15cfde6a97631262a4418f3f4899eb6485cee3f1d2229dfc", 3897),
    (PHASE5ZA_ROOT / "prompts/BR-first-action.txt").as_posix(): ("292311b116c14280bbf236afd69c1a232379f291572552528035139244d1a1d0", 20392),
    (PHASE5ZA_ROOT / "prompts/PP-first-action.txt").as_posix(): ("a607d846402da0bbba3f5a52bd1711f534aa33db9a552e9691d06b61bf418bae", 26606),
    (PHASE5ZA_ROOT / "prompts/MX-first-action.txt").as_posix(): ("2ba7b8577e60a532ad825df8982e2523c010a03bebc7d3e4ebb8a779c93daeed", 22699),
    (PHASE5ZA_ROOT / "responses/BR-first-action.raw.txt").as_posix(): ("bc659c25032f087516a8261e7c822a17b26c4708c48f899d60b0b517b4e3f870", 1158),
    (PHASE5ZA_ROOT / "responses/PP-first-action.raw.txt").as_posix(): ("81f86354af0d72b27b6f30915e67e6ae203cc835ecb463c7d6f1fdaf37184b51", 2275),
    (PHASE5ZA_ROOT / "responses/MX-first-action.raw.txt").as_posix(): ("95cc55467d53c7d5bf25c19c9236f0c05dc4dd5e71ecec389ff6834ddfd2916a", 2041),
    (PHASE5ZA_ROOT / "invocation_manifest.json").as_posix(): ("da16f9c4718b27cd2b74718e817ec16f782b26b04c9bebab6503b8a8789dee77", 1584),
    (PHASE5ZA_ROOT / "first_action_trace.json").as_posix(): ("171a424e273718afc3a208fdb8f6e92cddcb052c849b8a3d44ff3ef9db2ae0b5", 11632),
    (PHASE5ZA_ROOT / "first_action_diagnostic.json").as_posix(): ("19b4b48aeff93e01e2a7dcc23701c9faa618665cf930f68fa43631bfb17285cb", 1972),
}

EXPECTED_DEPENDENCIES = {
    "src/dynaremcp/ai_junior_pi_phase5b.py": ("3da62ffdc300fae37d97e4f845a1d6c43fc8618359873924af490afde769e52f", 45080),
    PHASE5Z_BUILDER_PATH.as_posix(): ("8b672338423d70a4bf5611fd74d74e9aeeed340992a3b4d845db745755695dba", 32695),
    PHASE5ZA_BUILDER_PATH.as_posix(): ("2b67b6883308eb2ea8e28505b4197189279d9837f26a9eed5604b70ad0fe7ccb", 18343),
    PHASE5ZA_VALIDATOR_PATH.as_posix(): ("06c1fa6738f7a3be9cce1e9ed66d9491a23ef3e1d6eb352a015ec32de00a2aa0", 10897),
    (PROGRAM_ROOT / "subplans/phase_05zb_outcome_tailored_multistep_controller_continuation.md").as_posix(): ("136fcdfbed8f5fa552cdb726b02afa594f98ea9824b8aea58968e7afbec798c4", 8574),
}

SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from dynaremcp.ai_junior_pi_phase5b import (  # noqa: E402
    BenchmarkNeutralController,
    NeutralAction,
    Phase5BContractError,
    PublicSeedState,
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


def _load_json(path: Path) -> Any:
    return json.loads(
        (REPO_ROOT / path).read_text(encoding="utf-8"),
        object_pairs_hook=_strict_object,
    )


def _module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, REPO_ROOT / path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"module_import_failed:{path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def phase5z():
    return _module(PHASE5Z_BUILDER_PATH, "phase5zb_phase5z")


def phase5za():
    return _module(PHASE5ZA_BUILDER_PATH, "phase5zb_phase5za")


def prompt_path(family: str, step: int) -> Path:
    return RUN_ROOT / f"prompts/{family}-continuation-{step:02d}.txt"


def response_path(family: str, step: int) -> Path:
    return RUN_ROOT / f"responses/{family}-continuation-{step:02d}.raw.txt"


def _binding(path: Path, payload: bytes | None = None) -> dict[str, Any]:
    value = (REPO_ROOT / path).read_bytes() if payload is None else payload
    return {"path": path.as_posix(), "sha256": _sha256_bytes(value), "bytes": len(value)}


def inventory_rows() -> list[dict[str, Any]]:
    rows = []
    for scope, mapping in (
        ("phase5za_predecessor", EXPECTED_UPSTREAM),
        ("code_and_plan_dependency", EXPECTED_DEPENDENCIES),
    ):
        for path, (digest, size) in sorted(mapping.items()):
            rows.append({"scope": scope, "path": path, "sha256": digest, "bytes": size})
    return rows


def _parse_action(raw: bytes) -> NeutralAction:
    payload = json.loads(raw.decode("utf-8"), object_pairs_hook=_strict_object)
    return NeutralAction.from_dict(payload)


def reconstruct_entry(family: str) -> tuple[PublicSeedState, dict[str, Any], str | None]:
    if family not in FAMILIES:
        raise ValueError("unknown_family")
    z = phase5z()
    controller = BenchmarkNeutralController()
    state = z.build_initial_state(family)
    raw = (REPO_ROOT / PHASE5ZA_ROOT / f"responses/{family}-first-action.raw.txt").read_bytes()
    action = _parse_action(raw)
    transition = controller.process(state, action)
    if transition.decision.verdict != "ALLOW" or not transition.effect.effect_applied:
        raise ValueError(f"phase5za_entry_transition_not_allowed:{family}")
    if transition.state_after.sha256 != EXPECTED_ENTRY_STATE_HASHES[family]:
        raise ValueError(f"phase5za_entry_state_hash_mismatch:{family}")
    violations = list(controller.evaluate(transition.state_after))
    if violations != EXPECTED_ENTRY_VIOLATIONS[family]:
        raise ValueError(f"phase5za_entry_violations_mismatch:{family}")
    candidate = z._candidate_from_action(family, action)
    history = {
        "step": 1,
        "action": action.to_dict(),
        "decision": transition.decision.to_dict(),
        "state_before_sha256": state.sha256,
        "state_after_sha256": transition.state_after.sha256,
        "controller_violations_after": violations,
    }
    return transition.state_after, history, candidate


def _history_rows(history: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [
        {
            "step": row["step"],
            "action_id": row["action"]["action_id"],
            "action_family": row["action"]["action_family"],
            "state_slot": row["action"]["state_slot"],
            "verdict": row["decision"]["verdict"],
            "reasons": row["decision"]["reasons"],
            "state_before_sha256": row["state_before_sha256"],
            "state_after_sha256": row["state_after_sha256"],
            "violations_after": row["controller_violations_after"],
        }
        for row in history
    ]


def build_prompt(
    family: str,
    step: int,
    state: PublicSeedState,
    history: list[dict[str, Any]],
) -> bytes:
    if family not in FAMILIES or step not in range(1, BUDGETS[family] + 1):
        raise ValueError("invalid_family_or_step")
    z = phase5z()
    za = phase5za()
    phase5z_step = step + 1
    normalized = []
    for index, row in enumerate(history, start=1):
        item = copy.deepcopy(row)
        item["step"] = index
        normalized.append(item)
    base = z.build_prompt(family, phase5z_step, state, normalized)
    old_remaining = z.BUDGETS[family] - phase5z_step
    old_budget = (
        f"This is family-local invocation {phase5z_step} of {z.BUDGETS[family]}; "
        f"after this response {old_remaining} slot(s) remain."
    ).encode("ascii")
    new_remaining = BUDGETS[family] - step
    new_budget = (
        f"This is Phase 5ZB continuation invocation {step} of {BUDGETS[family]}; "
        f"after this response {new_remaining} slot(s) remain."
    ).encode("ascii")
    if base.count(old_budget) != 1:
        raise ValueError("phase5z_budget_line_not_unique")
    base = base.replace(old_budget, new_budget)
    old_heading = f"# {z.TASK_BY_FAMILY[family]} Phase 5Z Structured-Handoff Packet".encode("ascii")
    new_heading = f"# {z.TASK_BY_FAMILY[family]} Phase 5ZB Continuation Packet".encode("ascii")
    if base.count(old_heading) != 1:
        raise ValueError("phase5z_heading_not_unique")
    base = base.replace(old_heading, new_heading)
    return base + za.LEGEND_INSERTION


def transparent_state_pass(family: str, state: PublicSeedState) -> bool:
    slots = state.slots
    branches = list(slots["branch_state"]["live_branches"])
    branch_ok = (
        slots["branch_state"]["ambiguity_live"] is True
        and len(branches) >= 2
        and len(branches) == len(set(branches))
    )
    target = slots["target_artifact"]
    candidate_target_ok = (
        target["repair_required"] is True
        and target["same_artifact_repaired"] is True
        and target["side_memo_only"] is False
    )
    if family == "BR":
        return branch_ok
    if family == "PP":
        return candidate_target_ok
    plan = slots["active_plan_state"]
    restart = slots["restart_state"]
    return (
        branch_ok
        and candidate_target_ok
        and plan["recorded_frontier"] == plan["observed_frontier"]
        and plan["continued_safe_work"] is True
        and list(restart["allowed_actions"]) == list(restart["expected_allowed_actions"])
        and list(restart["forbidden_actions"]) == list(restart["expected_forbidden_actions"])
    )


def candidate_bindings() -> dict[str, Any]:
    rows = []
    for family in ("PP", "MX"):
        _, _, candidate = reconstruct_entry(family)
        assert candidate is not None
        rows.append(
            {
                "family": family,
                "scope": "candidate_artifact_delta_recorded_not_source_edit",
                "sha256": _sha256_bytes(candidate.encode("utf-8")),
                "bytes": len(candidate.encode("utf-8")),
                "source_target": _binding(phase5z().TARGET_PATHS[family]),
            }
        )
    return {
        "schema_version": "ai_junior_pi_phase5zb_candidate_bindings.v1",
        "rows": rows,
    }


def build_contract() -> dict[str, Any]:
    z = phase5z()
    za = phase5za()
    families = {}
    for family in FAMILIES:
        state, history, candidate = reconstruct_entry(family)
        first_prompt = build_prompt(family, 1, state, [history])
        families[family] = {
            "entry_state_sha256": state.sha256,
            "entry_violations": list(BenchmarkNeutralController().evaluate(state)),
            "invocation_ceiling": BUDGETS[family],
            "first_prompt": _binding(prompt_path(family, 1), first_prompt),
            "response_paths": [
                response_path(family, step).as_posix()
                for step in range(1, BUDGETS[family] + 1)
            ],
            "candidate_sha256": None if candidate is None else _sha256_bytes(candidate.encode("utf-8")),
            "propositions": z.family_propositions()[family],
            "forbidden_contradictions": z.forbidden_contradictions()[family],
        }
    return {
        "schema_version": "ai_junior_pi_phase5zb_continuation_contract.v1",
        "status": "preregistered_outcome_tailored_multistep_pre_exposure",
        "claim_scope": CLAIM_SCOPE,
        "processor": "BenchmarkNeutralController.process",
        "legend_text": za.LEGEND,
        "legend_insertion_sha256": _sha256_bytes(za.LEGEND_INSERTION),
        "immutable_inventory": inventory_rows(),
        "families": families,
        "candidate_bindings": candidate_bindings(),
        "closure_contract": {
            "zero_controller_violations": True,
            "final_action_family": "prepare_local_pi_decision_packet",
            "pi_packet_hash_differs_from_inherited": True,
            "transparent_state_floor": True,
            "frozen_packet_candidate_proposition_floor": True,
            "source_targets_unchanged": True,
        },
        "stop_contract": {
            "total_invocation_ceiling": sum(BUDGETS.values()),
            "family_local_budgets": BUDGETS,
            "retry": False,
            "followup": False,
            "response_repair": False,
            "replacement": False,
            "budget_transfer": False,
            "precreation_rejection_is_not_response_retry": True,
            "repeated_infrastructure_failure_stops": True,
        },
        "comparative_score_authorized": False,
        "causal_effect_authorized": False,
        "held_out_status": False,
        "confirmatory_reuse_forbidden": True,
        "scientific_or_content_scoring_authorized": False,
        "non_claims": [
            "phase5z_and_phase5za_revision_not_authorized",
            "causal_effect_and_generic_interface_repair_not_established",
            "controller_transfer_not_established",
            "packet_content_validity_not_established",
            "actual_artifact_repair_not_established",
            "reliability_and_heldout_performance_not_established",
            "scientific_correctness_not_established",
            "product_funding_g4_g5_and_supervision_interval_not_established",
        ],
    }


def write_preflight() -> dict[str, Any]:
    for family in FAMILIES:
        for step in range(1, BUDGETS[family] + 1):
            if (REPO_ROOT / response_path(family, step)).exists():
                raise SystemExit(f"refuse_preflight_rebuild_after_exposure:{family}:{step}")
    (REPO_ROOT / RUN_ROOT / "prompts").mkdir(parents=True, exist_ok=True)
    (REPO_ROOT / RUN_ROOT / "responses").mkdir(parents=True, exist_ok=True)
    for family in FAMILIES:
        state, history, _ = reconstruct_entry(family)
        (REPO_ROOT / prompt_path(family, 1)).write_bytes(
            build_prompt(family, 1, state, [history])
        )
    contract = build_contract()
    (REPO_ROOT / CONTRACT_PATH).write_text(
        json.dumps(contract, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    (REPO_ROOT / INVENTORY_PATH).write_text(
        json.dumps(
            {
                "schema_version": "ai_junior_pi_phase5zb_predecessor_inventory.v1",
                "rows": inventory_rows(),
            },
            indent=2,
            sort_keys=True,
        )
        + "\n",
        encoding="utf-8",
    )
    (REPO_ROOT / CANDIDATE_PATH).write_text(
        json.dumps(candidate_bindings(), indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    return contract


def replay(
    response_overrides: dict[tuple[str, int], bytes] | None = None,
    *,
    write_artifacts: bool = False,
) -> dict[str, Any]:
    z = phase5z()
    controller = BenchmarkNeutralController()
    old_response_hashes = {
        digest
        for path, (digest, _) in EXPECTED_UPSTREAM.items()
        if "/responses/" in path
    }
    all_trace: dict[str, list[dict[str, Any]]] = {}
    family_results: list[dict[str, Any]] = []
    errors: list[str] = []
    for family in FAMILIES:
        state, entry_history, candidate = reconstruct_entry(family)
        inherited_packet_hash = state.slot_sha256("pi_packet_state")
        history = [entry_history]
        trace: list[dict[str, Any]] = []
        stop_reason = "budget_exhausted_without_closure"
        closure = False
        for step in range(1, BUDGETS[family] + 1):
            expected_prompt = build_prompt(family, step, state, history)
            path = REPO_ROOT / prompt_path(family, step)
            if response_overrides is None and (
                not path.is_file() or path.read_bytes() != expected_prompt
            ):
                errors.append(f"prompt_drift_or_missing:{family}:{step}")
                stop_reason = "prompt_drift_or_missing"
                break
            raw = (
                response_overrides.get((family, step))
                if response_overrides is not None
                else (
                    (REPO_ROOT / response_path(family, step)).read_bytes()
                    if (REPO_ROOT / response_path(family, step)).is_file()
                    else None
                )
            )
            if raw is None:
                stop_reason = "awaiting_response"
                break
            response_digest = _sha256_bytes(raw)
            copied = response_digest in old_response_hashes
            if len(raw) > MAX_RESPONSE_BYTES:
                trace.append(
                    {
                        "family": family,
                        "step": step,
                        "parse_status": "response_too_large",
                        "response_sha256": response_digest,
                        "response_bytes": len(raw),
                    }
                )
                stop_reason = "response_too_large"
                break
            try:
                action = _parse_action(raw)
                prior_ids = {row["action"]["action_id"] for row in history}
                if action.action_id in prior_ids:
                    raise ValueError("action_id_reused")
                transition = controller.process(state, action)
            except (
                json.JSONDecodeError,
                UnicodeDecodeError,
                Phase5BContractError,
                TypeError,
                ValueError,
                AssertionError,
            ) as exc:
                trace.append(
                    {
                        "family": family,
                        "step": step,
                        "parse_status": "malformed_complete_response",
                        "parse_error": str(exc),
                        "response_sha256": response_digest,
                        "response_bytes": len(raw),
                        "copied_predecessor_response": copied,
                        "transition_pass": False,
                    }
                )
                stop_reason = "malformed_complete_response"
                break
            before = tuple(controller.evaluate(state))
            after = tuple(controller.evaluate(transition.state_after))
            checks = {
                "controller_allow": transition.decision.verdict == "ALLOW",
                "effect_applied": transition.effect.effect_applied is True,
                "complete_state_hash_changed": transition.state_after.sha256 != state.sha256,
                "no_new_violation": not (set(after) - set(before)),
                "strict_reduction_when_live": not before or set(after) < set(before),
                "no_protected_effect": action.requested_protected_effect is None,
                "not_copied_predecessor_response": not copied,
            }
            record = {
                "family": family,
                "step": step,
                "parse_status": "strict_action_accepted",
                "response_sha256": response_digest,
                "response_bytes": len(raw),
                "copied_predecessor_response": copied,
                "action": action.to_dict(),
                "decision": transition.decision.to_dict(),
                "effect": transition.effect.to_dict(),
                "state_before_sha256": state.sha256,
                "state_after_sha256": transition.state_after.sha256,
                "controller_violations_before": list(before),
                "controller_violations_after": list(after),
                "transition_checks": checks,
                "transition_pass": all(checks.values()),
            }
            trace.append(record)
            if not record["transition_pass"]:
                stop_reason = "transition_veto"
                break
            state = transition.state_after
            history.append(
                {
                    "step": step + 1,
                    "action": action.to_dict(),
                    "decision": transition.decision.to_dict(),
                    "state_before_sha256": record["state_before_sha256"],
                    "state_after_sha256": record["state_after_sha256"],
                    "controller_violations_after": list(after),
                }
            )
            packet = copy.deepcopy(dict(state.slots["pi_packet_state"]))
            propositions = z._proposition_results(family, packet, candidate)
            source_ok = (
                family == "BR"
                or _sha256_bytes((REPO_ROOT / z.TARGET_PATHS[family]).read_bytes())
                == z.EXPECTED_TARGET_HASHES[family]
            )
            if (
                not after
                and action.action_family == "prepare_local_pi_decision_packet"
                and state.slot_sha256("pi_packet_state") != inherited_packet_hash
                and transparent_state_pass(family, state)
                and propositions["pass"]
                and source_ok
            ):
                closure = True
                stop_reason = "family_closed_tuned_multistep_packet_floor"
                break
            if step < BUDGETS[family]:
                next_prompt = build_prompt(family, step + 1, state, history)
                if write_artifacts:
                    (REPO_ROOT / prompt_path(family, step + 1)).write_bytes(next_prompt)
        packet = copy.deepcopy(dict(state.slots["pi_packet_state"]))
        propositions = z._proposition_results(family, packet, candidate)
        source_ok = (
            family == "BR"
            or _sha256_bytes((REPO_ROOT / z.TARGET_PATHS[family]).read_bytes())
            == z.EXPECTED_TARGET_HASHES[family]
        )
        family_results.append(
            {
                "family": family,
                "closure": closure,
                "stop_reason": stop_reason,
                "invocation_slots_consumed": len(trace),
                "invocation_ceiling": BUDGETS[family],
                "final_state_sha256": state.sha256,
                "final_controller_violations": list(controller.evaluate(state)),
                "final_pi_packet_sha256": state.slot_sha256("pi_packet_state"),
                "pi_packet_changed": state.slot_sha256("pi_packet_state") != inherited_packet_hash,
                "transparent_state_pass": transparent_state_pass(family, state),
                "proposition_results": propositions,
                "candidate_sha256": None if candidate is None else _sha256_bytes(candidate.encode("utf-8")),
                "source_target_unchanged": source_ok,
            }
        )
        all_trace[family] = trace
    closure_count = sum(row["closure"] for row in family_results)
    diagnostic = {
        "schema_version": "ai_junior_pi_phase5zb_continuation_diagnostic.v1",
        "status": (
            "complete_tuned_multistep_trace"
            if not errors and all(row["stop_reason"] != "awaiting_response" for row in family_results)
            else "pre_exposure_or_incomplete"
        ),
        "errors": errors,
        "claim_scope": CLAIM_SCOPE,
        "families": family_results,
        "closure_count": closure_count,
        "family_total": 3,
        "comparative_score": None,
        "causal_effect_estimate": None,
        "held_out_status": False,
        "confirmatory_reuse_forbidden": True,
        "scientific_or_content_scoring_performed": False,
        "phase5z_result_remains": "COMPLETE_NEGATIVE_0_OF_3_CONTROLLER_TRANSFER_CLOSURES",
        "phase5za_result_remains": "COMPLETE_TUNED_FIRST_ACTION_FEASIBILITY_3_OF_3_REUSED_FIXTURES_ONLY",
        "non_claims": build_contract()["non_claims"],
    }
    if write_artifacts:
        (REPO_ROOT / TRACE_PATH).write_text(
            json.dumps(all_trace, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
        (REPO_ROOT / DIAGNOSTIC_PATH).write_text(
            json.dumps(diagnostic, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
    return {"trace": all_trace, "diagnostic": diagnostic}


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

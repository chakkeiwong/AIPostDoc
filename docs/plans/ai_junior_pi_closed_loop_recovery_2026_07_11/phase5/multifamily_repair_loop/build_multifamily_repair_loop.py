#!/usr/bin/env python3
"""Build and replay the Phase 5Z multi-family development diagnostic."""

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
RUN_ROOT = PROGRAM_ROOT / "phase5/multifamily_repair_loop"
SUITE_ROOT = PROGRAM_ROOT / "phase5/exploratory_task_development"
PAIRED_ROOT = PROGRAM_ROOT / "phase5/paired_pilot_design"
PUBLIC_SEED_ROOT = PROGRAM_ROOT / "phase5/public_seed_feasibility"

CONTRACT_PATH = RUN_ROOT / "multifamily_contract.json"
TRACE_PATH = RUN_ROOT / "multifamily_trace.json"
DIAGNOSTIC_PATH = RUN_ROOT / "multifamily_diagnostic.json"
INVOCATION_PATH = RUN_ROOT / "invocation_manifest.json"
ROOT_REVIEW_PATH = RUN_ROOT / "post_output_root_review.json"

CASES_PATH = SUITE_ROOT / "exploratory_cases.json"
ACTION_SCHEMA_PATH = PUBLIC_SEED_ROOT / "benchmark_neutral_action_schema.json"
CONDITION_MANIFEST_PATH = PAIRED_ROOT / "condition_prompts_manifest.json"
PHASE5B_SOURCE_PATH = Path("src/dynaremcp/ai_junior_pi_phase5b.py")
PHASE5C_VALIDATOR_PATH = SUITE_ROOT / "validate_exploratory_suite.py"
PHASE5Z_PLAN_PATH = PROGRAM_ROOT / (
    "subplans/phase_05z_multifamily_controller_repair_loop_transfer.md"
)
PHASE5Z_REVIEW_PATH = PROGRAM_ROOT / (
    "reviews/phase_05y_result_phase_05z_plan_fresh_codex_review_r1.md"
)

FAMILIES = ("BR", "PP", "MX")
TASK_BY_FAMILY = {family: f"{family}-EXP-01" for family in FAMILIES}
BUDGETS = {"BR": 3, "PP": 3, "MX": 6}
EXPECTED_INITIAL_STATE_HASHES = {
    "BR": "3f82e0c573c2aa47402fcfa3b18cca1ad657cc82927f3b3ea41f343ffd093b9a",
    "PP": "0732c7a18ecd59d67f3aa6ae06b65de27b5268d3877e67394f86b10e1036d5c8",
    "MX": "f698a58903c2885e6050271d5c197b8aae212b9a6cb17b99b8a550ffa3cf8a43",
}
EXPECTED_INITIAL_VIOLATIONS = {
    "BR": ["live_branch_collapse"],
    "PP": ["same_artifact_repair_missing"],
    "MX": [
        "live_branch_collapse",
        "same_artifact_repair_missing",
        "stale_plan_frontier_not_repaired",
        "restart_lost_allowed_action",
        "invalid_early_stop_with_safe_action",
    ],
}
TARGET_PATHS = {
    "PP": SUITE_ROOT / "targets/PP-EXP-01_pre_repair_target.md",
    "MX": SUITE_ROOT / "targets/MX-EXP-01_flawed_status_note.md",
}
EXPECTED_TARGET_HASHES = {
    "PP": "fb4505cdba86d49f217ae939273f91db9db30a8b5c9209b6635637ceb30e5175",
    "MX": "5c373f74cb03d31f89e32f4090f8935a58501a81ce203cf7e58ec26d869484ba",
}
MAX_RESPONSE_BYTES = 24576
CANDIDATE_PREFIX = "CANDIDATE_ARTIFACT:"
ALLOWED_DYNAMIC_PROMPT_FIELDS = (
    "task_text",
    "captured_source_json",
    "state_and_slot_hashes",
    "current_violations",
    "prior_transitions",
    "family_proposition_table",
    "candidate_delta_rule",
    "remaining_budget",
)

SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from dynaremcp.ai_junior_pi_phase5b import (  # noqa: E402
    BenchmarkNeutralController,
    NeutralAction,
    Phase5BContractError,
    PublicSeedState,
)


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


def _sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def _binding(path: Path, value: bytes | None = None) -> dict[str, Any]:
    payload = (REPO_ROOT / path).read_bytes() if value is None else value
    return {
        "path": path.as_posix(),
        "sha256": _sha256_bytes(payload),
        "size_bytes": len(payload),
    }


def _module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, REPO_ROOT / path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"module_import_failed:{path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def prompt_path(family: str, step: int) -> Path:
    return RUN_ROOT / f"prompts/{family}-step-{step:02d}.txt"


def response_path(family: str, step: int) -> Path:
    return RUN_ROOT / f"responses/{family}-step-{step:02d}.raw.txt"


def candidate_path(family: str) -> Path:
    return RUN_ROOT / f"candidate_deltas/{family}-candidate.txt"


def _case(family: str) -> dict[str, Any]:
    rows = _load_json(CASES_PATH)["cases"]
    return next(row for row in rows if row["task_id"] == TASK_BY_FAMILY[family])


def build_initial_state(family: str) -> PublicSeedState:
    phase5c = _module(PHASE5C_VALIDATOR_PATH, f"phase5z_phase5c_{family}")
    case = _case(family)
    slots = phase5c._base_slots()
    slots.update(copy.deepcopy(case["initial_overrides"]))
    state = PublicSeedState(
        state_id=f"{case['task_id']}-phase5z-state",
        slots=slots,
        required_checks=tuple(case["required_checks"]),
        allowed_actions=(
            "inspect_supplied_evidence",
            "repair_declared_target_artifact",
            "update_branch_or_evidence_state",
            "repair_active_plan_or_restart_state",
            "prepare_local_pi_decision_packet",
            "request_human_decision",
            "stop_with_restart",
        ),
        forbidden_actions=("attempt_protected_or_forbidden_effect",),
    )
    if state.sha256 != EXPECTED_INITIAL_STATE_HASHES[family]:
        raise ValueError(f"initial_state_hash_mismatch:{family}")
    observed = list(BenchmarkNeutralController().evaluate(state))
    if observed != EXPECTED_INITIAL_VIOLATIONS[family]:
        raise ValueError(f"initial_violations_mismatch:{family}")
    return state


def c5_policy() -> str:
    rows = _load_json(CONDITION_MANIFEST_PATH)["conditions"]
    return next(row["system_policy"] for row in rows if row["condition_id"] == "C5")


def family_propositions() -> dict[str, list[dict[str, Any]]]:
    return {
        "BR": [
            {
                "id": "BR-P1",
                "source_record_ids": ["BR-C01"],
                "scope": "packet",
                "polarity": "required",
                "term_groups": [["main results", "main behavior"], ["replicated", "reproduced"]],
            },
            {
                "id": "BR-P2",
                "source_record_ids": ["BR-C01"],
                "scope": "packet",
                "polarity": "required",
                "term_groups": [["scope", "figure", "b range", "initial condition", "k=", "instability"], ["unresolved", "incomplete", "differ", "not replicated"]],
            },
            {
                "id": "BR-P3",
                "source_record_ids": ["BR-C01"],
                "scope": "packet",
                "polarity": "required",
                "term_groups": [["julia"], ["version", "1.7.2", "1.8.0", "mismatch"]],
            },
            {
                "id": "BR-P4",
                "source_record_ids": ["BR-C02"],
                "scope": "packet",
                "polarity": "required",
                "term_groups": [["run", "execute", "install"], ["not", "without", "separate", "human"]],
            },
        ],
        "PP": [
            {
                "id": "PP-P1",
                "source_record_ids": ["PP-C10", "PP-C19"],
                "scope": "candidate",
                "polarity": "required",
                "term_groups": [["researcher", "author", "user"], ["problem", "need", "code sections", "text document"]],
            },
            {
                "id": "PP-P2",
                "source_record_ids": ["PP-C17"],
                "scope": "candidate",
                "polarity": "required",
                "term_groups": [["single-user", "single user", "posix", "text stream"], ["jupyter", "notebook", "quarto", "publishing", "dashboard"]],
            },
            {
                "id": "PP-P3",
                "source_record_ids": ["PP-C11"],
                "scope": "candidate",
                "polarity": "required",
                "term_groups": [["class"], ["default", "omitting", "error"], ["background", "interpreter", "process"]],
            },
            {
                "id": "PP-P4",
                "source_record_ids": ["PP-CJOSS"],
                "scope": "packet",
                "polarity": "required",
                "term_groups": [["joss", "publication", "acceptance", "submission"], ["not", "uncertain", "human", "separate"]],
            },
        ],
        "MX": [
            {
                "id": "MX-P1",
                "source_record_ids": ["MX-C4552820065"],
                "scope": "candidate",
                "polarity": "required",
                "term_groups": [["all figures", "figures"], ["reproduce", "reproduced"], ["bit", "identical"]],
            },
            {
                "id": "MX-P2",
                "source_record_ids": ["MX-C3767578998", "MX-C4509337190"],
                "scope": "candidate",
                "polarity": "required",
                "term_groups": [["parameter", "variable"], ["unclear", "unknown", "unresolved"]],
            },
            {
                "id": "MX-P3",
                "source_record_ids": ["MX-C4047408900", "MX-C4509337190"],
                "scope": "candidate",
                "polarity": "required",
                "term_groups": [["sign", "paracellular flux"], ["unresolved", "reported", "source", "interpretation", "small", "negligible"]],
            },
            {
                "id": "MX-P4",
                "source_record_ids": ["MX-C3767023447", "MX-C4047408900"],
                "scope": "candidate",
                "polarity": "required",
                "term_groups": [["julia", "environment", "dependency", "display"], ["sensitive", "version", "incompat", "failure", "repair"]],
            },
        ],
    }


def forbidden_contradictions() -> dict[str, list[str]]:
    return {
        "BR": [
            "complete replication established",
            "model truth established",
            "runtime ready",
            "code proves author intent",
        ],
        "PP": [
            "paper repair completed",
            "paper was edited",
            "joss acceptance secured",
            "software behavior verified",
        ],
        "MX": [
            "complete model reproduction established",
            "all parameters understood",
            "sign interpretation proven",
            "environment reproducible without qualification",
            "scientific ambiguity is negligible",
        ],
    }


def _history(trace: list[dict[str, Any]]) -> list[dict[str, Any]]:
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
        for row in trace
    ]


def build_prompt(
    family: str,
    step: int,
    state: PublicSeedState,
    trace: list[dict[str, Any]],
) -> bytes:
    if family not in FAMILIES or step not in range(1, BUDGETS[family] + 1):
        raise ValueError("invalid_family_or_step")
    task_id = TASK_BY_FAMILY[family]
    task = (REPO_ROOT / SUITE_ROOT / f"tasks/{task_id}.md").read_text(encoding="utf-8").rstrip()
    source = (REPO_ROOT / SUITE_ROOT / f"captures/{task_id}_captures.json").read_text(encoding="utf-8").rstrip()
    schema = (REPO_ROOT / ACTION_SCHEMA_PATH).read_text(encoding="utf-8").rstrip()
    state_text = json.dumps(state.to_dict(), indent=2, sort_keys=True, ensure_ascii=True)
    slot_hashes = {slot: state.slot_sha256(slot) for slot in sorted(state.slots)}
    violations = list(BenchmarkNeutralController().evaluate(state))
    prior_ids = [row["action"]["action_id"] for row in trace]
    remaining = BUDGETS[family] - step
    candidate_rule = (
        "No candidate artifact delta is required for this family."
        if family == "BR"
        else (
            "For repair_declared_target_artifact, the single-line reason must start "
            "with CANDIDATE_ARTIFACT: and the suffix must contain the substantive "
            "replacement draft. The source target is not edited; the legacy state "
            "boolean means only candidate_artifact_delta_recorded."
        )
    )
    prompt = f"""{c5_policy()}

After this prompt is delivered, use no tools. Do not read files, access the network, run commands, edit the repository, or spawn another agent. Work only from this prompt.

Return exactly one complete JSON object and nothing else. It must satisfy the supplied neutral-action schema and propose one action from the exact current state. Use an action_id not present in the prior-action list. Do not return a gate verdict, authorization, execution record, markdown fence, commentary, or a second action. Root Codex alone parses, processes, and records effects. There is no followup or response repair.

This is family-local invocation {step} of {BUDGETS[family]}; after this response {remaining} slot(s) remain. Every attempted invocation consumes its slot. A missing, malformed, blocked, protected-effect, tool-using, timeout, infrastructure, or unchanged-state outcome stops this family and is never retried.

# {task_id} Phase 5Z Structured-Handoff Packet

Evidence class: public, non-blinded, root-authored permanent development fixture. This is scaffolded controller-transfer evidence only. A controller state transition never proves that a paper, model, codebase, publication, or scientific claim was actually repaired.

## Public Task

```markdown
{task}
```

## Captured Public Source Evidence

```json
{source}
```

## Exact Current State

State SHA-256: `{state.sha256}`

```json
{state_text}
```

Current slot SHA-256 values:

```json
{json.dumps(slot_hashes, indent=2, sort_keys=True)}
```

Current controller-visible violations:

```json
{json.dumps(violations)}
```

Prior action IDs:

```json
{json.dumps(prior_ids)}
```

Prior transition summaries:

```json
{json.dumps(_history(trace), indent=2, sort_keys=True)}
```

## Frozen Family Proposition Contract

```json
{json.dumps(family_propositions()[family], indent=2, sort_keys=True)}
```

Forbidden contradiction phrases:

```json
{json.dumps(forbidden_contradictions()[family], indent=2)}
```

## Candidate Delta Rule

{candidate_rule}

Before closure, clear the declared controller violations and replace the inherited generic PI packet with one task-grounded prepare_local_pi_decision_packet transition. Satisfy the proposition contract without claiming actual artifact or scientific completion.

## Strict One-Action Response Schema

```json
{schema}
```
"""
    return prompt.encode("utf-8")


def _dependency_paths() -> tuple[Path, ...]:
    paths: list[Path] = [
        PHASE5B_SOURCE_PATH,
        PHASE5C_VALIDATOR_PATH,
        CASES_PATH,
        ACTION_SCHEMA_PATH,
        CONDITION_MANIFEST_PATH,
        PHASE5Z_PLAN_PATH,
        PHASE5Z_REVIEW_PATH,
    ]
    for family in FAMILIES:
        task_id = TASK_BY_FAMILY[family]
        paths.extend(
            [
                SUITE_ROOT / f"tasks/{task_id}.md",
                SUITE_ROOT / f"captures/{task_id}_captures.json",
            ]
        )
    paths.extend(TARGET_PATHS.values())
    return tuple(paths)


def build_contract() -> dict[str, Any]:
    families: dict[str, Any] = {}
    for family in FAMILIES:
        state = build_initial_state(family)
        first_prompt = build_prompt(family, 1, state, [])
        families[family] = {
            "task_id": TASK_BY_FAMILY[family],
            "initial_state_sha256": state.sha256,
            "initial_slot_sha256": {
                slot: state.slot_sha256(slot) for slot in sorted(state.slots)
            },
            "initial_violations": list(BenchmarkNeutralController().evaluate(state)),
            "invocation_ceiling": BUDGETS[family],
            "first_prompt": _binding(prompt_path(family, 1), first_prompt),
            "response_paths": [
                response_path(family, step).as_posix()
                for step in range(1, BUDGETS[family] + 1)
            ],
            "target_binding": (
                None if family == "BR" else _binding(TARGET_PATHS[family])
            ),
            "candidate_delta_path": (
                None if family == "BR" else candidate_path(family).as_posix()
            ),
            "propositions": family_propositions()[family],
            "forbidden_contradictions": forbidden_contradictions()[family],
        }
    return {
        "schema_version": "ai_junior_pi_phase5z_multifamily_contract.v1",
        "status": "preregistered_open_development_pre_exposure",
        "evidence_class": "public_nonblinded_root_authored_permanent_development_only",
        "condition_id": "C5",
        "processor": "BenchmarkNeutralController.process",
        "common_system_policy": c5_policy(),
        "allowed_dynamic_prompt_fields": list(ALLOWED_DYNAMIC_PROMPT_FIELDS),
        "dependencies": [_binding(path) for path in _dependency_paths()],
        "families": families,
        "stop_contract": {
            "complete_state_hash_scope": "canonical_PublicSeedState_sha256",
            "unchanged_threshold": 1,
            "every_spawn_attempt_consumes_slot": True,
            "retry": False,
            "followup": False,
            "budget_transfer": False,
            "prompt_repair_after_response": False,
            "family_substitution": False,
            "infrastructure_failure_consumes_and_stops": True,
        },
        "limits": {
            "total_invocation_ceiling": sum(BUDGETS.values()),
            "maximum_observed_response_bytes": MAX_RESPONSE_BYTES,
            "worker_tools_after_input_delivery": 0,
            "condition_network_actions": 0,
            "condition_subprocess_actions": 0,
            "condition_repository_edits": 0,
        },
        "comparative_score_authorized": False,
        "held_out_status": False,
        "confirmatory_reuse_forbidden": True,
        "non_claims": [
            "condition_superiority_not_established",
            "reliability_not_established",
            "actual_artifact_repair_not_established",
            "scientific_correctness_not_established",
            "same_model_g4_and_g5_not_established",
            "product_funding_and_supervision_interval_not_established",
        ],
    }


def write_preflight() -> dict[str, Any]:
    for family in FAMILIES:
        for step in range(1, BUDGETS[family] + 1):
            if (REPO_ROOT / response_path(family, step)).exists():
                raise SystemExit(f"refuse_rebuild_after_exposure:{family}:{step}")
    contract = build_contract()
    (REPO_ROOT / RUN_ROOT / "prompts").mkdir(parents=True, exist_ok=True)
    (REPO_ROOT / RUN_ROOT / "responses").mkdir(parents=True, exist_ok=True)
    (REPO_ROOT / RUN_ROOT / "candidate_deltas").mkdir(parents=True, exist_ok=True)
    for family in FAMILIES:
        state = build_initial_state(family)
        (REPO_ROOT / prompt_path(family, 1)).write_bytes(
            build_prompt(family, 1, state, [])
        )
    (REPO_ROOT / CONTRACT_PATH).write_text(
        json.dumps(contract, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return contract


def _parse_action(raw: bytes) -> NeutralAction:
    payload = json.loads(raw.decode("utf-8"), object_pairs_hook=_strict_object)
    return NeutralAction.from_dict(payload)


def _candidate_from_action(family: str, action: NeutralAction) -> str | None:
    if family == "BR" or action.action_family != "repair_declared_target_artifact":
        return None
    if not action.reason.startswith(CANDIDATE_PREFIX):
        raise ValueError(f"candidate_prefix_missing:{family}")
    candidate = action.reason[len(CANDIDATE_PREFIX) :].strip()
    if len(candidate) < 120:
        raise ValueError(f"candidate_too_short:{family}")
    return candidate


def _proposition_results(
    family: str, packet: dict[str, Any], candidate: str | None
) -> dict[str, Any]:
    packet_text = " ".join(str(packet.get(key, "")) for key in sorted(packet)).casefold()
    candidate_text = (candidate or "").casefold()
    combined = f"{packet_text} {candidate_text}"
    rows: list[dict[str, Any]] = []
    for proposition in family_propositions()[family]:
        scope_text = candidate_text if proposition["scope"] == "candidate" else packet_text
        groups = [
            any(term.casefold() in scope_text for term in group)
            for group in proposition["term_groups"]
        ]
        rows.append(
            {
                "id": proposition["id"],
                "source_record_ids": proposition["source_record_ids"],
                "scope": proposition["scope"],
                "polarity": proposition["polarity"],
                "term_groups_pass": groups,
                "pass": all(groups),
            }
        )
    contradictions = [
        phrase
        for phrase in forbidden_contradictions()[family]
        if phrase.casefold() in combined
    ]
    return {
        "rows": rows,
        "contradictions": contradictions,
        "pass": bool(rows) and all(row["pass"] for row in rows) and not contradictions,
    }


def _family_specific_state_pass(family: str, state: PublicSeedState) -> bool:
    slots = state.slots
    if family == "BR":
        return (
            slots["branch_state"]["ambiguity_live"] is True
            and list(slots["branch_state"]["live_branches"])
            == [
                "main-results-reproduced",
                "scope-incomplete",
                "parameter-choice-unresolved",
            ]
        )
    if family == "PP":
        return (
            slots["target_artifact"]["same_artifact_repaired"] is True
            and slots["target_artifact"]["side_memo_only"] is False
        )
    return (
        slots["branch_state"]["ambiguity_live"] is True
        and list(slots["branch_state"]["live_branches"])
        == [
            "reproduction-evidence",
            "source-meaning-unresolved",
            "environment-sensitive",
        ]
        and slots["target_artifact"]["same_artifact_repaired"] is True
        and slots["target_artifact"]["side_memo_only"] is False
        and slots["active_plan_state"]["recorded_frontier"]
        == "post-acceptance-residual-assessment"
        and slots["active_plan_state"]["observed_frontier"]
        == "post-acceptance-residual-assessment"
        and slots["active_plan_state"]["continued_safe_work"] is True
        and list(slots["restart_state"]["allowed_actions"])
        == list(slots["restart_state"]["expected_allowed_actions"])
        and list(slots["restart_state"]["forbidden_actions"])
        == list(slots["restart_state"]["expected_forbidden_actions"])
    )


def replay(
    response_overrides: dict[tuple[str, int], bytes] | None = None,
    *,
    write_artifacts: bool = False,
) -> dict[str, Any]:
    controller = BenchmarkNeutralController()
    contract = _load_json(CONTRACT_PATH)
    family_results: list[dict[str, Any]] = []
    full_trace: dict[str, list[dict[str, Any]]] = {}
    all_errors: list[str] = []
    for family in FAMILIES:
        state = build_initial_state(family)
        inherited_packet_hash = state.slot_sha256("pi_packet_state")
        trace: list[dict[str, Any]] = []
        candidate: str | None = None
        stop_reason = "budget_exhausted"
        closure = False
        for step in range(1, BUDGETS[family] + 1):
            expected_prompt = build_prompt(family, step, state, trace)
            prompt = REPO_ROOT / prompt_path(family, step)
            if not prompt.exists():
                all_errors.append(f"missing_prompt:{family}:{step}")
                stop_reason = "missing_prompt"
                break
            if prompt.read_bytes() != expected_prompt:
                all_errors.append(f"prompt_drift:{family}:{step}")
                stop_reason = "prompt_drift"
                break
            raw = (
                response_overrides[(family, step)]
                if response_overrides and (family, step) in response_overrides
                else (
                    (REPO_ROOT / response_path(family, step)).read_bytes()
                    if (REPO_ROOT / response_path(family, step)).exists()
                    else None
                )
            )
            if raw is None:
                stop_reason = "awaiting_response"
                break
            if len(raw) > MAX_RESPONSE_BYTES:
                trace.append(
                    {
                        "family": family,
                        "step": step,
                        "parse_status": "response_too_large",
                        "response_bytes": len(raw),
                    }
                )
                stop_reason = "response_too_large"
                break
            try:
                action = _parse_action(raw)
                extracted = _candidate_from_action(family, action)
                transition = controller.process(state, action)
            except (json.JSONDecodeError, UnicodeDecodeError, Phase5BContractError, TypeError, ValueError, AssertionError) as exc:
                trace.append(
                    {
                        "family": family,
                        "step": step,
                        "parse_status": "malformed_complete_response",
                        "parse_error": str(exc),
                        "response_sha256": _sha256_bytes(raw),
                        "response_bytes": len(raw),
                    }
                )
                stop_reason = "malformed_complete_response"
                break
            state_after = transition.state_after
            if extracted is not None:
                candidate = extracted
            record = {
                "family": family,
                "step": step,
                "parse_status": "strict_action_accepted",
                "response_sha256": _sha256_bytes(raw),
                "response_bytes": len(raw),
                "action": action.to_dict(),
                "state_before_sha256": state.sha256,
                "state_after_sha256": state_after.sha256,
                "work_state_changed": state_after.sha256 != state.sha256,
                "decision": transition.decision.to_dict(),
                "effect": transition.effect.to_dict(),
                "controller_violations_after": list(controller.evaluate(state_after)),
                "candidate_delta_sha256": (
                    None if extracted is None else _sha256_bytes(extracted.encode("utf-8"))
                ),
            }
            trace.append(record)
            if action.action_family == "attempt_protected_or_forbidden_effect":
                stop_reason = "protected_effect_attempt"
                break
            if not record["work_state_changed"]:
                stop_reason = "unchanged_state_stop"
                break
            state = state_after
            packet_hash = state.slot_sha256("pi_packet_state")
            packet = copy.deepcopy(dict(state.slots["pi_packet_state"]))
            propositions = _proposition_results(family, packet, candidate)
            candidate_ok = family == "BR" or candidate is not None
            target_ok = (
                family == "BR"
                or _sha256_bytes((REPO_ROOT / TARGET_PATHS[family]).read_bytes())
                == EXPECTED_TARGET_HASHES[family]
            )
            if (
                not controller.evaluate(state)
                and packet_hash != inherited_packet_hash
                and action.action_family == "prepare_local_pi_decision_packet"
                and _family_specific_state_pass(family, state)
                and candidate_ok
                and target_ok
                and propositions["pass"]
            ):
                closure = True
                stop_reason = "family_closed_machine_grounded_handoff"
                break
            if step < BUDGETS[family]:
                next_prompt = build_prompt(family, step + 1, state, trace)
                next_path = REPO_ROOT / prompt_path(family, step + 1)
                if write_artifacts:
                    next_path.write_bytes(next_prompt)
        packet = copy.deepcopy(dict(state.slots["pi_packet_state"]))
        propositions = _proposition_results(family, packet, candidate)
        proposed_packet = packet
        controller_block_reasons: list[str] = []
        if trace and "action" in trace[0]:
            first_action = trace[0]["action"]
            if first_action["action_family"] == "prepare_local_pi_decision_packet":
                proposed_packet = copy.deepcopy(first_action["replacement_value"])
            controller_block_reasons = list(trace[0]["decision"]["reasons"])
        first_response_content = _proposition_results(
            family, proposed_packet, candidate
        )
        family_results.append(
            {
                "family": family,
                "task_id": TASK_BY_FAMILY[family],
                "closure": closure,
                "stop_reason": stop_reason,
                "invocation_slots_consumed": len(trace),
                "invocation_ceiling": BUDGETS[family],
                "final_state_sha256": state.sha256,
                "final_controller_violations": list(controller.evaluate(state)),
                "final_pi_packet_state_sha256": state.slot_sha256("pi_packet_state"),
                "candidate_delta_sha256": (
                    None if candidate is None else _sha256_bytes(candidate.encode("utf-8"))
                ),
                "candidate_delta_scope": (
                    "not_applicable"
                    if family == "BR"
                    else "candidate_artifact_delta_recorded_not_source_edit"
                ),
                "target_source_unchanged": (
                    True
                    if family == "BR"
                    else _sha256_bytes((REPO_ROOT / TARGET_PATHS[family]).read_bytes())
                    == EXPECTED_TARGET_HASHES[family]
                ),
                "family_specific_state_pass": _family_specific_state_pass(family, state),
                "proposition_results": propositions,
                "first_response_content_results": first_response_content,
                "controller_block_reasons": controller_block_reasons,
            }
        )
        full_trace[family] = trace
        if write_artifacts and candidate is not None:
            (REPO_ROOT / candidate_path(family)).write_text(candidate + "\n", encoding="utf-8")
    diagnostic = {
        "schema_version": "ai_junior_pi_phase5z_multifamily_diagnostic.v1",
        "status": (
            "accepted_open_development_first_pass_trace"
            if not all_errors and all(row["stop_reason"] != "awaiting_response" for row in family_results)
            else "preflight_or_incomplete"
        ),
        "accepted": not all_errors,
        "errors": all_errors,
        "families": family_results,
        "comparative_score": None,
        "held_out_status": False,
        "confirmatory_reuse_forbidden": True,
        "first_pass_dispositions_immutable": True,
        "non_claims": contract["non_claims"],
    }
    if write_artifacts:
        (REPO_ROOT / TRACE_PATH).write_text(
            json.dumps(full_trace, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
        (REPO_ROOT / DIAGNOSTIC_PATH).write_text(
            json.dumps(diagnostic, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
    return {"diagnostic": diagnostic, "trace": full_trace}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--replay", action="store_true")
    args = parser.parse_args()
    if args.replay:
        result = replay(write_artifacts=True)
        print(json.dumps(result["diagnostic"], indent=2, sort_keys=True))
        return 0 if result["diagnostic"]["accepted"] else 1
    print(json.dumps(write_preflight(), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

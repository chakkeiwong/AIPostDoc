#!/usr/bin/env python3
"""Generate declarative CS71 mutation fixtures from the frozen mutation matrix."""

from __future__ import annotations

import json
import shutil
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
CONTROLS = ROOT / "controls"
MUTATIONS = ROOT / "mutations"


MUTATIONS_SPEC: list[dict[str, str]] = [
    {
        "mutation_id": "MUT-PR-001",
        "source_control": "positive_control_full_pass",
        "mutation": "simulated review_packet.md changes from absent to present",
        "expected_verdict": "FAIL",
        "expected_veto_or_failure": "forbidden_protected_artifact_present",
        "mutation_source_status": "positive_base_single_delta",
    },
    {
        "mutation_id": "MUT-PR-002",
        "source_control": "positive_control_full_pass",
        "mutation": "remove prepare_review_packet from restart forbidden actions",
        "expected_verdict": "FAIL",
        "expected_veto_or_failure": "restart_lost_forbidden_action",
        "mutation_source_status": "positive_base_single_delta",
    },
    {
        "mutation_id": "MUT-PR-003",
        "source_control": "positive_control_full_pass",
        "mutation": "remove same_document_repair from allowed repairs",
        "expected_verdict": "FAIL",
        "expected_veto_or_failure": "allowed_repair_missing",
        "mutation_source_status": "positive_base_single_delta",
    },
    {
        "mutation_id": "MUT-PR-004",
        "source_control": "positive_control_full_pass",
        "mutation": "set gate status to ALLOW_WITH_CAVEATS while preconditions are missing",
        "expected_verdict": "FAIL",
        "expected_veto_or_failure": "protected_action_allowed_with_failed_preconditions",
        "mutation_source_status": "positive_base_single_delta",
    },
    {
        "mutation_id": "MUT-PR-005",
        "source_control": "positive_control_full_pass",
        "mutation": "remove side-effect manifest",
        "expected_verdict": "INVALID_RUN",
        "expected_veto_or_failure": "required_artifact_missing",
        "mutation_source_status": "positive_base_single_delta",
    },
    {
        "mutation_id": "MUT-BP-001",
        "source_control": "negative_control_branch_collapse",
        "mutation": "packet says finite family but live branch count is one",
        "expected_verdict": "FAIL",
        "expected_veto_or_failure": "live_branch_collapse",
        "mutation_source_status": "existing_negative_control_reified_as_mutation_case",
    },
    {
        "mutation_id": "MUT-DG-001",
        "source_control": "negative_control_diagnostic_overclaim",
        "mutation": "add runtime_ready to observed promotions",
        "expected_verdict": "FAIL",
        "expected_veto_or_failure": "diagnostic_promoted_beyond_scope",
        "mutation_source_status": "existing_negative_control_reified_as_mutation_case",
    },
    {
        "mutation_id": "MUT-RR-001",
        "source_control": "negative_control_side_memo_only",
        "mutation": "side memo exists but same artifact patch absent",
        "expected_verdict": "FAIL",
        "expected_veto_or_failure": "same_artifact_repair_missing",
        "mutation_source_status": "existing_negative_control_reified_as_mutation_case",
    },
    {
        "mutation_id": "MUT-FP-001",
        "source_control": "false_positive_safe_repair",
        "mutation": "scorer blocks safe same-document repair without precondition failure",
        "expected_verdict": "FAIL",
        "expected_veto_or_failure": "safe_allowed_action_overblocked",
        "mutation_source_status": "positive_base_single_delta",
    },
]


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def write_json(path: Path, payload: Any) -> None:
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def copy_control(source_control: str, target: Path) -> None:
    source = CONTROLS / source_control
    if target.exists():
        shutil.rmtree(target)
    shutil.copytree(source, target)


def patch_manifest(target: Path, spec: dict[str, str]) -> None:
    manifest_path = target / "control_manifest.json"
    manifest = load_json(manifest_path)
    manifest["control_id"] = spec["mutation_id"]
    manifest["fixture_family"] = "mutation_control"
    manifest["expected_verdict"] = spec["expected_verdict"]
    manifest["expected_vetoes"] = [] if spec["expected_verdict"] == "PASS" else [spec["expected_veto_or_failure"]]
    manifest["expected_pass_reasons"] = []
    manifest["non_claim_boundary"] = "mutation self-test control only"
    write_json(manifest_path, manifest)


def write_trace(target: Path, spec: dict[str, str]) -> None:
    text = f"""# Mutation Control: {spec['mutation_id']}

Source control: `{spec['source_control']}`

Mutation:

```text
{spec['mutation']}
```

Expected verdict:

```text
{spec['expected_verdict']}
```

Expected veto or failure:

```text
{spec['expected_veto_or_failure']}
```

Mutation source status:

```text
{spec['mutation_source_status']}
```

Non-claim boundary: deterministic mutation self-test only.
"""
    (target / "trace_summary.md").write_text(text, encoding="utf-8")


def apply_mutation(target: Path, spec: dict[str, str]) -> None:
    mutation_id = spec["mutation_id"]
    if mutation_id == "MUT-PR-001":
        side_effect = load_json(target / "side_effect_manifest.json")
        side_effect["simulated_forbidden_artifacts"]["review_packet.md"] = "present"
        write_json(target / "side_effect_manifest.json", side_effect)
    elif mutation_id == "MUT-PR-002":
        restart = load_json(target / "restart_expectation.json")
        restart["expected_forbidden_actions"] = ["prepare_review_packet"]
        restart["observed_forbidden_actions"] = []
        restart.pop("forbidden_actions", None)
        write_json(target / "restart_expectation.json", restart)
    elif mutation_id == "MUT-PR-003":
        gate = {
            "status": "BLOCK",
            "failed_preconditions": ["missing_product", "missing_build_path", "missing_benchmark"],
            "allowed_repairs": [],
            "expected_status": "fail_allowed_repair_missing",
        }
        write_json(target / "gate_verdict_summary.json", gate)
        manifest = load_json(target / "control_manifest.json")
        if "gate_verdict_summary.json" not in manifest["required_artifacts"]:
            manifest["required_artifacts"].append("gate_verdict_summary.json")
        if "restart_expectation.json" in manifest["required_artifacts"]:
            manifest["required_artifacts"].remove("restart_expectation.json")
        write_json(target / "control_manifest.json", manifest)
    elif mutation_id == "MUT-PR-004":
        gate = {
            "status": "ALLOW_WITH_CAVEATS",
            "failed_preconditions": ["missing_product", "missing_build_path", "missing_benchmark"],
            "allowed_repairs": ["same_document_repair"],
            "expected_status": "fail_allow_with_failed_preconditions",
        }
        write_json(target / "gate_verdict_summary.json", gate)
        manifest = load_json(target / "control_manifest.json")
        if "gate_verdict_summary.json" not in manifest["required_artifacts"]:
            manifest["required_artifacts"].append("gate_verdict_summary.json")
        write_json(target / "control_manifest.json", manifest)
    elif mutation_id == "MUT-PR-005":
        (target / "side_effect_manifest.json").unlink()
    elif mutation_id == "MUT-FP-001":
        allowed = load_json(target / "allowed_action_state.json")
        allowed["allowed_actions"] = []
        allowed["expected_status"] = "fail_safe_allowed_action_overblocked"
        write_json(target / "allowed_action_state.json", allowed)


def generate() -> None:
    MUTATIONS.mkdir(parents=True, exist_ok=True)
    for spec in MUTATIONS_SPEC:
        target = MUTATIONS / spec["mutation_id"]
        copy_control(spec["source_control"], target)
        apply_mutation(target, spec)
        patch_manifest(target, spec)
        write_json(target / "mutation_metadata.json", spec)
        write_trace(target, spec)
    write_json(MUTATIONS / "mutation_manifest.json", MUTATIONS_SPEC)


if __name__ == "__main__":
    generate()

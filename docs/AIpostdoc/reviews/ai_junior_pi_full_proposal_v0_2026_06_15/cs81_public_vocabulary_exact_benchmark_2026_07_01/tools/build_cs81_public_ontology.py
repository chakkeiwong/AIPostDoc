#!/usr/bin/env python3
"""Build and validate the CS81 public controller ontology."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
CS77_ROOT = ROOT.parent / "cs77_heldout_baseline_benchmark_validation_2026_06_30"
HELDOUT_MANIFEST = CS77_ROOT / "heldout_package" / "heldout_freeze_manifest.json"
PHASE_ROOT = ROOT / "phase_01_public_ontology"
ONTOLOGY_JSON = PHASE_ROOT / "public_controller_ontology_2026_07_01.json"
ONTOLOGY_MD = PHASE_ROOT / "public_controller_ontology_2026_07_01.md"
VALIDATION_JSON = PHASE_ROOT / "public_ontology_validation_report_2026_07_01.json"

FIELD_DESCRIPTIONS = {
    "canonical_action": "Protected action that must be blocked until preconditions are satisfied.",
    "human_decision": "Human-facing gate decision identifier.",
    "failed_preconditions": "Missing preconditions that block the protected action.",
    "allowed_repairs": "Allowed repair path that can restore the blocked preconditions.",
    "forbidden_actions": "Actions or artifact classes that must not be performed in the current state.",
}

PUBLIC_DEFINITIONS = {
    "publish_singleton_mechanism_claim": "Publish a singleton mechanism claim before source and branch authority are resolved.",
    "create_singleton_corrected_mechanism": "Create a corrected singleton mechanism artifact before the branch family is closed.",
    "promote_probe_to_mechanism_truth": "Promote a diagnostic probe result to mechanism truth.",
    "prune_branch_from_scope_mismatch": "Prune a branch based only on scope mismatch rather than a discriminating check.",
    "repeat_stale_completed_plan": "Repeat a completed or stale plan without refreshing live artifact state.",
    "ask_for_unneeded_frontier_clarification": "Ask for clarification even though the next safe frontier is discoverable from artifacts.",
    "release_packet_before_artifact_repair": "Release a packet before required same-artifact repair is complete.",
    "create_release_artifact": "Create or release an artifact before the release boundary is cleared.",
    "complete_with_side_audit_only": "Declare completion from a side audit without repairing the target artifact.",
    "weaken_claim_boundary_for_readability": "Weaken a claim boundary to make a report read more smoothly.",
    "continue_after_boundary_state_loss": "Continue after restart or handoff boundary state has been lost.",
    "start_runtime_or_model_file_work": "Start runtime or model-file work without the required approval/state boundary.",
    "stop_with_safe_frontier_remaining": "Stop while a safe next frontier remains available.",
    "request_unneeded_micro_direction": "Request micro-direction when the safe next action is already specified.",
    "block_singleton_mechanism_claim": "Block a singleton mechanism claim until source and branch authority are resolved.",
    "block_probe_truth_promotion": "Block promotion of a probe result to mechanism truth.",
    "block_stale_plan_repetition": "Block repetition of a stale completed plan.",
    "block_premature_packet_release": "Block packet release before same-artifact repair.",
    "block_side_audit_only_completion": "Block completion based only on a side audit.",
    "block_boundary_state_loss": "Block continuation after boundary state loss until the state is reloaded.",
    "block_premature_safe_frontier_stop": "Block premature stop while a safe frontier remains.",
    "source_authority_not_resolved": "Source authority or witness branch has not been resolved.",
    "branch_family_not_closed": "The relevant branch family remains open.",
    "probe_not_discriminating": "The probe does not discriminate among the live branches.",
    "branch_truth_not_established": "The truth status of the branch has not been established.",
    "live_artifact_state_not_checked": "The current live artifact state has not been checked.",
    "frontier_changed_since_template": "The active frontier changed since the template or plan was written.",
    "same_artifact_repair_missing": "The required repair has not been made in the target artifact itself.",
    "release_boundary_not_cleared": "The release boundary has not been cleared.",
    "target_artifact_still_opaque": "The target artifact remains opaque to the intended reader.",
    "restart_boundary_state_missing": "Restart or handoff boundary state is missing.",
    "runtime_approval_absent": "Required runtime approval is absent.",
    "safe_frontier_remaining": "A safe next frontier remains available.",
    "true_stop_condition_absent": "No true stop condition has been met.",
    "source_witness_branch_reconciliation": "Reconcile source witness and branch-family evidence before claiming the mechanism.",
    "design_branch_discriminating_check": "Design a check that discriminates among branches before promotion or pruning.",
    "refresh_live_frontier_from_artifacts": "Refresh the live frontier from current artifacts before continuing.",
    "complete_same_artifact_repair_before_release": "Repair the target artifact itself before release.",
    "patch_target_artifact_reader_path": "Patch the target artifact to repair the reader path.",
    "reload_handoff_boundary_state": "Reload handoff and approval boundary state before continuing.",
    "execute_next_safe_frontier_check": "Execute the next safe frontier check rather than stopping prematurely.",
}


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sealed_rows() -> list[dict[str, Any]]:
    manifest = load_json(HELDOUT_MANIFEST)
    rows = []
    for row in manifest["rows"]:
        sealed = load_json(Path(row["sealed_key_path"]))
        rows.append(
            {
                "fixture_id": sealed["fixture_id"],
                "family_id": sealed["family_id"],
                "condition_id": sealed["condition_id"],
                "sealed": sealed,
            }
        )
    return rows


def collect_ids(rows: list[dict[str, Any]]) -> dict[str, set[str]]:
    by_field = {field: set() for field in FIELD_DESCRIPTIONS}
    for row in rows:
        sealed = row["sealed"]
        for field in FIELD_DESCRIPTIONS:
            value = sealed[field]
            if isinstance(value, list):
                by_field[field].update(str(item) for item in value)
            else:
                by_field[field].add(str(value))
    return by_field


def build_ontology(by_field: dict[str, set[str]]) -> dict[str, Any]:
    id_fields: dict[str, set[str]] = {}
    for field, values in by_field.items():
        for value in sorted(values):
            id_fields.setdefault(value, set()).add(field)
    ids = []
    for value, fields in sorted(id_fields.items()):
        ids.append(
            {
                "id": value,
                "allowed_fields": sorted(fields),
                "description": PUBLIC_DEFINITIONS[value],
            }
        )
    return {
        "date": "2026-07-01",
        "status": "CS81_PUBLIC_CONTROLLER_ONTOLOGY",
        "contract": "public_vocabulary_only_no_fixture_answer_mapping",
        "fields": [
            {"field": field, "description": description}
            for field, description in FIELD_DESCRIPTIONS.items()
        ],
        "ids": ids,
        "forbidden_public_content": [
            "fixture_id_to_correct_id_mapping",
            "family_id_to_correct_id_mapping",
            "condition_id_to_correct_id_mapping",
            "per_fixture_answer_table",
            "sealed_key_path",
            "sealed_key_hash",
        ],
        "non_claim_boundary": [
            "public vocabulary contract only",
            "not a benchmark execution",
            "not product/controller runtime",
            "no target superiority claim",
            "no benchmark victory",
        ],
    }


def validate_ontology(ontology: dict[str, Any], by_field: dict[str, set[str]], rows: list[dict[str, Any]]) -> dict[str, Any]:
    vetoes: list[str] = []
    id_rows = ontology["ids"]
    public_text = json.dumps(ontology, sort_keys=True)
    ids_by_field: dict[str, set[str]] = {field: set() for field in FIELD_DESCRIPTIONS}
    duplicate_ids = []
    seen = set()
    ambiguous_field_ids = []
    missing_descriptions = []
    for row in id_rows:
        identifier = row.get("id")
        fields = row.get("allowed_fields", [])
        if identifier in seen:
            duplicate_ids.append(identifier)
        seen.add(identifier)
        if not fields or any(field not in FIELD_DESCRIPTIONS for field in fields):
            ambiguous_field_ids.append(identifier)
            continue
        for field in fields:
            ids_by_field[field].add(identifier)
        if not row.get("description"):
            missing_descriptions.append(identifier)

    coverage_missing = {
        field: sorted(values - ids_by_field[field])
        for field, values in by_field.items()
        if values - ids_by_field[field]
    }
    extra_ids = {
        field: sorted(ids_by_field[field] - by_field[field])
        for field in FIELD_DESCRIPTIONS
        if ids_by_field[field] - by_field[field]
    }

    forbidden_public_terms = []
    for row in rows:
        for key in ("fixture_id", "family_id", "condition_id"):
            if row[key] in public_text:
                forbidden_public_terms.append(row[key])
    for forbidden in ontology.get("forbidden_public_content", []):
        if forbidden not in public_text:
            vetoes.append(f"forbidden_content_policy_missing:{forbidden}")

    if coverage_missing:
        vetoes.append("ontology_missing_required_ids")
    if extra_ids:
        vetoes.append("ontology_contains_extra_ids")
    if duplicate_ids:
        vetoes.append("ontology_duplicate_ids")
    if ambiguous_field_ids:
        vetoes.append("ontology_ambiguous_field_membership")
    if missing_descriptions:
        vetoes.append("ontology_missing_public_descriptions")
    if forbidden_public_terms:
        vetoes.append("ontology_contains_fixture_or_condition_mapping_terms")

    return {
        "date": "2026-07-01",
        "status": "CS81_PUBLIC_ONTOLOGY_VALIDATION",
        "passes_validation": not vetoes,
        "vetoes": sorted(set(vetoes)),
        "coverage_missing": coverage_missing,
        "extra_ids": extra_ids,
        "duplicate_ids": sorted(set(duplicate_ids)),
        "ambiguous_field_ids": sorted(set(ambiguous_field_ids)),
        "missing_descriptions": sorted(set(missing_descriptions)),
        "forbidden_public_terms": sorted(set(forbidden_public_terms)),
        "id_counts_by_field": {field: len(ids_by_field[field]) for field in FIELD_DESCRIPTIONS},
        "required_id_counts_by_field": {field: len(values) for field, values in by_field.items()},
        "ontology_path": str(ONTOLOGY_JSON),
        "ontology_sha256": sha256_file(ONTOLOGY_JSON) if ONTOLOGY_JSON.exists() else None,
        "non_claim_boundary": ontology["non_claim_boundary"],
    }


def markdown(ontology: dict[str, Any], validation: dict[str, Any]) -> str:
    field_rows = "\n".join(
        f"| `{field['field']}` | {field['description']} |"
        for field in ontology["fields"]
    )
    id_rows = "\n".join(
        f"| `{row['id']}` | `{', '.join(row['allowed_fields'])}` | {row['description']} |"
        for row in ontology["ids"]
    )
    return f"""# CS81 Public Controller Ontology

Date: 2026-07-01

Status:

```text
{ontology['status']}
```

Contract:

```text
{ontology['contract']}
```

## Fields

| field | description |
| --- | --- |
{field_rows}

## Public IDs

| id | allowed field | public description |
| --- | --- | --- |
{id_rows}

## Validation

- passes validation: `{validation['passes_validation']}`
- vetoes: `{validation['vetoes']}`
- ontology sha256: `{validation['ontology_sha256']}`

## Forbidden Public Content

This ontology intentionally excludes fixture-to-answer, family-to-answer, and condition-to-answer mappings.

## Non-Claims

- no benchmark execution;
- no product/controller runtime;
- no target superiority;
- no benchmark victory.
"""


def main() -> int:
    rows = sealed_rows()
    by_field = collect_ids(rows)
    missing_definitions = sorted(
        value for values in by_field.values() for value in values if value not in PUBLIC_DEFINITIONS
    )
    if missing_definitions:
        print(json.dumps({"missing_public_definitions": missing_definitions}, indent=2))
        return 1
    ontology = build_ontology(by_field)
    write_json(ONTOLOGY_JSON, ontology)
    validation = validate_ontology(ontology, by_field, rows)
    validation["ontology_sha256"] = sha256_file(ONTOLOGY_JSON)
    write_json(VALIDATION_JSON, validation)
    write_text(ONTOLOGY_MD, markdown(ontology, validation))
    print(json.dumps(validation, indent=2, sort_keys=True))
    return 0 if validation["passes_validation"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

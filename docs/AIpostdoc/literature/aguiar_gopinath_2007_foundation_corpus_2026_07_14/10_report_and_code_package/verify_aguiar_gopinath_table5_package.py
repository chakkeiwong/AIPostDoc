#!/usr/bin/env python3
"""Verify the Aguiar-Gopinath reader package without model execution."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import subprocess
from collections import Counter
from pathlib import Path
from typing import Any


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
CORPUS = HERE.parent
FOUNDATION = CORPUS / "08_foundation_model"
RUN_ROOT = FOUNDATION / "runs/table5_spec1_mexico_dynare5_2026_07_14"
FULL_V3 = RUN_ROOT / "full_v3"
MANIFEST_PATH = HERE / "package_manifest.json"
VALIDATION_PATH = HERE / "package_validation.json"
REVIEW_PATH = (
    ROOT
    / "docs/reviews/audit_replicate_aguiar_gopinath_report_package_review_bundle_2026_07_15.md"
)

EXPECTED_HASHES = {
    "paper": "ddd00c11e7ae0ab60d5a9bbee0b6092b2df53d0e76a406343e1816148b33d21d",
    "source_model": "4e16b74227230481b6fe92715d8555c919962cf97bdb9ede4aa55dea4aec7d07",
    "plan": "2c08c41751b0abed8462c588630d7090f021a0c5cc7258d41b5428f97fa7fa92",
    "contract": "f8c471a8c15ac10e7f3779bb8c3311f054492068bfbd9f48bd32a7c94481b4cf",
    "harness": "a98926fe9c67531b574bb88ec1ae2d30e0a4589c02f4e9dd8192cea020a9315a",
    "focused_test": "1c40e256fce4257b8e7ec4e568e2ba9b3dce766dc5b9d30ba0855b8ed1a5b2c2",
    "full_v1_partial_manifest": "b9df949b0a6aa27de360eb782fae9b7bfa5886d70cdd48547e7c0f8c94af8b31",
    "full_v1_process_record": "3dc2f4cd5965a5e9cc36f5c6b311c9f2c320dfe7be1abd17c3545cb7b605b793",
    "full_v2_partial_manifest": "0471e5e2bdec6865ca644e8dd789b89d1a2ad16abe5c5517a8edf31d32abffad",
    "full_v2_process_record": "0401a5b9b96eea7f49ee1f80e544b47c3435ffeb3cb720482ee171f840cee807",
    "static_manifest": "ef6838912d5c3a974c597b75a29f09534e22403c44f3e1e65ccf35b2e7de394a",
    "static_validation": "465e463f1160196bdbc7ce5c199e0a6f7dc08d24200a2436776da38a73a8cde0",
    "run_manifest": "4471a314b5c05acba87b7f83f7397383b2f40eb20f7d1bcc1f305c049411843b",
    "runtime_result": "af26aa0597f81190e9161465c977fefa9d15a7ad43cfac932b55e04978090bbf",
    "preflight_certificate": "3eb30c9114de5894406da1f78e5735a7abb045db996c4780cf855bd4235f944f",
    "classification_csv": "a6a1be0857e8268fb94ae73b5e2cc517fd3dd79f6b182a906ee3def4a0e23f1a",
    "runtime_result_note": "5a4f7746df4635afffc460c9312ff8de3739faefb18150b2d84713397f727204",
    "package_plan": "8652cd9f5045df1302d620c099a636ca2378ec8d8e11c806da156954aee3f58c",
}

PINNED_FILES = {
    "paper": CORPUS / "00_seed_papers/aguiar_gopinath_2007_cycle_is_trend.pdf",
    "source_model": CORPUS / "03_code_and_replication_sources/Aguiar_Gopinath_2007.mod",
    "plan": ROOT / "docs/plans/audit_replicate_aguiar_gopinath_source_closure_and_runtime_contract_2026_07_14.md",
    "contract": CORPUS / "07_derivation_notes/table5_spec1_runtime_evidence_contract.md",
    "harness": FOUNDATION / "generated_dynare5/aguiar_gopinath_table5_runtime.py",
    "focused_test": FOUNDATION / "generated_dynare5/test_aguiar_gopinath_table5_runtime.py",
    "full_v1_partial_manifest": RUN_ROOT / "full_v1/partial_run_manifest.json",
    "full_v1_process_record": RUN_ROOT / "full_v1/preflight/paper_beta_0p98__seed_2026071401/process_record.json",
    "full_v2_partial_manifest": RUN_ROOT / "full_v2/partial_run_manifest.json",
    "full_v2_process_record": RUN_ROOT / "full_v2/preflight/paper_beta_0p98__seed_2026071401/process_record.json",
    "static_manifest": RUN_ROOT / "static_repair_v2/static_manifest.json",
    "static_validation": RUN_ROOT / "static_repair_v2/static_validation.json",
    "run_manifest": FULL_V3 / "run_manifest.json",
    "runtime_result": FULL_V3 / "runtime_result.json",
    "preflight_certificate": FULL_V3 / "preflight_certificate.json",
    "classification_csv": FULL_V3 / "moment_classification.csv",
    "runtime_result_note": ROOT / "docs/AIpostdoc/results/audit_replicate_aguiar_gopinath_table5_runtime_2026_07_14.md",
    "package_plan": ROOT / "docs/plans/audit_replicate_aguiar_gopinath_reader_report_and_package_2026_07_14.md",
}

PACKAGE_FILES = (
    ("corpus_manifest", CORPUS / "corpus_manifest.jsonl"),
    ("source_paper", PINNED_FILES["paper"]),
    ("source_model", PINNED_FILES["source_model"]),
    ("technical_reading", CORPUS / "05_pi_reading_notes/aguiar_gopinath_2007_pi_technical_reading.md"),
    ("target_matrix", CORPUS / "06_equation_inventory/table5_specification1_target_matrix.md"),
    ("source_code_alignment", CORPUS / "source_code_alignment.md"),
    ("runtime_contract", PINNED_FILES["contract"]),
    ("runtime_plan", PINNED_FILES["plan"]),
    ("reader_package_plan", PINNED_FILES["package_plan"]),
    ("runtime_harness", PINNED_FILES["harness"]),
    ("focused_test", PINNED_FILES["focused_test"]),
    ("full_v1_partial_manifest", PINNED_FILES["full_v1_partial_manifest"]),
    ("full_v1_process_record", PINNED_FILES["full_v1_process_record"]),
    ("full_v2_partial_manifest", PINNED_FILES["full_v2_partial_manifest"]),
    ("full_v2_process_record", PINNED_FILES["full_v2_process_record"]),
    ("static_manifest", PINNED_FILES["static_manifest"]),
    ("static_validation", PINNED_FILES["static_validation"]),
    ("full_v3_run_manifest", PINNED_FILES["run_manifest"]),
    ("full_v3_runtime_result", PINNED_FILES["runtime_result"]),
    ("full_v3_preflight_certificate", PINNED_FILES["preflight_certificate"]),
    ("full_v3_classification", PINNED_FILES["classification_csv"]),
    ("runtime_result_note", PINNED_FILES["runtime_result_note"]),
    ("package_readme", HERE / "README.md"),
    ("report_tex", HERE / "aguiar_gopinath_table5_replication_note.tex"),
    ("report_pdf", HERE / "aguiar_gopinath_table5_replication_note.pdf"),
    ("report_text", HERE / "aguiar_gopinath_table5_replication_note_pdf_text.txt"),
    ("package_verifier", HERE / "verify_aguiar_gopinath_table5_package.py"),
    ("reader_readback", HERE / "reader_readback.md"),
    ("independent_review", REVIEW_PATH),
)

EXPECTED_BRANCH_COUNTS = {
    "paper_beta_0p98": {"compatible": 5, "monte_carlo_inconclusive": 5},
    "code_beta_1_over_1p02": {"compatible": 6, "monte_carlo_inconclusive": 4},
}
EXPECTED_SEEDS = list(range(2026071401, 2026071411))
EXPECTED_MOMENTS = (
    "sigma_y",
    "sigma_delta_y",
    "sigma_c_over_sigma_y",
    "sigma_i_over_sigma_y",
    "sigma_nx_over_sigma_y",
    "rho_y",
    "rho_delta_y",
    "rho_y_nx",
    "rho_y_c",
    "rho_y_i",
)
FITTED_MOMENTS = {"sigma_y", "sigma_c_over_sigma_y"}
DISPLAY_NAMES = {
    "sigma_y": r"$\sigma(y)$",
    "sigma_delta_y": r"$\sigma(\Delta y)$",
    "sigma_c_over_sigma_y": r"$\sigma(c)/\sigma(y)$",
    "sigma_i_over_sigma_y": r"$\sigma(I)/\sigma(y)$",
    "sigma_nx_over_sigma_y": r"$\sigma(NX)/\sigma(y)$",
    "rho_y": r"$\rho(y)$",
    "rho_delta_y": r"$\rho(\Delta y)$",
    "rho_y_nx": r"$\rho(y,NX)$",
    "rho_y_c": r"$\rho(y,c)$",
    "rho_y_i": r"$\rho(y,I)$",
}


def canonical_json_bytes(value: Any) -> bytes:
    return (
        json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)
        + "\n"
    ).encode("utf-8")


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def relative(path: Path) -> str:
    return str(path.resolve().relative_to(ROOT))


def load_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"JSON root is not an object: {path}")
    return value


def git_head() -> str | None:
    result = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=ROOT,
        check=False,
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        return None
    return result.stdout.strip() or None


def build_manifest() -> dict[str, Any]:
    missing = [relative(path) for _, path in PACKAGE_FILES if not path.is_file()]
    if missing:
        raise RuntimeError(f"cannot build package manifest; missing files: {missing}")
    return {
        "schema_version": "aguiar_gopinath_table5_reader_package_manifest.v1",
        "package_id": "aguiar_gopinath_third_scientific_pilot_2026_07_15",
        "created_at": "2026-07-15",
        "git_commit_at_manifest_write": git_head(),
        "scientific_status": (
            "reviewed_numerically_valid_finite_simulation_reconstruction_with_mixed_compatibility"
        ),
        "verdict": (
            "AGUIAR_GOPINATH_TABLE5_FINITE_SIMULATION_RECONSTRUCTION_COMPLETE_WITH_LIMITS"
        ),
        "independent_material_review_status": "agree",
        "files": [
            {"role": role, "path": relative(path), "sha256": sha256_file(path)}
            for role, path in PACKAGE_FILES
        ],
        "reproduction_entry_points": {
            "package_check_no_model_execution": (
                "CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 python3 "
                "docs/AIpostdoc/literature/"
                "aguiar_gopinath_2007_foundation_corpus_2026_07_14/"
                "10_report_and_code_package/"
                "verify_aguiar_gopinath_table5_package.py --check"
            )
        },
        "nonclaims": [
            "exact_theoretical_moment_replication",
            "paper_correctness",
            "author_runtime_identity",
            "gmm_or_empirical_data_replication",
            "parameter_uncertainty",
            "publication_readiness",
            "product_capability",
            "product_readiness",
        ],
    }


def verify_pinned_hashes(errors: list[str], checks: dict[str, Any]) -> None:
    observed = {
        name: sha256_file(path) if path.is_file() else None
        for name, path in PINNED_FILES.items()
    }
    mismatches = {
        name: {"expected": EXPECTED_HASHES[name], "observed": observed[name]}
        for name in EXPECTED_HASHES
        if observed[name] != EXPECTED_HASHES[name]
    }
    if mismatches:
        errors.append("pinned_hash_mismatch")
    checks["pinned_hashes"] = {"mismatches": mismatches, "pass": not mismatches}


def load_classification_csv() -> list[dict[str, Any]]:
    with PINNED_FILES["classification_csv"].open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    numeric_fields = ("paper_value", "mean", "sd", "se", "ci95_low", "ci95_high")
    converted: list[dict[str, Any]] = []
    for row in rows:
        item: dict[str, Any] = dict(row)
        for field in numeric_fields:
            item[field] = float(item[field])
        converted.append(item)
    return converted


def verify_runtime_result(errors: list[str], checks: dict[str, Any]) -> None:
    manifest = load_json(PINNED_FILES["run_manifest"])
    result = load_json(PINNED_FILES["runtime_result"])
    preflight = load_json(PINNED_FILES["preflight_certificate"])
    csv_rows = load_classification_csv()
    json_rows = result.get("classification_rows", [])

    row_identity = len(csv_rows) == len(json_rows) == 20
    if row_identity:
        for csv_row, json_row in zip(csv_rows, json_rows, strict=True):
            for field in (
                "branch",
                "moment",
                "role",
                "paper_value",
                "mean",
                "sd",
                "se",
                "ci95_low",
                "ci95_high",
                "classification",
            ):
                if csv_row[field] != json_row[field]:
                    row_identity = False

    branch_counts: dict[str, dict[str, int]] = {}
    for branch in EXPECTED_BRANCH_COUNTS:
        counts = Counter(
            row["classification"] for row in csv_rows if row["branch"] == branch
        )
        branch_counts[branch] = dict(counts)

    inventory = Counter((row["branch"], row["moment"]) for row in csv_rows)
    inventory_pass = (
        set(inventory)
        == {
            (branch, moment)
            for branch in EXPECTED_BRANCH_COUNTS
            for moment in EXPECTED_MOMENTS
        }
        and all(count == 1 for count in inventory.values())
    )
    roles_pass = all(
        row["role"]
        == ("fitted_calibration_check" if row["moment"] in FITTED_MOMENTS else "diagnostic")
        for row in csv_rows
    )
    no_discrepant = all(row["classification"] != "discrepant" for row in csv_rows)
    counts_pass = branch_counts == EXPECTED_BRANCH_COUNTS

    artifact_hashes_pass = manifest.get("artifact_sha256") == {
        "moment_classification.csv": EXPECTED_HASHES["classification_csv"],
        "preflight_certificate.json": EXPECTED_HASHES["preflight_certificate"],
        "runtime_result.json": EXPECTED_HASHES["runtime_result"],
    }
    manifest_pass = (
        manifest.get("status") == "complete_all_20_processes_numerically_valid"
        and manifest.get("processes_attempted") == 20
        and manifest.get("processes_accepted") == 20
        and manifest.get("preflight_processes") == 2
        and manifest.get("conditional_remaining_processes") == 18
        and manifest.get("one_process_at_a_time") is True
        and manifest.get("timeout_seconds_per_process") == 180
        and manifest.get("paired_seeds") == EXPECTED_SEEDS
        and manifest.get("periods_per_process") == 100000
        and manifest.get("hp_lambda") == 1600
        and manifest.get("all_runtime_vetoes_pass") is True
        and manifest.get("environment", {}).get("cpu_only_intentional") is True
        and manifest.get("environment", {}).get("cuda_visible_devices") == "-1"
        and artifact_hashes_pass
    )
    result_pass = (
        result.get("status") == "numerically_valid_simulated_comparator_complete"
        and result.get("all_runtime_vetoes_pass") is True
        and result.get("process_inventory_pass") is True
        and row_identity
        and inventory_pass
        and roles_pass
        and counts_pass
        and no_discrepant
    )
    preflight_pass = (
        preflight.get("accepted") is True
        and len(preflight.get("case_ids", [])) == 2
        and preflight.get("expansion_authorized_by_same_frozen_command") is True
    )
    passed = manifest_pass and result_pass and preflight_pass
    if not passed:
        errors.append("runtime_result_contract_mismatch")
    checks["runtime_result"] = {
        "classification_row_count": len(csv_rows),
        "json_csv_row_identity": row_identity,
        "inventory_pass": inventory_pass,
        "fitted_roles_pass": roles_pass,
        "branch_counts": branch_counts,
        "no_discrepant_rows": no_discrepant,
        "manifest_pass": manifest_pass,
        "preflight_pass": preflight_pass,
        "pass": passed,
    }


def verify_process_evidence(errors: list[str], checks: dict[str, Any]) -> None:
    record_paths = sorted(FULL_V3.glob("**/process_record.json"))
    case_ids: list[str] = []
    evidence_errors: list[str] = []
    max_residual = 0.0
    payload_count = 0
    validation_count = 0

    for record_path in record_paths:
        record = load_json(record_path)
        case_id = str(record.get("case_id", ""))
        case_ids.append(case_id)
        payload_path = record_path.with_name("runtime_payload.json")
        validation_path = record_path.with_name("runtime_validation.json")
        if not payload_path.is_file() or not validation_path.is_file():
            evidence_errors.append(f"missing_payload_or_validation:{case_id}")
            continue
        payload_count += 1
        validation_count += 1
        payload = load_json(payload_path)
        validation = load_json(validation_path)
        if sha256_file(payload_path) != record.get("runtime_payload_sha256"):
            evidence_errors.append(f"payload_hash_mismatch:{case_id}")
        if sha256_file(validation_path) != record.get("runtime_validation_sha256"):
            evidence_errors.append(f"validation_hash_mismatch:{case_id}")
        if record.get("process_returncode") != 0 or record.get("timed_out") is not False:
            evidence_errors.append(f"process_failure:{case_id}")
        if record.get("runtime_validation_accepted") is not True:
            evidence_errors.append(f"record_validation_rejected:{case_id}")
        if validation.get("accepted") is not True:
            evidence_errors.append(f"validation_rejected:{case_id}")
        if payload.get("case_id") != case_id or validation.get("case_id_match") is not True:
            evidence_errors.append(f"case_identity_mismatch:{case_id}")
        if payload.get("cyclical_shape") != [100000, 4] or payload.get("periods") != 100000:
            evidence_errors.append(f"payload_shape_mismatch:{case_id}")
        if payload.get("hp_lambda") != 1600 or payload.get("steady_state_finite") is not True:
            evidence_errors.append(f"payload_contract_mismatch:{case_id}")
        if payload.get("determinacy_result") != 1 or validation.get("determinacy_pass") is not True:
            evidence_errors.append(f"determinacy_failure:{case_id}")
        residual = abs(float(payload.get("max_abs_static_residual", math.inf)))
        max_residual = max(max_residual, residual)
        if not math.isfinite(residual) or residual > 1e-10:
            evidence_errors.append(f"static_residual_failure:{case_id}")

    expected_cases = {
        f"{branch}__seed_{seed}"
        for branch in EXPECTED_BRANCH_COUNTS
        for seed in EXPECTED_SEEDS
    }
    inventory_pass = set(case_ids) == expected_cases and len(case_ids) == len(set(case_ids)) == 20
    if not inventory_pass:
        evidence_errors.append("process_inventory_mismatch")
    passed = not evidence_errors
    if not passed:
        errors.append("process_evidence_mismatch")
    checks["process_evidence"] = {
        "process_record_count": len(record_paths),
        "payload_count": payload_count,
        "validation_count": validation_count,
        "inventory_pass": inventory_pass,
        "maximum_absolute_static_residual": max_residual,
        "errors": evidence_errors,
        "pass": passed,
    }


def format_number(moment: str, value: float, paper: bool = False) -> str:
    if paper:
        return f"{value:.2f}"
    return f"{value:.5f}"


def verify_report_rows(errors: list[str], checks: dict[str, Any]) -> None:
    tex_path = HERE / "aguiar_gopinath_table5_replication_note.tex"
    text_path = HERE / "aguiar_gopinath_table5_replication_note_pdf_text.txt"
    if not tex_path.is_file() or not text_path.is_file():
        errors.append("report_artifact_missing")
        checks["report_rows"] = {"pass": False}
        return
    tex = tex_path.read_text(encoding="utf-8")
    rows = load_classification_csv()
    missing_rows: list[str] = []
    for row in rows:
        role = r"\fitted" if row["role"] == "fitted_calibration_check" else r"\diagnostic"
        classification = (
            r"\compatible"
            if row["classification"] == "compatible"
            else r"\inconclusive"
        )
        expected = (
            r"\momentrow{" + DISPLAY_NAMES[row["moment"]] + "}{"
            + format_number(row["moment"], row["paper_value"], paper=True)
            + "}{"
            + format_number(row["moment"], row["mean"])
            + "}{"
            + format_number(row["moment"], row["ci95_low"])
            + "}{"
            + format_number(row["moment"], row["ci95_high"])
            + "}{"
            + classification
            + r"\ / "
            + role
            + "}"
        )
        if expected not in tex:
            missing_rows.append(f"{row['branch']}:{row['moment']}")

    report = " ".join(text_path.read_text(encoding="utf-8").lower().split())
    anchors = [
        "finite-simulation reconstruction",
        "not exact replication",
        "5 compatible and 5 monte carlo inconclusive",
        "6 compatible and 4 inconclusive",
        "neither branch has a discrepant row",
        "calibration checks rather than independent validation diagnostics",
        "three evidence ledgers",
        "strongest alternative explanation",
        "falsifiers and unresolved evidence",
        "performs no model execution",
    ]
    missing_anchors = [anchor for anchor in anchors if anchor not in report]
    passed = not missing_rows and not missing_anchors
    if not passed:
        errors.append("report_data_or_anchor_mismatch")
    checks["report_rows"] = {
        "expected_row_count": len(rows),
        "missing_rows": missing_rows,
        "missing_anchors": missing_anchors,
        "pass": passed,
    }


def verify_review(errors: list[str], checks: dict[str, Any]) -> None:
    content = REVIEW_PATH.read_text(encoding="utf-8") if REVIEW_PATH.is_file() else ""
    passed = (
        "VERDICT: AGREE" in content
        and "read-only" in content.lower()
        and "not authority" in content.lower()
        and "theoretical" in content.lower()
        and "finite-simulation" in content.lower()
    )
    if not passed:
        errors.append("independent_review_missing_or_not_agreed")
    checks["independent_review"] = {
        "path": relative(REVIEW_PATH),
        "pass": passed,
    }


def verify_manifest(errors: list[str], checks: dict[str, Any]) -> None:
    if not MANIFEST_PATH.is_file():
        errors.append("package_manifest_missing")
        checks["package_manifest"] = {"pass": False}
        return
    manifest = load_json(MANIFEST_PATH)
    rows = manifest.get("files", [])
    expected_paths = {relative(path) for _, path in PACKAGE_FILES}
    observed_paths = {row.get("path") for row in rows if isinstance(row, dict)}
    mismatches: dict[str, dict[str, str | None]] = {}
    for row in rows:
        path = ROOT / str(row.get("path", ""))
        observed = sha256_file(path) if path.is_file() and not path.is_symlink() else None
        if observed != row.get("sha256"):
            mismatches[str(row.get("path"))] = {
                "expected": row.get("sha256"),
                "observed": observed,
            }
    status_pass = (
        manifest.get("scientific_status")
        == "reviewed_numerically_valid_finite_simulation_reconstruction_with_mixed_compatibility"
        and manifest.get("independent_material_review_status") == "agree"
        and manifest.get("verdict")
        == "AGUIAR_GOPINATH_TABLE5_FINITE_SIMULATION_RECONSTRUCTION_COMPLETE_WITH_LIMITS"
    )
    passed = expected_paths == observed_paths and not mismatches and status_pass
    if not passed:
        errors.append("package_manifest_mismatch")
    checks["package_manifest"] = {
        "declared_file_count": len(rows),
        "missing": sorted(expected_paths - observed_paths),
        "extra": sorted(observed_paths - expected_paths),
        "mismatches": mismatches,
        "status_pass": status_pass,
        "pass": passed,
    }


def validate() -> dict[str, Any]:
    errors: list[str] = []
    checks: dict[str, Any] = {}
    verify_pinned_hashes(errors, checks)
    verify_runtime_result(errors, checks)
    verify_process_evidence(errors, checks)
    verify_report_rows(errors, checks)
    verify_review(errors, checks)
    verify_manifest(errors, checks)
    return {
        "schema_version": "aguiar_gopinath_table5_reader_package_validation.v1",
        "accepted": not errors,
        "errors": errors,
        "checks": checks,
        "manifest_path": relative(MANIFEST_PATH),
        "scientific_status": (
            "reviewed_numerically_valid_finite_simulation_reconstruction_with_mixed_compatibility"
        ),
        "independent_material_review_status": "agree",
        "model_execution_performed": False,
        "model_execution_commands_invoked": [],
        "nonclaim": (
            "local validation and review are not exact theoretical-moment, author-runtime, "
            "GMM/data, publication, product readiness, or product-capability evidence"
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write-manifest", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.write_manifest:
        MANIFEST_PATH.write_bytes(canonical_json_bytes(build_manifest()))
    result = validate()
    VALIDATION_PATH.write_bytes(canonical_json_bytes(result))
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["accepted"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

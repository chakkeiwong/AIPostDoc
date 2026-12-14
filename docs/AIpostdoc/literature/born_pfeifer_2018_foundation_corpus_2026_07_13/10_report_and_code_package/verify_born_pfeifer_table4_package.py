#!/usr/bin/env python3
"""Verify the Born-Pfeifer reader package without executing any model."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import subprocess
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from typing import Any


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
CORPUS = HERE.parent
FOUNDATION = CORPUS / "08_foundation_model"
TABLE2_RUN = FOUNDATION / "runs/table2_mapping_v2_definition_audit_2026_07_13/full"
TABLE4_RUN = FOUNDATION / "runs/table4_two_definition_dynare5_2026_07_13"
PREFLIGHT = TABLE4_RUN / "preflight_v2"
FULL = TABLE4_RUN / "full_v1"
MANIFEST_PATH = HERE / "package_manifest.json"
VALIDATION_PATH = HERE / "package_validation.json"
ROOT_VETO = 1e-7

EXPECTED_HASHES = {
    "corpus_manifest": "fcbdbfacf9a8d14e2e435756fcbf07e4b9ce6bfff4ad8f8e29487a3e7ef943e5",
    "table2_implementation": "39a5951419ac1206423f3eefa3b46a9fc400c551a1545bf64f3bcc5e8a793cf9",
    "table2_tests": "cc304895f95c7a56b7076ec239278a568bda450565ec84a0b97607ff1d4e8fe6",
    "table2_manifest": "cc7d1a4064adf4af491e8de3d643be92f4b88fd874e290630a2615527439ac81",
    "table2_result": "3f37de10ca0ad8d03e44316e84492029a2b43bd2a72fa2ee0039f75f077319be",
    "table2_csv": "3ef8a03a99c05111d022c717ad911e11f3329de384406ed5a8976fae42f63801",
    "table4_implementation": "6120beeb93100d78a2f52e4fe0bb1c09dad03dec73a70d42deeec233f9d0aa81",
    "table4_tests": "165fe726ad51a259d346cca32ffb2f4d5a8432fa53927cb83a1cd61f2e4d49ca",
    "preflight_certificate": "d8922bbade0e5937f73acef2835ac320ff2d2891c492a80bb3285523e13779f4",
    "full_manifest": "e531d6c3c94d851b42187a417ad94a82e3665a5d711b476d92ab7821cbbf4da4",
    "full_result": "3d8225f3ea4a96465956440314a9dc0a103caad2eb9bf717127eac60dc6e0ccb",
    "table4_csv": "ab0e107bccf6006a5e379bf9dd336cab2e6861b755aaa334d234c743fa009248",
    "deltas_csv": "70820b53572427e175e050d2261232123cd7255428b4c3252e7a2516cddf1e5a",
}

PINNED_FILES = {
    "corpus_manifest": CORPUS / "corpus_manifest.jsonl",
    "table2_implementation": FOUNDATION / "generated_reference/born_pfeifer_table2_mapping.py",
    "table2_tests": FOUNDATION / "generated_reference/test_born_pfeifer_table2_mapping.py",
    "table2_manifest": TABLE2_RUN / "run_manifest.json",
    "table2_result": TABLE2_RUN / "reconstruction_result.json",
    "table2_csv": TABLE2_RUN / "table2_reconstruction.csv",
    "table4_implementation": FOUNDATION / "generated_dynare5/born_pfeifer_table4_runtime.py",
    "table4_tests": FOUNDATION / "generated_dynare5/test_born_pfeifer_table4_runtime.py",
    "preflight_certificate": PREFLIGHT / "preflight_certificate.json",
    "full_manifest": FULL / "run_manifest.json",
    "full_result": FULL / "runtime_result.json",
    "table4_csv": FULL / "same_slope_table4_comparison.csv",
    "deltas_csv": FULL / "two_definition_deltas.csv",
}

PACKAGE_FILES = (
    ("corpus_manifest", CORPUS / "corpus_manifest.jsonl"),
    ("working_paper", CORPUS / "00_seed_papers/born_pfeifer_2016_dynare_working_paper_51.pdf"),
    ("supplement", CORPUS / "00_seed_papers/born_pfeifer_2018_cambridge_supplement.pdf"),
    ("corrigendum", CORPUS / "00_seed_papers/born_pfeifer_2025_corrigendum.pdf"),
    ("technical_reading", CORPUS / "05_pi_reading_notes/initial_technical_reading.md"),
    ("definition_derivation", CORPUS / "07_derivation_notes/composite_target_correction_alignment.md"),
    ("source_code_alignment", FOUNDATION / "source_code_alignment_matrix.md"),
    ("table2_implementation", PINNED_FILES["table2_implementation"]),
    ("table2_tests", PINNED_FILES["table2_tests"]),
    ("table2_manifest", PINNED_FILES["table2_manifest"]),
    ("table2_result", PINNED_FILES["table2_result"]),
    ("table2_csv", PINNED_FILES["table2_csv"]),
    ("table4_implementation", PINNED_FILES["table4_implementation"]),
    ("table4_tests", PINNED_FILES["table4_tests"]),
    ("preflight_certificate", PINNED_FILES["preflight_certificate"]),
    ("full_manifest", PINNED_FILES["full_manifest"]),
    ("full_result", PINNED_FILES["full_result"]),
    ("table4_csv", PINNED_FILES["table4_csv"]),
    ("definition_deltas", PINNED_FILES["deltas_csv"]),
    ("runtime_result_note", ROOT / "docs/AIpostdoc/results/audit_replicate_second_paper_born_pfeifer_two_definition_table4_runtime_2026_07_13.md"),
    ("runbook", ROOT / "docs/plans/audit_replicate_academic_science_pivot_visible_execution_runbook_2026_07_14.md"),
    ("package_readme", HERE / "README.md"),
    ("report_tex", HERE / "born_pfeifer_table4_replication_note.tex"),
    ("report_pdf", HERE / "born_pfeifer_table4_replication_note.pdf"),
    ("report_text", HERE / "born_pfeifer_table4_replication_note_pdf_text.txt"),
    ("package_verifier", HERE / "verify_born_pfeifer_table4_package.py"),
    ("reader_readback", HERE / "reader_readback.md"),
    ("independent_review", ROOT / "docs/reviews/audit_replicate_born_pfeifer_r5_report_package_review_2026_07_14.md"),
)


def canonical_json_bytes(value: Any) -> bytes:
    return (json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n").encode()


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
        ["git", "rev-parse", "HEAD"], cwd=ROOT, check=False, capture_output=True, text=True
    )
    return result.stdout.strip() or None if result.returncode == 0 else None


def build_manifest() -> dict[str, Any]:
    missing = [relative(path) for _, path in PACKAGE_FILES if not path.is_file()]
    if missing:
        raise RuntimeError(f"cannot build package manifest; missing files: {missing}")
    return {
        "schema_version": "born_pfeifer_table4_reader_package_manifest.v1",
        "package_id": "born_pfeifer_second_paper_pilot_2026_07_14",
        "created_at": "2026-07-14",
        "git_commit_at_manifest_write": git_head(),
        "scientific_status": "reviewed_same_source_object_reconstruction_with_limits",
        "provisional_verdict": "CORRECTED_TABLE4_PRINTED_PRECISION_RECONSTRUCTION_WITH_SAME_SOURCE_OBJECT_SUPPORT",
        "independent_material_review_status": "agree_after_focused_repair",
        "files": [
            {"role": role, "path": relative(path), "sha256": sha256_file(path)}
            for role, path in PACKAGE_FILES
        ],
        "reproduction_entry_points": {
            "package_check_no_model_execution": (
                "PYTHONDONTWRITEBYTECODE=1 python3 "
                "docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/"
                "10_report_and_code_package/verify_born_pfeifer_table4_package.py --check"
            )
        },
        "nonclaims": [
            "exact_author_runtime_replication",
            "independent_welfare_validity",
            "either_definition_uniquely_correct",
            "corrigendum_error_as_final_truth",
            "global_calvo_rotemberg_equivalence",
            "universal_paper_replication",
            "final_scientific_truth",
            "publication_acceptance",
            "product_readiness",
        ],
    }


def verify_pinned_hashes(errors: list[str], checks: dict[str, Any]) -> None:
    observed = {
        name: sha256_file(path) if path.is_file() else None for name, path in PINNED_FILES.items()
    }
    mismatches = {
        name: {"expected": EXPECTED_HASHES[name], "observed": observed[name]}
        for name in EXPECTED_HASHES
        if observed[name] != EXPECTED_HASHES[name]
    }
    if mismatches:
        errors.append("pinned_hash_mismatch")
    checks["pinned_hashes"] = {"mismatches": mismatches, "pass": not mismatches}


def verify_corpus(errors: list[str], checks: dict[str, Any]) -> None:
    rows = [json.loads(line) for line in PINNED_FILES["corpus_manifest"].read_text().splitlines() if line.strip()]
    row_errors: list[str] = []
    ids = [row.get("source_id") for row in rows]
    if len(rows) != 16:
        row_errors.append(f"expected_16_rows_observed_{len(rows)}")
    if len(ids) != len(set(ids)):
        row_errors.append("duplicate_source_id")
    status_counts: dict[str, int] = {}
    for row in rows:
        status = str(row.get("evidence_status"))
        status_counts[status] = status_counts.get(status, 0) + 1
        path = ROOT / str(row.get("local_path", ""))
        if not path.is_file():
            row_errors.append(f"missing:{row.get('source_id')}")
        elif sha256_file(path) != row.get("sha256"):
            row_errors.append(f"hash_mismatch:{row.get('source_id')}")
    expected_counts = {"accepted_input": 11, "access_record_only": 2, "rejected_identity": 3}
    if status_counts != expected_counts:
        row_errors.append("evidence_status_counts_mismatch")
    errors.extend(f"corpus:{error}" for error in row_errors)
    checks["corpus"] = {
        "row_count": len(rows),
        "status_counts": status_counts,
        "errors": row_errors,
        "pass": not row_errors,
    }


def verify_table2(errors: list[str], checks: dict[str, Any]) -> None:
    result = load_json(PINNED_FILES["table2_result"])
    manifest = load_json(PINNED_FILES["table2_manifest"])
    with PINNED_FILES["table2_csv"].open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    validation = result.get("validation", {})
    table2_pass = (
        result.get("status") == "accepted_table2_reconstruction_composite_definition_conflict_exposed"
        and validation.get("accepted") is True
        and validation.get("table2_cell_count") == 28
        and len(rows) == 28
        and all(row.get("printed_precision_match", "").lower() == "true" for row in rows)
        and math.isclose(
            float(validation.get("maximum_absolute_slope_identity_residual", math.nan)),
            1.734723475976807e-18,
            rel_tol=0.0,
            abs_tol=1e-30,
        )
        and manifest.get("status") == result.get("status")
        and manifest.get("environment", {}).get("cuda_visible_devices") == "-1"
    )
    if not table2_pass:
        errors.append("table2_scientific_gate_mismatch")
    checks["table2"] = {
        "row_count": len(rows),
        "maximum_slope_residual": validation.get("maximum_absolute_slope_identity_residual"),
        "pass": table2_pass,
    }


def verify_preflight(errors: list[str], checks: dict[str, Any]) -> None:
    certificate = load_json(PINNED_FILES["preflight_certificate"])
    per_case = certificate.get("per_case_validation", {})
    validations = [value for repeat in per_case.values() for value in repeat.values()]
    deterministic = list(certificate.get("deterministic_checks", {}).values())
    invariants = list(certificate.get("invariant_checks", {}).values())
    preflight_pass = (
        certificate.get("accepted") is True
        and certificate.get("all_case_vetoes_pass") is True
        and certificate.get("inventory_pass") is True
        and certificate.get("fresh_repeat_determinism_pass") is True
        and certificate.get("price_wage_definition_invariants_pass") is True
        and certificate.get("selected_same_slope_table_cells_pass") is True
        and len(validations) == 12
        and all(value.get("accepted") is True for value in validations)
        and len(deterministic) == 6
        and all(value.get("accepted") is True for value in deterministic)
        and len(invariants) == 4
        and all(value.get("accepted") is True for value in invariants)
    )
    if not preflight_pass:
        errors.append("preflight_gate_mismatch")
    checks["preflight"] = {
        "process_validation_count": len(validations),
        "deterministic_check_count": len(deterministic),
        "invariant_check_count": len(invariants),
        "pass": preflight_pass,
    }


def rounded_three(value: str) -> str:
    return str(Decimal(value).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP))


def verify_full_runtime(errors: list[str], checks: dict[str, Any]) -> None:
    result = load_json(PINNED_FILES["full_result"])
    manifest = load_json(PINNED_FILES["full_manifest"])
    with PINNED_FILES["table4_csv"].open(newline="", encoding="utf-8") as handle:
        table_rows = list(csv.DictReader(handle))
    with PINNED_FILES["deltas_csv"].open(newline="", encoding="utf-8") as handle:
        delta_rows = list(csv.DictReader(handle))

    full_dirs = sorted(path for path in (FULL / "full").iterdir() if path.is_dir())
    process_records = [load_json(path / "process_record.json") for path in full_dirs]
    payloads = [load_json(path / "runtime_payload.json") for path in full_dirs]
    validations = [load_json(path / "runtime_validation.json") for path in full_dirs]
    root_values = [
        abs(float(value)) for payload in payloads for value in payload.get("root_residuals", {}).values()
    ]
    max_root = max(root_values, default=math.inf)
    process_hashes_pass = all(
        sha256_file(path / "runtime_payload.json") == record.get("runtime_payload_sha256")
        and sha256_file(path / "runtime_validation.json") == record.get("runtime_validation_sha256")
        for path, record in zip(full_dirs, process_records, strict=True)
    )
    process_pass = (
        len(full_dirs) == 14
        and all(record.get("process_returncode") == 0 for record in process_records)
        and all(record.get("dispatch_fallback_used") is False for record in process_records)
        and all(record.get("runtime_validation_accepted") is True for record in process_records)
        and all(validation.get("accepted") is True for validation in validations)
        and all(value == 0 for payload in payloads for value in payload.get("solver_info", {}).values())
        and all(value == 0 for payload in payloads for value in payload.get("root_info", {}).values())
        and max_root <= ROOT_VETO
        and process_hashes_pass
    )

    printed_pass = (
        len(table_rows) == 32
        and all(row.get("printed_precision_match", "").lower() == "true" for row in table_rows)
        and all(rounded_three(row["display_value"]) == row["printed_target"] for row in table_rows)
    )
    max_display_residual = max(
        (float(row["display_absolute_residual"]) for row in table_rows), default=math.inf
    )
    delta_pass = len(delta_rows) == 80
    largest_delta = max(
        (abs(float(row["cross_minus_same_display"])) for row in delta_rows), default=math.inf
    )
    largest_welfare_delta = max(
        (
            abs(float(row["cross_minus_same_display"]))
            for row in delta_rows
            if "welfare" in row["output"]
        ),
        default=math.inf,
    )

    result_pass = (
        result.get("status") == "same_slope_32_of_32_printed_cells_match"
        and result.get("primary_criterion_pass") is True
        and result.get("all_runtime_vetoes_pass") is True
        and result.get("inventory_pass") is True
        and result.get("preflight_certificate_accepted") is True
        and result.get("definition_delta_row_count") == 80
        and len(result.get("per_case_validation", {})) == 16
        and all(value.get("accepted") is True for value in result.get("per_case_validation", {}).values())
        and result.get("table4_same_slope_evaluation", {}).get("all_32_printed_cells_match") is True
        and result.get("table4_same_slope_evaluation", {}).get("matched_count") == 32
        and manifest.get("primary_criterion_pass") is True
        and manifest.get("environment", {}).get("cpu_only_intentional") is True
        and manifest.get("environment", {}).get("cuda_visible_devices") == "-1"
        and manifest.get("preflight_certificate_sha256") == EXPECTED_HASHES["preflight_certificate"]
    )
    full_pass = process_pass and printed_pass and delta_pass and result_pass
    if not full_pass:
        errors.append("full_runtime_gate_mismatch")
    checks["full_runtime"] = {
        "fresh_process_count": len(full_dirs),
        "merged_case_count": len(result.get("per_case_validation", {})),
        "maximum_expansion_root_residual": max_root,
        "root_veto": ROOT_VETO,
        "same_slope_table_row_count": len(table_rows),
        "maximum_display_residual": max_display_residual,
        "definition_delta_row_count": len(delta_rows),
        "largest_absolute_output_delta": largest_delta,
        "largest_absolute_welfare_delta": largest_welfare_delta,
        "process_hashes_pass": process_hashes_pass,
        "pass": full_pass,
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
            mismatches[str(row.get("path"))] = {"expected": row.get("sha256"), "observed": observed}
    status_pass = (
        manifest.get("scientific_status") == "reviewed_same_source_object_reconstruction_with_limits"
        and manifest.get("independent_material_review_status") == "agree_after_focused_repair"
        and manifest.get("provisional_verdict")
        == "CORRECTED_TABLE4_PRINTED_PRECISION_RECONSTRUCTION_WITH_SAME_SOURCE_OBJECT_SUPPORT"
    )
    manifest_pass = expected_paths == observed_paths and not mismatches and status_pass
    if not manifest_pass:
        errors.append("package_manifest_mismatch")
    checks["package_manifest"] = {
        "declared_file_count": len(rows),
        "missing": sorted(expected_paths - observed_paths),
        "extra": sorted(observed_paths - expected_paths),
        "mismatches": mismatches,
        "reviewed_status_pass": status_pass,
        "pass": manifest_pass,
    }


def verify_reader_artifacts(errors: list[str], checks: dict[str, Any]) -> None:
    text_path = HERE / "born_pfeifer_table4_replication_note_pdf_text.txt"
    readme_path = HERE / "README.md"
    readback_path = HERE / "reader_readback.md"
    if not all(path.is_file() for path in (text_path, readme_path, readback_path)):
        errors.append("reader_artifact_missing")
        checks["reader_artifacts"] = {"pass": False}
        return
    report = " ".join(text_path.read_text(encoding="utf-8").lower().split())
    readme = " ".join(readme_path.read_text(encoding="utf-8").lower().split())
    readback = " ".join(readback_path.read_text(encoding="utf-8").lower().split())
    report_anchors = [
        "which composite welfare target?",
        "source-led definition audit",
        "28 printed cells",
        "1.734723475976807",
        "0.017805851063829793",
        "runtime design and evidence contract",
        "32/32 printed matches",
        "7.0516105177276245",
        "2.1872703040973973",
        "0.3618878715471877",
        "three separate ledgers",
        "same-source-object reconstruction",
        "falsifiers and unresolved evidence",
        "reviewed verdict",
        "independent read-only ma- terial review",
    ]
    readme_anchors = [
        "verify_born_pfeifer_table4_package.py --check",
        "cuda_visible_devices=-1",
        "reviewed_complete_with_limits",
        "independent welfare validity",
    ]
    readback_anchors = ["independent material review is preserved separately", "source/result boundary", "remaining reader risk"]
    missing_report = [anchor for anchor in report_anchors if anchor not in report]
    missing_readme = [anchor for anchor in readme_anchors if anchor not in readme]
    missing_readback = [anchor for anchor in readback_anchors if anchor not in readback]
    if missing_report or missing_readme or missing_readback:
        errors.append("reader_anchor_missing")
    checks["reader_artifacts"] = {
        "report_missing_anchors": missing_report,
        "readme_missing_anchors": missing_readme,
        "readback_missing_anchors": missing_readback,
        "pdf_bytes": (HERE / "born_pfeifer_table4_replication_note.pdf").stat().st_size,
        "pass": not missing_report and not missing_readme and not missing_readback,
    }


def validate() -> dict[str, Any]:
    errors: list[str] = []
    checks: dict[str, Any] = {}
    verify_pinned_hashes(errors, checks)
    verify_corpus(errors, checks)
    verify_table2(errors, checks)
    verify_preflight(errors, checks)
    verify_full_runtime(errors, checks)
    verify_manifest(errors, checks)
    verify_reader_artifacts(errors, checks)
    return {
        "schema_version": "born_pfeifer_table4_reader_package_validation.v1",
        "accepted": not errors,
        "errors": errors,
        "checks": checks,
        "manifest_path": relative(MANIFEST_PATH),
        "scientific_status": "reviewed_same_source_object_reconstruction_with_limits",
        "independent_material_review_status": "agree_after_focused_repair",
        "model_execution_performed": False,
        "nonclaim": "local package validation is not independent review, exact replication, final scientific truth, or product readiness",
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

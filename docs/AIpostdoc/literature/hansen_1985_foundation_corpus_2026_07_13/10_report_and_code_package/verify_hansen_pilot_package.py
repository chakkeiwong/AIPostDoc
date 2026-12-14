#!/usr/bin/env python3
"""Verify the reader-facing Hansen pilot package and its scientific inputs."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import subprocess
from pathlib import Path
from typing import Any


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
CORPUS = HERE.parent
FOUNDATION = CORPUS / "08_foundation_model"
PHASE03_RUN = FOUNDATION / "runs/phase03_first_order_cpu_2026_07_13/full"
PHASE04_RUN = FOUNDATION / "runs/phase04_dynare5_same_object_2026_07_13/full"
MANIFEST_PATH = HERE / "package_manifest.json"
VALIDATION_PATH = HERE / "package_validation.json"
TIMING_ABS_TOL = 1e-14
TIMING_REL_TOL = 0.0

SOURCE_HASHES = {
    "paper": "efaa8741ea20807212bdbad14a123ea2e94b5637ed124bc078709ae3ebcf00c1",
    "model": "e2ce4e5faf0ce7392299c5636fe6222576fb8ca8c75b2799a8937011c642dcc3",
    "helper": "656f76aff86f3f3738853b589df5f17cd102d8962e86f02ca81e234d5a823280",
}

PACKAGE_FILES = (
    ("corpus_manifest", CORPUS / "corpus_manifest.jsonl"),
    ("primary_paper", CORPUS / "00_seed_papers/hansen_1985_indivisible_labor_business_cycle.pdf"),
    ("pinned_model", CORPUS / "03_code_and_replication_sources/Hansen_1985.mod"),
    ("pinned_helper", CORPUS / "03_code_and_replication_sources/get_simul_replications.m"),
    ("technical_reading", CORPUS / "05_pi_reading_notes/hansen_1985_pi_reading_note.md"),
    ("source_derivations", CORPUS / "07_derivation_notes/hansen_1985_derivations.md"),
    ("source_code_alignment", FOUNDATION / "source_code_alignment_matrix.md"),
    ("phase03_plan", ROOT / "docs/plans/audit_replicate_fresh_paper_pilot_phase03_hansen_first_order_cpu_reconstruction_2026_07_13.md"),
    ("phase03_result", ROOT / "docs/AIpostdoc/results/audit_replicate_fresh_paper_pilot_phase03_hansen_first_order_cpu_reconstruction_2026_07_13.md"),
    ("phase03_implementation", FOUNDATION / "generated_reference/hansen_first_order_reconstruction.py"),
    ("phase03_tests", FOUNDATION / "generated_reference/test_hansen_first_order_reconstruction.py"),
    ("phase03_run_manifest", PHASE03_RUN / "run_manifest.json"),
    ("phase03_validation", PHASE03_RUN / "validation_report.json"),
    ("phase03_table", PHASE03_RUN / "table1_reconstruction.csv"),
    ("phase03_timing", PHASE03_RUN / "capital_timing_diagnostic.csv"),
    ("phase04_plan", ROOT / "docs/plans/audit_replicate_fresh_paper_pilot_phase04_hansen_dynare5_same_object_crosscheck_2026_07_13.md"),
    ("phase04_result", ROOT / "docs/AIpostdoc/results/audit_replicate_fresh_paper_pilot_phase04_hansen_dynare5_same_object_crosscheck_2026_07_13.md"),
    ("phase04_review", ROOT / "docs/reviews/audit_replicate_hansen_phase04_same_object_result_review_2026_07_13.md"),
    ("phase04_implementation", FOUNDATION / "generated_dynare5/hansen_dynare5_crosscheck.py"),
    ("phase04_tests", FOUNDATION / "generated_dynare5/test_hansen_dynare5_crosscheck.py"),
    ("phase04_run_manifest", PHASE04_RUN / "run_manifest.json"),
    ("phase04_validation", PHASE04_RUN / "validation_report.json"),
    ("phase04_table", PHASE04_RUN / "table1_crosscheck.csv"),
    ("phase04_timing", PHASE04_RUN / "capital_timing_diagnostic.csv"),
    ("phase04_rerun_certificate", PHASE04_RUN / "deterministic_rerun_comparison.json"),
    ("package_readme", HERE / "README.md"),
    ("report_tex", HERE / "hansen_1985_replication_note.tex"),
    ("report_pdf", HERE / "hansen_1985_replication_note.pdf"),
    ("report_text", HERE / "hansen_1985_replication_note_pdf_text.txt"),
    ("package_verifier", HERE / "verify_hansen_pilot_package.py"),
    ("reader_readback", HERE / "reader_readback.md"),
)

EXPECTED_TIMING = {
    "divisible": {
        "paper_mean": 0.06072215240818566,
        "paper_ci_low": 0.055091817509226385,
        "paper_ci_high": 0.06636474068119046,
        "code_mean": 0.35825562362217644,
        "code_ci_low": 0.354949509469062,
        "code_ci_high": 0.36162112351090203,
        "D": -0.2793661049610715,
        "D_ci_low": -0.2827316048497971,
        "D_ci_high": -0.27605999080795707,
    },
    "indivisible": {
        "paper_mean": 0.057289793606776794,
        "paper_ci_low": 0.05174752177571422,
        "paper_ci_high": 0.06267881401793828,
        "code_mean": 0.3586700795707854,
        "code_ci_low": 0.35548959187324364,
        "code_ci_high": 0.36185174419459326,
        "D": -0.28978056090968046,
        "D_ci_low": -0.29296222553348833,
        "D_ci_high": -0.2866000732121387,
    },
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


def timing_value_matches(observed: float, expected: float) -> bool:
    """Apply the package's strict absolute-only timing-value contract."""
    return math.isclose(
        observed,
        expected,
        rel_tol=TIMING_REL_TOL,
        abs_tol=TIMING_ABS_TOL,
    )


def git_value(*args: str) -> str | None:
    completed = subprocess.run(
        ["git", *args], cwd=ROOT, check=False, capture_output=True, text=True
    )
    return completed.stdout.strip() or None if completed.returncode == 0 else None


def build_manifest() -> dict[str, Any]:
    missing = [relative(path) for _, path in PACKAGE_FILES if not path.is_file()]
    if missing:
        raise RuntimeError(f"cannot build package manifest; missing files: {missing}")
    phase03_manifest = load_json(PHASE03_RUN / "run_manifest.json")
    phase04_manifest = load_json(PHASE04_RUN / "run_manifest.json")
    return {
        "schema_version": "hansen_1985_reader_package_manifest.v1",
        "package_id": "hansen_1985_fresh_paper_pilot_2026_07_13",
        "created_at": "2026-07-13",
        "git_commit_at_manifest_write": git_value("rev-parse", "HEAD"),
        "scientific_status": "reviewed_best_available_reconstruction_with_same_object_support",
        "phase03_verdict": "STRONG_SUPPORT",
        "phase04_verdict": "SAME_OBJECT_SUPPORT",
        "source_sha256": SOURCE_HASHES,
        "phase03_implementation_sha256": phase03_manifest["implementation_sha256"],
        "phase04_implementation_sha256": phase04_manifest["implementation_sha256"],
        "phase04_focused_test_sha256": phase04_manifest["focused_test_sha256"],
        "files": [
            {"role": role, "path": relative(path), "sha256": sha256_file(path)}
            for role, path in PACKAGE_FILES
        ],
        "reproduction_entry_points": {
            "package_check": (
                "PYTHONDONTWRITEBYTECODE=1 python3 "
                "docs/AIpostdoc/literature/hansen_1985_foundation_corpus_2026_07_13/"
                "10_report_and_code_package/verify_hansen_pilot_package.py --check"
            ),
            "phase03_tests": (
                "CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 python3 "
                "docs/AIpostdoc/literature/hansen_1985_foundation_corpus_2026_07_13/"
                "08_foundation_model/generated_reference/test_hansen_first_order_reconstruction.py"
            ),
            "phase04_tests": (
                "CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 python3 "
                "docs/AIpostdoc/literature/hansen_1985_foundation_corpus_2026_07_13/"
                "08_foundation_model/generated_dynare5/test_hansen_dynare5_crosscheck.py"
            ),
        },
        "nonclaims": [
            "hansen_original_finite_neighborhood_algorithm_recovered",
            "author_runtime_identity",
            "dynare_7_1_identity",
            "exact_replication",
            "paper_or_code_error_as_final_truth",
            "universal_paper_replication",
            "product_readiness",
            "publication_acceptance",
        ],
    }


def verify_corpus(errors: list[str], checks: dict[str, Any]) -> None:
    rows = [
        json.loads(line)
        for line in (CORPUS / "corpus_manifest.jsonl").read_text(
            encoding="utf-8"
        ).splitlines()
        if line.strip()
    ]
    source_ids = [row.get("source_id") for row in rows]
    corpus_errors: list[str] = []
    if len(rows) != 9:
        corpus_errors.append(f"expected_9_rows_observed_{len(rows)}")
    if len(source_ids) != len(set(source_ids)):
        corpus_errors.append("duplicate_source_id")
    for row in rows:
        path = ROOT / str(row.get("local_path", ""))
        if not path.is_file():
            corpus_errors.append(f"missing:{row.get('source_id')}")
        elif sha256_file(path) != row.get("sha256"):
            corpus_errors.append(f"hash_mismatch:{row.get('source_id')}")
    errors.extend(f"corpus:{item}" for item in corpus_errors)
    checks["corpus"] = {
        "row_count": len(rows),
        "unique_source_ids": len(set(source_ids)),
        "errors": corpus_errors,
        "pass": not corpus_errors,
    }


def verify_run_manifest(
    manifest_path: Path,
    hash_field: str,
    errors: list[str],
    checks: dict[str, Any],
    label: str,
) -> dict[str, Any]:
    manifest = load_json(manifest_path)
    run_dir = manifest_path.parent
    declared = manifest.get(hash_field, {})
    mismatches: dict[str, dict[str, str | None]] = {}
    if not isinstance(declared, dict) or not declared:
        errors.append(f"{label}:missing_{hash_field}")
        declared = {}
    for name, expected in declared.items():
        path = run_dir / name
        observed = sha256_file(path) if path.is_file() else None
        if observed != expected:
            mismatches[name] = {"expected": expected, "observed": observed}
    if mismatches:
        errors.append(f"{label}:artifact_hash_mismatch")
    checks[label] = {
        "manifest_path": relative(manifest_path),
        "artifact_count": len(declared),
        "mismatches": mismatches,
        "pass": not mismatches and bool(declared),
    }
    return manifest


def verify_scientific_inputs(errors: list[str], checks: dict[str, Any]) -> None:
    observed_sources = {
        "paper": sha256_file(CORPUS / "00_seed_papers/hansen_1985_indivisible_labor_business_cycle.pdf"),
        "model": sha256_file(CORPUS / "03_code_and_replication_sources/Hansen_1985.mod"),
        "helper": sha256_file(CORPUS / "03_code_and_replication_sources/get_simul_replications.m"),
    }
    if observed_sources != SOURCE_HASHES:
        errors.append("source_hash_mismatch")

    phase03_manifest = verify_run_manifest(
        PHASE03_RUN / "run_manifest.json",
        "output_hashes",
        errors,
        checks,
        "phase03_run",
    )
    phase04_manifest = verify_run_manifest(
        PHASE04_RUN / "run_manifest.json",
        "artifact_sha256",
        errors,
        checks,
        "phase04_run",
    )
    phase03_impl = FOUNDATION / "generated_reference/hansen_first_order_reconstruction.py"
    phase04_impl = FOUNDATION / "generated_dynare5/hansen_dynare5_crosscheck.py"
    phase04_tests = FOUNDATION / "generated_dynare5/test_hansen_dynare5_crosscheck.py"
    implementation_checks = {
        "phase03": sha256_file(phase03_impl)
        == phase03_manifest.get("implementation_sha256"),
        "phase04": sha256_file(phase04_impl)
        == phase04_manifest.get("implementation_sha256"),
        "phase04_tests": sha256_file(phase04_tests)
        == phase04_manifest.get("focused_test_sha256"),
    }
    if not all(implementation_checks.values()):
        errors.append("implementation_hash_mismatch")
    checks["implementation_hashes"] = {
        **implementation_checks,
        "pass": all(implementation_checks.values()),
    }

    phase03 = load_json(PHASE03_RUN / "validation_report.json")
    phase04 = load_json(PHASE04_RUN / "validation_report.json")
    phase03_pass = (
        phase03.get("checks", {}).get("all_numerical_vetoes_pass") is True
        and phase03.get("timing_classification", {}).get("verdict")
        == "STRONG_SUPPORT"
    )
    phase04_pass = (
        phase04.get("all_numerical_vetoes_pass") is True
        and phase04.get("full_primary_criterion_pass") is True
        and phase04.get("phase04_verdict") == "SAME_OBJECT_SUPPORT"
        and phase04.get("deterministic_rerun_scientific_hashes_pass") is True
        and phase04.get("phase04_execution_code_hashes_unchanged") is True
    )
    phase03_timing_pass = True
    phase03_abs_differences: list[float] = []
    for branch, expected in EXPECTED_TIMING.items():
        observed = phase03.get("timing_pooled", {}).get(branch, {})
        for field, target in expected.items():
            observed_value = float(observed.get(field, math.nan))
            if math.isfinite(observed_value):
                phase03_abs_differences.append(abs(observed_value - target))
            if not timing_value_matches(observed_value, target):
                phase03_timing_pass = False
    if not phase03_pass:
        errors.append("phase03_scientific_verdict_invalid")
    if not phase04_pass:
        errors.append("phase04_scientific_verdict_invalid")
    if not phase03_timing_pass:
        errors.append("phase03_pooled_timing_values_drifted")

    with (PHASE04_RUN / "capital_timing_diagnostic.csv").open(
        encoding="utf-8", newline=""
    ) as handle:
        timing_rows = list(csv.DictReader(handle))
    batch_rows = [row for row in timing_rows if row["scope"].startswith("batch_")]
    batch_sign_pass = len(batch_rows) == 10 and all(float(row["D"]) < 0 for row in batch_rows)
    pooled_rows = {
        row["branch"]: row
        for row in timing_rows
        if row["scope"] == "pooled_equal_batch_weight"
    }
    phase04_timing_pass = set(pooled_rows) == set(EXPECTED_TIMING)
    phase04_abs_differences: list[float] = []
    for branch, expected in EXPECTED_TIMING.items():
        observed = pooled_rows.get(branch, {})
        for field, target in expected.items():
            observed_value = float(observed.get(field, math.nan))
            if math.isfinite(observed_value):
                phase04_abs_differences.append(abs(observed_value - target))
            if not timing_value_matches(observed_value, target):
                phase04_timing_pass = False
    if not batch_sign_pass:
        errors.append("phase04_batch_timing_signs_invalid")
    if not phase04_timing_pass:
        errors.append("phase04_pooled_timing_values_drifted")
    tolerance_probe_reference = 0.358
    tolerance_probe_drift = 1e-10
    default_relative_tolerance_would_accept_probe = math.isclose(
        tolerance_probe_reference + tolerance_probe_drift,
        tolerance_probe_reference,
        abs_tol=TIMING_ABS_TOL,
    )
    strict_tolerance_self_check = (
        timing_value_matches(
            tolerance_probe_reference + TIMING_ABS_TOL / 2,
            tolerance_probe_reference,
        )
        and not timing_value_matches(
            tolerance_probe_reference + tolerance_probe_drift,
            tolerance_probe_reference,
        )
        and default_relative_tolerance_would_accept_probe
    )
    if not strict_tolerance_self_check:
        errors.append("strict_absolute_tolerance_self_check_failed")
    timing_tolerance_contract = {
        "rel_tol": TIMING_REL_TOL,
        "abs_tol": TIMING_ABS_TOL,
        "phase03_max_abs_difference": max(phase03_abs_differences, default=None),
        "phase04_max_abs_difference": max(phase04_abs_differences, default=None),
        "self_check": {
            "reference": tolerance_probe_reference,
            "accepted_in_tolerance_drift": TIMING_ABS_TOL / 2,
            "rejected_out_of_tolerance_drift": tolerance_probe_drift,
            "default_relative_tolerance_would_accept_rejected_drift": (
                default_relative_tolerance_would_accept_probe
            ),
            "pass": strict_tolerance_self_check,
        },
    }
    checks["scientific_verdicts"] = {
        "source_hashes": observed_sources,
        "timing_tolerance_contract": timing_tolerance_contract,
        "phase03_pass": phase03_pass,
        "phase04_pass": phase04_pass,
        "phase03_pooled_timing_values_pass": phase03_timing_pass,
        "phase04_pooled_timing_values_pass": phase04_timing_pass,
        "all_ten_batch_losses_negative": batch_sign_pass,
        "pass": (
            phase03_pass
            and phase04_pass
            and phase03_timing_pass
            and phase04_timing_pass
            and batch_sign_pass
            and strict_tolerance_self_check
        ),
    }


def verify_package_manifest(errors: list[str], checks: dict[str, Any]) -> None:
    if not MANIFEST_PATH.is_file():
        errors.append("package_manifest_missing")
        checks["package_manifest"] = {"pass": False}
        return
    manifest = load_json(MANIFEST_PATH)
    rows = manifest.get("files", [])
    expected_paths = {relative(path) for _, path in PACKAGE_FILES}
    observed_paths = {
        row.get("path") for row in rows if isinstance(row, dict) and row.get("path")
    }
    mismatches: dict[str, dict[str, str | None]] = {}
    for row in rows:
        if not isinstance(row, dict):
            errors.append("package_manifest_row_not_object")
            continue
        path_value = row.get("path")
        expected = row.get("sha256")
        path = ROOT / str(path_value)
        observed = sha256_file(path) if path.is_file() and not path.is_symlink() else None
        if observed != expected:
            mismatches[str(path_value)] = {"expected": expected, "observed": observed}
    missing = sorted(expected_paths - observed_paths)
    extra = sorted(observed_paths - expected_paths)
    if missing:
        errors.append("package_manifest_required_paths_missing")
    if extra:
        errors.append("package_manifest_unexpected_paths")
    if mismatches:
        errors.append("package_manifest_hash_mismatch")
    checks["package_manifest"] = {
        "schema_version": manifest.get("schema_version"),
        "declared_file_count": len(rows),
        "missing": missing,
        "extra": extra,
        "mismatches": mismatches,
        "pass": not missing and not extra and not mismatches,
    }


def verify_reader_artifacts(errors: list[str], checks: dict[str, Any]) -> None:
    text_path = HERE / "hansen_1985_replication_note_pdf_text.txt"
    readme_path = HERE / "README.md"
    if not text_path.is_file() or not readme_path.is_file():
        errors.append("reader_artifact_missing")
        checks["reader_artifacts"] = {"pass": False}
        return
    report = " ".join(text_path.read_text(encoding="utf-8").lower().split())
    readme = " ".join(readme_path.read_text(encoding="utf-8").lower().split())
    report_anchors = [
        "which capital stock?",
        "the economic mechanism",
        "paper-to-code timing",
        "reconstruction design",
        "numerical validity before interpretation",
        "0.0607",
        "0.3583",
        "0.0573",
        "0.3587",
        "quarterly calibration",
        "innovation standard deviation 0.00712",
        "nearly, but not exactly, unchanged",
        "0.35284/0.35330",
        "0.46511/0.46574",
        "finite-neighborhood",
        "not an exact replication",
        "reproducing the package",
        "best available reconstruction",
    ]
    readme_anchors = [
        "verify_hansen_pilot_package.py --check",
        "cuda_visible_devices=-1",
        "same_object_support",
        "not exact replication",
    ]
    missing_report = [anchor for anchor in report_anchors if anchor not in report]
    missing_readme = [anchor for anchor in readme_anchors if anchor not in readme]
    if missing_report:
        errors.append("report_text_anchor_missing")
    if missing_readme:
        errors.append("readme_anchor_missing")
    checks["reader_artifacts"] = {
        "report_missing_anchors": missing_report,
        "readme_missing_anchors": missing_readme,
        "pdf_bytes": (HERE / "hansen_1985_replication_note.pdf").stat().st_size
        if (HERE / "hansen_1985_replication_note.pdf").is_file()
        else 0,
        "pass": not missing_report and not missing_readme,
    }


def validate() -> dict[str, Any]:
    errors: list[str] = []
    checks: dict[str, Any] = {}
    verify_corpus(errors, checks)
    verify_scientific_inputs(errors, checks)
    verify_package_manifest(errors, checks)
    verify_reader_artifacts(errors, checks)
    return {
        "schema_version": "hansen_1985_reader_package_validation.v1",
        "accepted": not errors,
        "errors": errors,
        "checks": checks,
        "manifest_path": relative(MANIFEST_PATH),
        "scientific_status": "reviewed_best_available_reconstruction_with_same_object_support",
        "nonclaim": "package validity is not exact replication, final scientific truth, or product readiness",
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

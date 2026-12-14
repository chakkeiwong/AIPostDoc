#!/usr/bin/env python3
"""Validate D127 final restricted package references."""

from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any

import h5py
import numpy as np


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
D127 = FOUNDATION / "bgs_d127_final_restricted_candidate_report_or_strong_posterior_protocol_decision_2026_06_27"
D125 = FOUNDATION / "bgs_d125_thread_limited_runtime_acceleration_and_contract_decision_2026_06_27"

RESULT_JSON = RUN / "d128_final_restricted_package_validation_result.json"
SUMMARY_TSV = RUN / "d128_final_restricted_package_validation_summary.tsv"


REQUIRED_FILES = {
    "C1_d75d_joint_mod": FOUNDATION / "bgs_d75_remaining_blocker_resolution_2026_06_23/local_inputs/d75d_joint.mod",
    "C2_d75d_joint_mode": FOUNDATION / "bgs_d75_remaining_blocker_resolution_2026_06_23/local_inputs/d75d_joint_mode.mat",
    "C3_d76_restricted_yaml": FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/local_inputs/bgs_rnk_exo_l68a_d75d_restricted.yaml",
    "C4_d76_matchedH_replay": FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/local_inputs/d76_d75d_matchedH_replay.mod",
    "C5_d74_d63_matched_mod": FOUNDATION / "bgs_d74_final_matched_finite_family_code_and_report_2026_06_22/local_inputs/d74_d63_matched_finite_family.mod",
    "C6_d74_d64_matched_mod": FOUNDATION / "bgs_d74_final_matched_finite_family_code_and_report_2026_06_22/local_inputs/d74_d64_matched_finite_family.mod",
    "P1_d125_seed12511_hdf": D125 / "run/output/d125_long_64w8192_4p_seed12511_64w8192_4p.h5",
    "P2_d125_seed12512_hdf": D125 / "run/output/d125_long2_64w8192_4p_seed12512_64w8192_4p.h5",
    "P3_d125_comparison_json": D125 / "run/d125_two_long_replicate_comparison_result.json",
    "R1_d127_report_md": D127 / "final_restricted_candidate_report_d127.md",
    "R2_d127_readable_tex": D127 / "final_restricted_candidate_report_d127_readable.tex",
    "R3_d127_readable_pdf": D127 / "final_restricted_candidate_report_d127_readable.pdf",
    "R4_d127_claim_gate": D127 / "final_claim_gate_table_d127.md",
    "R5_d127_phase_close": D127 / "d127_phase_close_record.md",
    "R6_w55_choice_record": D127 / "w55_next_endpoint_choice_record.md",
}

HDF_EXPECTATIONS = {
    "P1_d125_seed12511_hdf": {"iteration": 8192, "nwalkers": 64, "ndim": 45},
    "P2_d125_seed12512_hdf": {"iteration": 8192, "nwalkers": 64, "ndim": 45},
}


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def inspect_hdf(name: str, path: Path) -> dict[str, Any]:
    out: dict[str, Any] = {
        "artifact_id": name,
        "path": rel(path),
        "kind": "hdf",
        "exists": path.exists(),
        "size_bytes": path.stat().st_size if path.exists() else 0,
        "status": "missing",
        "iteration": None,
        "nwalkers": None,
        "ndim": None,
        "finite_log_prob": None,
        "accepted_moves": None,
        "acceptance_fraction": None,
        "message": "",
    }
    if not path.exists():
        out["message"] = "file missing"
        return out
    try:
        with h5py.File(path, "r") as handle:
            iteration = int(handle["mcmc"].attrs.get("iteration", -1))
            chain = np.asarray(handle["mcmc/chain"][:iteration])
            log_prob = np.asarray(handle["mcmc/log_prob"][:iteration])
            accepted = np.asarray(handle["mcmc/accepted"][:iteration])
        out["iteration"] = iteration
        out["nwalkers"] = int(chain.shape[1]) if chain.ndim == 3 else None
        out["ndim"] = int(chain.shape[2]) if chain.ndim == 3 else None
        out["finite_log_prob"] = bool(np.isfinite(log_prob).all())
        out["accepted_moves"] = int(np.asarray(accepted).sum())
        out["acceptance_fraction"] = float(np.asarray(accepted).sum() / max(1, log_prob.size))
        expected = HDF_EXPECTATIONS[name]
        ok = (
            out["iteration"] == expected["iteration"]
            and out["nwalkers"] == expected["nwalkers"]
            and out["ndim"] == expected["ndim"]
            and out["finite_log_prob"] is True
        )
        out["status"] = "pass" if ok else "fail"
        out["message"] = "hdf expectations satisfied" if ok else "hdf expectations failed"
    except Exception as exc:  # noqa: BLE001
        out["status"] = "fail"
        out["message"] = f"{type(exc).__name__}: {exc}"
    return out


def inspect_file(name: str, path: Path) -> dict[str, Any]:
    exists = path.exists()
    size = path.stat().st_size if exists else 0
    return {
        "artifact_id": name,
        "path": rel(path),
        "kind": "file",
        "exists": exists,
        "size_bytes": size,
        "status": "pass" if exists and size > 0 else "fail",
        "iteration": "",
        "nwalkers": "",
        "ndim": "",
        "finite_log_prob": "",
        "accepted_moves": "",
        "acceptance_fraction": "",
        "message": "exists and nonempty" if exists and size > 0 else "missing or empty",
    }


def inspect_comparison(path: Path) -> dict[str, Any]:
    out = inspect_file("P3_d125_comparison_json", path)
    out["kind"] = "comparison_json"
    if out["status"] != "pass":
        return out
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        decision = data.get("decision", {})
        ok = (
            data.get("verdict") == "D125_TWO_LONG_REPLICATE_RESTRICTED_REPORT_GATE_PASS_WITH_NONCLAIMS"
            and decision.get("restricted_report_gate_candidate") is True
            and decision.get("finite_both") is True
            and decision.get("acceptance_both") is True
            and decision.get("tau_reportable_both") is True
            and decision.get("log_prob_neighborhood_ok") is True
            and decision.get("parameter_spread_ok") is True
        )
        out["status"] = "pass" if ok else "fail"
        out["message"] = "comparison gate pass" if ok else "comparison gate mismatch"
    except Exception as exc:  # noqa: BLE001
        out["status"] = "fail"
        out["message"] = f"{type(exc).__name__}: {exc}"
    return out


def main() -> None:
    rows: list[dict[str, Any]] = []
    for name, path in REQUIRED_FILES.items():
        if name in HDF_EXPECTATIONS:
            rows.append(inspect_hdf(name, path))
        elif name == "P3_d125_comparison_json":
            rows.append(inspect_comparison(path))
        else:
            rows.append(inspect_file(name, path))

    failures = [row for row in rows if row["status"] != "pass"]
    result = {
        "phase": "D128",
        "objective": "validate D127 final restricted package references",
        "verdict": "D128_FINAL_RESTRICTED_PACKAGE_VALIDATED" if not failures else "D128_FINAL_RESTRICTED_PACKAGE_VALIDATION_BLOCKED_WITH_EXACT_MISSING_ARTIFACTS",
        "all_pass": not failures,
        "artifact_count": len(rows),
        "failure_count": len(failures),
        "failures": failures,
        "non_claims": [
            "no_active_lamb_cbl_repair",
            "no_full_54_model",
            "no_posterior_strong_convergence_claim",
            "no_shock_counterfactual_readiness",
            "no_unique_bgs_truth",
        ],
        "artifacts": {
            "result_json": rel(RESULT_JSON),
            "summary_tsv": rel(SUMMARY_TSV),
        },
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=str) + "\n", encoding="utf-8")
    write_tsv(
        SUMMARY_TSV,
        rows,
        [
            "artifact_id",
            "kind",
            "status",
            "exists",
            "size_bytes",
            "iteration",
            "nwalkers",
            "ndim",
            "finite_log_prob",
            "accepted_moves",
            "acceptance_fraction",
            "path",
            "message",
        ],
    )
    print(json.dumps({"verdict": result["verdict"], "all_pass": result["all_pass"], "failure_count": result["failure_count"]}, sort_keys=True))


if __name__ == "__main__":
    main()

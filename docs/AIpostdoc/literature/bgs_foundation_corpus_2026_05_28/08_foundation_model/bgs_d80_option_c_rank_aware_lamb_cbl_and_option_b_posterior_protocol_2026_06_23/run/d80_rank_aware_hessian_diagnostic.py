#!/usr/bin/env python3
"""Rank-aware Hessian/covariance diagnostics for D80 active-lamb_cbl debugging."""

from __future__ import annotations

import csv
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
PROGRESS = PKG / "progress_ledger.md"
TARGET = "lamb_cbl"


@dataclass(frozen=True)
class Artifact:
    label: str
    path: Path
    role: str


FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

DEFAULT_ARTIFACTS = [
    Artifact(
        "d75_active_lamb_cbl_calibrated_h",
        FOUNDATION
        / "bgs_d75_remaining_blocker_resolution_2026_06_23/local_inputs/"
        / "d75a_calibrated_h_lcbl_active/Output/d75a_calibrated_h_lcbl_active_mode.mat",
        "active_lamb_cbl_failure_after_D74_D75D_measurement_covariance",
    ),
    Artifact(
        "d75d_fixed_low_lamb_cbl_0149",
        FOUNDATION
        / "bgs_d75_remaining_blocker_resolution_2026_06_23/local_inputs/"
        / "d75d_joint/Output/d75d_joint_mode.mat",
        "leading_restricted_fixed_lamb_cbl_candidate",
    ),
    Artifact(
        "d62_active_lamb_cbl_source_wage_support",
        FOUNDATION
        / "bgs_d62_wage_pac_source_first_repair_2026_06_22/local_inputs/"
        / "d62w_lcbl_zwsrc/Output/d62w_lcbl_zwsrc_mode.mat",
        "predecessor_active_lamb_cbl_failure",
    ),
    Artifact(
        "d62_fixed_source_lamb_cbl_2_joint_phi_y_lev",
        FOUNDATION
        / "bgs_d62_wage_pac_source_first_repair_2026_06_22/local_inputs/"
        / "d62i_phiy_lev_lcblsrc_zwsrc/Output/d62i_phiy_lev_lcblsrc_zwsrc_mode.mat",
        "predecessor_fixed_source_lamb_cbl_success",
    ),
    Artifact(
        "d60_active_lamb_cbl_source_banker_support",
        FOUNDATION
        / "bgs_d60_termspread_leverage_repair_2026_06_21/local_inputs/"
        / "d60d_lcbl_sb/Output/d60d_lcbl_sb_mode.mat",
        "predecessor_active_lamb_cbl_source_banker_support",
    ),
    Artifact(
        "d60_active_lamb_cbl_source_banker_rhoz_support",
        FOUNDATION
        / "bgs_d60_termspread_leverage_repair_2026_06_21/local_inputs/"
        / "d60e_lcbl_sbrz/Output/d60e_lcbl_sbrz_mode.mat",
        "predecessor_active_lamb_cbl_source_banker_and_rhoz_support",
    ),
]


def mat_names(raw: np.ndarray) -> list[str]:
    names: list[str] = []
    arr = np.asarray(raw)
    if arr.ndim == 1:
        iterator = arr
    else:
        iterator = arr[:, 0]
    for item in iterator:
        if isinstance(item, np.ndarray):
            if item.size == 0:
                names.append("")
            else:
                names.append(str(item.reshape(-1)[0]))
        else:
            names.append(str(item))
    return names


def finite_count(array: np.ndarray) -> str:
    return f"{int(np.isfinite(array).sum())}/{int(array.size)}"


def cholesky_status(matrix: np.ndarray) -> str:
    if not np.isfinite(matrix).all():
        return "fail:nonfinite"
    try:
        np.linalg.cholesky(matrix)
        return "pass"
    except Exception as exc:  # pragma: no cover - diagnostic script
        return f"fail:{type(exc).__name__}"


def classify_finite_symmetric(sym: np.ndarray, tol: float) -> dict[str, Any]:
    vals, vecs = np.linalg.eigh(sym)
    order = np.argsort(vals)
    min_eig = float(vals[order[0]])
    max_eig = float(vals[order[-1]])
    neg = int((vals < -tol).sum())
    near_zero = int((np.abs(vals) <= tol).sum())
    rank = int((vals > tol).sum())
    chol = cholesky_status(sym)
    if chol == "pass":
        classification = "finite_positive_definite"
    elif neg == 0 and near_zero > 0:
        classification = "finite_positive_semidefinite_or_rank_deficient"
    elif neg > 0:
        classification = "finite_indefinite_negative_curvature"
    else:
        classification = "finite_cholesky_failed_unclassified"

    clipped = np.clip(vals, 0.0, None)
    sqrt_matrix = (vecs * np.sqrt(clipped)) @ vecs.T
    reconstruction = sqrt_matrix @ sqrt_matrix.T
    denom = float(np.linalg.norm(sym, ord="fro")) or 1.0
    recon_error = float(np.linalg.norm(reconstruction - sym, ord="fro") / denom)
    svd_certificate = {
        "eligible": bool(neg == 0),
        "rank": rank,
        "relative_reconstruction_error_from_clipped_eigensqrt": recon_error,
        "note": (
            "eligible only for all-finite positive semidefinite matrices; "
            "not a repair for nonfinite or negative-curvature Hessians"
        ),
    }
    return {
        "classification": classification,
        "hh_cholesky": chol,
        "min_eigenvalue": min_eig,
        "max_eigenvalue": max_eig,
        "negative_eigenvalue_count": neg,
        "near_zero_eigenvalue_count": near_zero,
        "rank_tol": tol,
        "effective_rank": rank,
        "smallest_eigenvalues": [float(vals[idx]) for idx in order[: min(10, len(vals))]],
        "eigenvectors": vecs,
        "eigenvalues": vals,
        "eigen_order": order,
        "svd_square_root_certificate": svd_certificate,
    }


def top_loadings(names: list[str], vec: np.ndarray, top: int = 8) -> list[dict[str, Any]]:
    idxs = np.argsort(np.abs(vec))[::-1][:top]
    return [
        {
            "parameter": names[idx],
            "loading": float(vec[idx]),
            "abs_loading": float(abs(vec[idx])),
        }
        for idx in idxs
    ]


def nonfinite_rows(hh: np.ndarray, names: list[str]) -> list[dict[str, Any]]:
    bad = ~np.isfinite(hh)
    rows = []
    for idx, name in enumerate(names):
        row_bad = int(bad[idx, :].sum())
        col_bad = int(bad[:, idx].sum())
        if row_bad or col_bad:
            rows.append(
                {
                    "parameter": name,
                    "row_nonfinite": row_bad,
                    "col_nonfinite": col_bad,
                    "combined": row_bad + col_bad,
                }
            )
    rows.sort(key=lambda item: (-int(item["combined"]), str(item["parameter"])))
    return rows


def subspace_after_dropping(hh: np.ndarray, names: list[str], drop_name: str, tol: float) -> dict[str, Any]:
    if drop_name not in names:
        return {"drop_parameter": drop_name, "available": False, "reason": "parameter_absent"}
    idx = names.index(drop_name)
    keep = [i for i in range(len(names)) if i != idx]
    sub = 0.5 * (hh[np.ix_(keep, keep)] + hh[np.ix_(keep, keep)].T)
    result: dict[str, Any] = {
        "drop_parameter": drop_name,
        "available": True,
        "dimension": len(keep),
        "finite": bool(np.isfinite(sub).all()),
        "finite_count": finite_count(sub),
    }
    if np.isfinite(sub).all():
        finite = classify_finite_symmetric(sub, tol)
        finite.pop("eigenvectors", None)
        finite.pop("eigenvalues", None)
        finite.pop("eigen_order", None)
        result.update(finite)
    else:
        result["classification"] = "subspace_nonfinite"
        result["hh_cholesky"] = "fail:nonfinite"
    return result


def inspect_artifact(artifact: Artifact, tol: float = 1e-8) -> dict[str, Any]:
    result: dict[str, Any] = {
        "label": artifact.label,
        "role": artifact.role,
        "mode_path": str(artifact.path.relative_to(ROOT)) if artifact.path.exists() else str(artifact.path),
        "mode_file_present": artifact.path.exists(),
        "target_parameter": TARGET,
        "non_claim": "D80 rank-aware diagnostic only; no posterior/convergence/final BGS truth claim.",
    }
    if not artifact.path.exists():
        result["classification"] = "missing_mode_file"
        return result

    data = sio.loadmat(artifact.path)
    names = mat_names(data["parameter_names"]) if "parameter_names" in data else []
    result["parameter_count"] = len(names)
    result["target_present"] = TARGET in names
    if "xparam1" in data:
        xparam = np.asarray(data["xparam1"], dtype=float).reshape(-1)
        result["xparam1_finite"] = finite_count(xparam)
        if names and len(names) == xparam.size:
            result["target_mode_value"] = float(xparam[names.index(TARGET)]) if TARGET in names else None
            result["mode_values_of_interest"] = {
                name: float(xparam[names.index(name)])
                for name in ["lamb_cbl", "LEV", "phi_y", "pac", "theta"]
                if name in names
            }
    if "fval" in data:
        result["fval"] = float(np.asarray(data["fval"], dtype=float).reshape(-1)[0])
    if "hh" not in data:
        result["classification"] = "missing_hessian"
        return result

    hh = np.asarray(data["hh"], dtype=float)
    result["hh_shape"] = list(hh.shape)
    result["hh_finite"] = finite_count(hh)
    result["hh_nonfinite_entries"] = int((~np.isfinite(hh)).sum())
    result["drop_target_subspace"] = subspace_after_dropping(hh, names, TARGET, tol)

    if not np.isfinite(hh).all():
        rows = nonfinite_rows(hh, names)
        result["classification"] = "nonfinite_surface_not_svd_repairable"
        result["hh_cholesky"] = "fail:nonfinite"
        result["nonfinite_rowcol"] = rows
        result["nonfinite_parameter_names"] = [row["parameter"] for row in rows]
        result["svd_square_root_certificate"] = {
            "eligible": False,
            "reason": "nonfinite_matrix_entries",
            "note": "SVD/eigensqrt cannot repair an undefined covariance/Hessian row.",
        }
        return result

    sym = 0.5 * (hh + hh.T)
    finite = classify_finite_symmetric(sym, tol)
    vecs = finite.pop("eigenvectors")
    vals = finite.pop("eigenvalues")
    order = finite.pop("eigen_order")
    result.update(finite)
    result["weak_directions"] = [
        {
            "rank": rank,
            "eigenvalue": float(vals[eig_idx]),
            "top_loadings": top_loadings(names, vecs[:, eig_idx]),
        }
        for rank, eig_idx in enumerate(order[: min(5, len(order))], start=1)
    ]
    return result


def write_summary(rows: list[dict[str, Any]]) -> None:
    fields = [
        "label",
        "role",
        "mode_file_present",
        "parameter_count",
        "target_present",
        "target_mode_value",
        "fval",
        "hh_finite",
        "hh_nonfinite_entries",
        "hh_cholesky",
        "classification",
        "min_eigenvalue",
        "negative_eigenvalue_count",
        "near_zero_eigenvalue_count",
        "effective_rank",
        "drop_target_classification",
        "drop_target_cholesky",
        "drop_target_min_eigenvalue",
        "svd_eligible",
    ]
    flat_rows = []
    for row in rows:
        drop = row.get("drop_target_subspace", {})
        cert = row.get("svd_square_root_certificate", {})
        flat_rows.append(
            {
                **row,
                "drop_target_classification": drop.get("classification"),
                "drop_target_cholesky": drop.get("hh_cholesky"),
                "drop_target_min_eigenvalue": drop.get("min_eigenvalue"),
                "svd_eligible": cert.get("eligible"),
            }
        )
    with (RUN / "d80_rank_aware_hessian_summary.tsv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(flat_rows)

    detail_fields = ["label", "kind", "rank", "eigenvalue", "parameter", "loading", "abs_loading", "row_nonfinite", "col_nonfinite", "combined"]
    detail_rows: list[dict[str, Any]] = []
    for row in rows:
        for direction in row.get("weak_directions", []):
            for item in direction["top_loadings"]:
                detail_rows.append(
                    {
                        "label": row["label"],
                        "kind": "weak_direction",
                        "rank": direction["rank"],
                        "eigenvalue": direction["eigenvalue"],
                        **item,
                    }
                )
        for item in row.get("nonfinite_rowcol", []):
            detail_rows.append({"label": row["label"], "kind": "nonfinite_rowcol", **item})
    with (RUN / "d80_rank_aware_hessian_detail.tsv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=detail_fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(detail_rows)


def main() -> None:
    RUN.mkdir(parents=True, exist_ok=True)
    results = [inspect_artifact(artifact) for artifact in DEFAULT_ARTIFACTS]
    (RUN / "d80_rank_aware_hessian_diagnostic.json").write_text(
        json.dumps(results, indent=2) + "\n",
        encoding="utf-8",
    )
    write_summary(results)
    PROGRESS.write_text(
        PROGRESS.read_text(encoding="utf-8")
        + "| 2026-06-23 diagnostic | Ran rank-aware Hessian/covariance classification for active and fixed `lamb_cbl` artifacts. | `run/d80_rank_aware_hessian_*` | complete |\n",
        encoding="utf-8",
    )
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()

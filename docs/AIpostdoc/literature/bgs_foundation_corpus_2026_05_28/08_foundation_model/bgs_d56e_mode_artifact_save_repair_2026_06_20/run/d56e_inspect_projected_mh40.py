#!/usr/bin/env python3
"""Inspect the D56E projected-mode 40-draw mechanics confirmation."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import scipy.io as sio


PACKAGE = Path(__file__).resolve().parents[1]
OUTPUT_MODE = PACKAGE / "local_inputs/d56e_projected_mode_mh40/Output/d56e_projected_mode_mh40_mh_mode.mat"
CHAIN = PACKAGE / "local_inputs/d56e_projected_mode_mh40/metropolis/d56e_projected_mode_mh40_mh1_blck1.mat"
RESULTS = PACKAGE / "local_inputs/d56e_projected_mode_mh40/Output/d56e_projected_mode_mh40_results.mat"
STDOUT = PACKAGE / "run/logs/d56e_projected_mh40_dynare_stdout.log"
STDERR = PACKAGE / "run/logs/d56e_projected_mh40_dynare_stderr.log"
OUT_JSON = PACKAGE / "run/d56e_projected_mh40_inspection.json"
OUT_TSV = PACKAGE / "run/d56e_projected_mh40_inspection.tsv"


def finite_count(array: np.ndarray) -> str:
    return f"{int(np.isfinite(array).sum())}/{int(array.size)}"


def scalar_or_na(data: dict[str, object], key: str) -> str:
    if key not in data:
        return "N/A"
    value = np.asarray(data[key]).reshape(-1)
    if value.size == 0:
        return "N/A"
    return str(float(value[0]))


def cholesky_status(matrix: np.ndarray) -> str:
    try:
        np.linalg.cholesky(matrix)
        return "pass"
    except Exception as exc:  # pragma: no cover - diagnostic script
        return f"fail:{type(exc).__name__}"


def main() -> None:
    result: dict[str, object] = {
        "output_mode_present": OUTPUT_MODE.exists(),
        "chain_present": CHAIN.exists(),
        "results_present": RESULTS.exists(),
        "stdout_present": STDOUT.exists(),
        "stderr_present": STDERR.exists(),
    }

    if OUTPUT_MODE.exists():
        mode = sio.loadmat(OUTPUT_MODE)
        xparam1 = np.asarray(mode["xparam1"]).reshape(-1)
        hh = np.asarray(mode["hh"])
        hh_sym = (hh + hh.T) / 2
        result.update(
            {
                "output_mode_xparam1_shape": list(np.asarray(mode["xparam1"]).shape),
                "output_mode_xparam1_finite": finite_count(xparam1),
                "output_mode_hh_shape": list(hh.shape),
                "output_mode_hh_finite": finite_count(hh),
                "output_mode_hh_sym_abs_max": float(np.nanmax(np.abs(hh - hh.T))),
                "output_mode_hh_sym_eig_min": float(np.linalg.eigvalsh(hh_sym).min()),
                "output_mode_hh_sym_nonpositive_count": int((np.linalg.eigvalsh(hh_sym) <= 0).sum()),
                "output_mode_hh_cholesky": cholesky_status(hh),
                "output_mode_fval": scalar_or_na(mode, "fval"),
            }
        )

    if CHAIN.exists():
        chain = sio.loadmat(CHAIN)
        x2 = np.asarray(chain["x2"])
        logpo2 = np.asarray(chain["logpo2"])
        result.update(
            {
                "chain_x2_shape": list(x2.shape),
                "chain_x2_finite": finite_count(x2),
                "chain_logpo2_shape": list(logpo2.shape),
                "chain_logpo2_finite": finite_count(logpo2),
                "accepted_draws_this_chain": scalar_or_na(chain, "accepted_draws_this_chain"),
                "accepted_draws_this_file": scalar_or_na(chain, "accepted_draws_this_file"),
                "feval_this_chain": scalar_or_na(chain, "feval_this_chain"),
                "feval_this_file": scalar_or_na(chain, "feval_this_file"),
            }
        )

    stdout_text = STDOUT.read_text(encoding="utf-8", errors="replace") if STDOUT.exists() else ""
    stderr_text = STDERR.read_text(encoding="utf-8", errors="replace") if STDERR.exists() else ""
    result["stdout_has_acceptance_ratio_60_percent"] = (
        "Acceptance ratio: 60.0000%" in stdout_text
        or "Chain  1: 60%" in stdout_text
        or "Chain 1: 60%" in stdout_text
    )
    result["stdout_has_laplace_log_data_density"] = "Laplace approximation" in stdout_text
    result["stdout_has_modified_harmonic_mean_minus_inf"] = "Log data density is -Inf" in stdout_text
    result["stderr_has_singular_marginal_density_warning"] = "matrix singular to machine precision" in stderr_text
    result["non_claim"] = (
        "Tiny reduced-surface mechanics confirmation only; not posterior validity, "
        "convergence, full 52-parameter covariance repair, or final BGS model."
    )

    OUT_JSON.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    rows = ["field\tvalue"]
    for key, value in result.items():
        rows.append(f"{key}\t{value}")
    OUT_TSV.write_text("\n".join(rows) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

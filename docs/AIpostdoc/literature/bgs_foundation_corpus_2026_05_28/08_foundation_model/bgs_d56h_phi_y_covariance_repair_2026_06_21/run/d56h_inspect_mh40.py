#!/usr/bin/env python3
"""Inspect D56H tiny mechanics artifacts."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any

import numpy as np
import scipy.io as sio


PACKAGE = Path(__file__).resolve().parents[1]


def finite_count(array: np.ndarray) -> str:
    return f"{int(np.isfinite(array).sum())}/{int(array.size)}"


def scalar_or_na(data: dict[str, Any], key: str) -> str:
    if key not in data:
        return "N/A"
    value = np.asarray(data[key]).reshape(-1)
    if value.size == 0:
        return "N/A"
    try:
        return str(float(value[0]))
    except Exception:
        return "N/A"


def inspect_mode(path: Path) -> dict[str, Any]:
    result: dict[str, Any] = {"present": path.exists(), "path": str(path)}
    if not path.exists():
        return result
    data = sio.loadmat(path)
    if "xparam1" in data:
        xparam1 = np.asarray(data["xparam1"])
        result["xparam1_shape"] = list(xparam1.shape)
        result["xparam1_finite"] = finite_count(xparam1)
    if "hh" in data:
        hh = np.asarray(data["hh"])
        result["hh_shape"] = list(hh.shape)
        result["hh_finite"] = finite_count(hh)
        try:
            np.linalg.cholesky(hh)
            result["hh_cholesky"] = "pass"
        except Exception as exc:  # pragma: no cover - diagnostic script
            result["hh_cholesky"] = f"fail:{type(exc).__name__}"
    if "fval" in data:
        result["fval"] = scalar_or_na(data, "fval")
    return result


def inspect_chain(path: Path) -> dict[str, Any]:
    result: dict[str, Any] = {"present": path.exists(), "path": str(path)}
    if not path.exists():
        return result
    data = sio.loadmat(path)
    if "x2" in data:
        x2 = np.asarray(data["x2"])
        result["x2_shape"] = list(x2.shape)
        result["x2_finite"] = finite_count(x2)
    if "logpo2" in data:
        logpo2 = np.asarray(data["logpo2"])
        result["logpo2_shape"] = list(logpo2.shape)
        result["logpo2_finite"] = finite_count(logpo2)
    for key in ("accepted_draws_this_chain", "accepted_draws_this_file", "feval_this_chain", "feval_this_file"):
        result[key] = scalar_or_na(data, key)
    return result


def stdout_acceptance(stdout_text: str) -> str:
    match = re.search(r"Acceptance ratio:\s*([0-9.]+)%", stdout_text)
    if match:
        return match.group(1) + "%"
    match = re.search(r"Chain\s+1:\s*([0-9.]+)%", stdout_text)
    if match:
        return match.group(1) + "%"
    return "N/A"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--label", default="d56h_w48_freeze_phi_y_lev_mh40")
    args = parser.parse_args()

    local = PACKAGE / "local_inputs"
    output_dir = local / args.label / "Output"
    chain_dir = local / args.label / "metropolis"
    stdout_path = PACKAGE / "run/logs" / f"{args.label}_dynare_stdout.log"
    stderr_path = PACKAGE / "run/logs" / f"{args.label}_dynare_stderr.log"

    input_mode = local / "d56h_w48_freeze_phi_y_lev_m4cov/Output/d56h_w48_freeze_phi_y_lev_m4cov_mode.mat"
    emitted_mode = output_dir / f"{args.label}_mh_mode.mat"
    chain_file = chain_dir / f"{args.label}_mh1_blck1.mat"
    results_file = output_dir / f"{args.label}_results.mat"

    stdout_text = stdout_path.read_text(encoding="utf-8", errors="replace") if stdout_path.exists() else ""
    stderr_text = stderr_path.read_text(encoding="utf-8", errors="replace") if stderr_path.exists() else ""

    result: dict[str, Any] = {
        "label": args.label,
        "input_mode": inspect_mode(input_mode),
        "emitted_mh_mode": inspect_mode(emitted_mode),
        "chain": inspect_chain(chain_file),
        "results_present": results_file.exists(),
        "stdout_present": stdout_path.exists(),
        "stderr_present": stderr_path.exists(),
        "stdout_acceptance_ratio": stdout_acceptance(stdout_text),
        "stdout_has_laplace": "Laplace approximation" in stdout_text,
        "stdout_has_modified_harmonic_mean_minus_inf": "Log data density is -Inf" in stdout_text,
        "stderr_has_singular_warning": "singular" in stderr_text.lower(),
        "stderr_has_exception": "error:" in stderr_text.lower(),
        "passes_tiny_mechanics_gate": False,
        "non_claim": (
            "Tiny mechanics confirmation only; no posterior validity, convergence, "
            "parameter estimate, final BGS model, pydsge-Dynare equivalence, shock extraction, or counterfactual claim."
        ),
    }

    chain = result["chain"]
    result["passes_tiny_mechanics_gate"] = bool(
        chain.get("present")
        and chain.get("x2_finite", "0/1").split("/")[0] == chain.get("x2_finite", "0/1").split("/")[1]
        and chain.get("logpo2_finite", "0/1").split("/")[0] == chain.get("logpo2_finite", "0/1").split("/")[1]
    )

    out_json = PACKAGE / "run" / f"{args.label}_inspection.json"
    out_tsv = PACKAGE / "run" / f"{args.label}_inspection.tsv"
    out_json.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    rows = ["field\tvalue"]
    for key, value in result.items():
        rows.append(f"{key}\t{value}")
    out_tsv.write_text("\n".join(rows) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

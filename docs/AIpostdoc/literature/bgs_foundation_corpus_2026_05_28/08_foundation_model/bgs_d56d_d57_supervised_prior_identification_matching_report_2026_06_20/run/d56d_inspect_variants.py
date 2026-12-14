#!/usr/bin/env python3
"""Inspect D56D Dynare diagnostic variant artifacts and logs."""

from __future__ import annotations

import json
import re
from pathlib import Path

import numpy as np
import scipy.io as sio


PACKAGE = Path(__file__).resolve().parents[1]
LOCAL = PACKAGE / "local_inputs"
LOGS = PACKAGE / "run/logs"
OUT = PACKAGE / "run"

VARIANTS = ["freeze_rho_g", "freeze_lamb_cbl", "freeze_both"]


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else ""


def mat_names(values: np.ndarray) -> list[str]:
    names: list[str] = []
    for item in values[:, 0]:
        if isinstance(item, np.ndarray):
            names.append(str(item[0]))
        else:
            names.append(str(item))
    return names


def inspect_variant(variant: str) -> dict[str, object]:
    model_dir = LOCAL / f"d56d_{variant}"
    mode_path = model_dir / "Output" / f"d56d_{variant}_mode.mat"
    stdout_path = LOGS / f"d56d_{variant}_dynare_stdout.log"
    stderr_path = LOGS / f"d56d_{variant}_dynare_stderr.log"
    parser_stdout = LOGS / f"d56d_{variant}_parser_stdout.log"
    parser_stderr = LOGS / f"d56d_{variant}_parser_stderr.log"
    stdout = read(stdout_path)
    stderr = read(stderr_path)
    final_match = re.findall(r"Final value of minus the log posterior \(or likelihood\):\s*([0-9.eE+-]+)", stdout)
    result: dict[str, object] = {
        "variant": variant,
        "parser_stdout_present": parser_stdout.exists(),
        "parser_stderr_present": parser_stderr.exists(),
        "dynare_stdout_present": stdout_path.exists(),
        "dynare_stderr_present": stderr_path.exists(),
        "mode_file_present": mode_path.exists(),
        "stdout_estimation_successful": "Estimation successful." in stdout,
        "stdout_final_minus_logpost": final_match[-1] if final_match else "",
        "stderr_contains_terminated": "fatal: caught signal Terminated" in stderr,
        "stderr_singular_warning_count": stderr.count("matrix singular"),
    }
    if mode_path.exists():
        data = sio.loadmat(mode_path)
        xparam = data["xparam1"].reshape(-1)
        hh = data["hh"]
        names = mat_names(data["parameter_names"])
        result.update(
            {
                "mode_parameter_count": int(xparam.size),
                "xparam_finite": f"{int(np.isfinite(xparam).sum())}/{int(xparam.size)}",
                "hh_shape": f"{hh.shape[0]}x{hh.shape[1]}",
                "hh_finite": f"{int(np.isfinite(hh).sum())}/{int(hh.size)}",
                "hh_nonfinite_entries": int((~np.isfinite(hh)).sum()),
                "parameter_names": names,
            }
        )
        try:
            np.linalg.cholesky(hh)
            cholesky_status = "pass"
        except Exception as exc:
            cholesky_status = f"fail:{type(exc).__name__}"
        result["hh_cholesky_status"] = cholesky_status
    return result


def main() -> None:
    results = [inspect_variant(variant) for variant in VARIANTS]
    (OUT / "d56d_variant_inspection.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    header = [
        "variant",
        "mode_file_present",
        "stdout_estimation_successful",
        "stdout_final_minus_logpost",
        "stderr_contains_terminated",
        "stderr_singular_warning_count",
        "xparam_finite",
        "hh_finite",
        "hh_cholesky_status",
    ]
    lines = ["\t".join(header)]
    for row in results:
        lines.append("\t".join(str(row.get(col, "")) for col in header))
    (OUT / "d56d_variant_inspection.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

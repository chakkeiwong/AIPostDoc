#!/usr/bin/env python3
"""Inspect the D56E mode-save diagnostic mode file."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import scipy.io as sio


PACKAGE = Path(__file__).resolve().parents[1]
MODE = PACKAGE / "local_inputs/d56e_freeze_rho_g_mode_save/Output/d56e_freeze_rho_g_mode_save_mode.mat"
STDOUT = PACKAGE / "run/logs/d56e_mode_save_dynare_stdout.log"
STDERR = PACKAGE / "run/logs/d56e_mode_save_dynare_stderr.log"


def main() -> None:
    result: dict[str, object] = {
        "mode_file_present": MODE.exists(),
        "stdout_present": STDOUT.exists(),
        "stderr_present": STDERR.exists(),
    }
    if MODE.exists():
        data = sio.loadmat(MODE)
        keys = sorted(k for k in data if not k.startswith("__"))
        result["mode_keys"] = keys
        if "xparam1" in data:
            xparam = data["xparam1"].reshape(-1)
            result["xparam_finite"] = f"{int(np.isfinite(xparam).sum())}/{int(xparam.size)}"
            result["xparam_count"] = int(xparam.size)
        if "parameter_names" in data:
            result["parameter_names_shape"] = list(data["parameter_names"].shape)
        if "fval" in data:
            result["fval"] = float(np.asarray(data["fval"]).reshape(-1)[0])
        if "hh" in data:
            hh = data["hh"]
            result["hh_present"] = True
            result["hh_finite"] = f"{int(np.isfinite(hh).sum())}/{int(hh.size)}"
            try:
                np.linalg.cholesky(hh)
                result["hh_cholesky"] = "pass"
            except Exception as exc:
                result["hh_cholesky"] = f"fail:{type(exc).__name__}"
        else:
            result["hh_present"] = False
            result["hh_finite"] = "N/A"
            result["hh_cholesky"] = "N/A"
    (PACKAGE / "run/d56e_mode_file_inspection.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    lines = ["field\tvalue"]
    for key, value in result.items():
        lines.append(f"{key}\t{value}")
    (PACKAGE / "run/d56e_mode_file_inspection.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

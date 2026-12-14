#!/usr/bin/env python3
"""Project D56-C real mode/covariance onto D56E reduced diagnostic surface."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PACKAGE = Path(__file__).resolve().parents[1]
D56C_MODE = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
    / "08_foundation_model/bgs_d56c_dynare_mode_covariance_protocol_2026_06_20"
    / "local_inputs/d56c_mode/Output/d56c_mode_mode.mat"
)
OUT_DIR = PACKAGE / "local_inputs/d56e_freeze_both_projected_mode/Output"
OUT_MODE = OUT_DIR / "d56e_freeze_both_projected_mode_mode.mat"
EXCLUDE = {"rho_g", "lamb_cbl"}


def mat_names(values: np.ndarray) -> list[str]:
    names: list[str] = []
    for item in values[:, 0]:
        if isinstance(item, np.ndarray):
            names.append(str(item[0]))
        else:
            names.append(str(item))
    return names


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    data = sio.loadmat(D56C_MODE)
    names = mat_names(data["parameter_names"])
    keep = [idx for idx, name in enumerate(names) if name not in EXCLUDE]
    removed = [
        {"index": int(idx), "name": names[idx], "xparam1": float(data["xparam1"].reshape(-1)[idx])}
        for idx in range(len(names))
        if idx not in keep
    ]
    xparam1 = data["xparam1"].reshape(-1)[keep].reshape(-1, 1)
    hh = data["hh"][np.ix_(keep, keep)]
    parameter_names = np.array([[names[idx]] for idx in keep], dtype=object)
    fval = data["fval"]
    sio.savemat(OUT_MODE, {"xparam1": xparam1, "hh": hh, "parameter_names": parameter_names, "fval": fval})
    try:
        np.linalg.cholesky(hh)
        chol = "pass"
    except Exception as exc:
        chol = f"fail:{type(exc).__name__}"
    result = {
        "source_mode": str(D56C_MODE.relative_to(ROOT)),
        "projected_mode": str(OUT_MODE.relative_to(ROOT)),
        "source_parameter_count": len(names),
        "projected_parameter_count": len(keep),
        "removed": removed,
        "xparam1_finite": f"{int(np.isfinite(xparam1).sum())}/{int(xparam1.size)}",
        "hh_finite": f"{int(np.isfinite(hh).sum())}/{int(hh.size)}",
        "hh_cholesky": chol,
        "fval_inherited": float(np.asarray(fval).reshape(-1)[0]),
        "non_claim": "Projected reduced-surface diagnostic mode; not full posterior or final BGS model.",
    }
    (PACKAGE / "run/d56e_projected_mode_inspection.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    lines = ["field\tvalue"]
    for key, value in result.items():
        lines.append(f"{key}\t{value}")
    (PACKAGE / "run/d56e_projected_mode_inspection.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

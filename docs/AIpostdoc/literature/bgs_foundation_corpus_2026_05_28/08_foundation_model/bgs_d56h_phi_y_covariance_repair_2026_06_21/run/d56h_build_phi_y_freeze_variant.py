#!/usr/bin/env python3
"""Build D56H package-local phi_y-freeze covariance variant."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PACKAGE = Path(__file__).resolve().parents[1]
LOCAL = PACKAGE / "local_inputs"
D56G = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
    / "08_foundation_model/bgs_d56g_optimizer_geometry_triage_2026_06_20"
)
SRC_MOD = D56G / "local_inputs/d56g_w50_m4cov.mod"
SRC_DATA = D56G / "local_inputs/BGS_est_data_d56g.csv"
SRC_MODE = D56G / "local_inputs/d56g_w50_m4c0/Output/d56g_w50_m4c0_mode.mat"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def mat_names(raw: np.ndarray) -> list[str]:
    names: list[str] = []
    arr = np.asarray(raw)
    for item in arr[:, 0]:
        if isinstance(item, np.ndarray):
            names.append(str(item[0]))
        else:
            names.append(str(item))
    return names


def project_mode(src: Path, out: Path, drop_name: str) -> dict[str, object]:
    data = sio.loadmat(src)
    names = mat_names(data["parameter_names"])
    if drop_name not in names:
        raise ValueError(f"{drop_name} not found in source mode names: {names}")
    drop_idx = names.index(drop_name)
    xparam1 = np.asarray(data["xparam1"], dtype=float).reshape(-1, 1)
    projected_xparam1 = np.delete(xparam1, drop_idx, axis=0)
    projected_names = np.asarray([name for idx, name in enumerate(names) if idx != drop_idx], dtype=object).reshape(-1, 1)
    out.parent.mkdir(parents=True, exist_ok=True)
    sio.savemat(out, {"xparam1": projected_xparam1, "parameter_names": projected_names})
    return {
        "source_parameter_count": len(names),
        "projected_parameter_count": int(projected_xparam1.shape[0]),
        "dropped_parameter": drop_name,
        "dropped_index_zero_based": drop_idx,
        "dropped_value": float(xparam1[drop_idx, 0]),
        "projected_names": [str(name) for name in projected_names.reshape(-1)],
    }


def build_mod(out: Path, start_mode_name: str) -> None:
    text = SRC_MOD.read_text(encoding="utf-8")
    text = text.replace("d56g_w50_m4cov", "d56h_w49_freeze_phi_y_m4cov")
    text = text.replace("BGS_est_data_d56g.csv", "BGS_est_data_d56h.csv")
    text = text.replace(
        "phi_y = 0.125;",
        "phi_y = 0.001000000055106728; // D56H diagnostic freeze at D56G boundary/mode value",
        1,
    )
    text = text.replace(
        "mode_file='d56g_w50_m4c0/Output/d56g_w50_m4c0_mode'",
        f"mode_file='{start_mode_name}'",
    )
    text = text.replace(
        "// D56G covariance diagnostic: mode_compute=4 from saved reduced mode and cova_compute=1.\n"
        "// This may compute hh; finite/PD inspection is required before any mechanics or posterior claim.",
        "// D56H phi_y-freeze covariance diagnostic: removed phi_y from estimated_params after D56G localized a nonfinite Hessian row/column to phi_y at its lower bound.\n"
        "// Diagnostic only: not a production prior, posterior, final model, or pydsge-Dynare equivalence claim.",
    )
    target = "phi_y,0.125,0.001,0.5,NORMAL_PDF,0.125,0.05;"
    replacement = "// D56H diagnostic freeze: removed from estimated_params after D56G boundary Hessian failure: phi_y,0.125,0.001,0.5,NORMAL_PDF,0.125,0.05;"
    if target not in text:
        raise ValueError("Could not find active phi_y estimated_params row")
    text = text.replace(target, replacement, 1)
    out.write_text(text, encoding="utf-8")


def main() -> None:
    LOCAL.mkdir(parents=True, exist_ok=True)
    data_out = LOCAL / "BGS_est_data_d56h.csv"
    mod_out = LOCAL / "d56h_w49_freeze_phi_y_m4cov.mod"
    mode_out = LOCAL / "d56h_w49_freeze_phi_y_start_mode.mat"
    data_out.write_bytes(SRC_DATA.read_bytes())
    projection = project_mode(SRC_MODE, mode_out, "phi_y")
    build_mod(mod_out, "d56h_w49_freeze_phi_y_start_mode")
    row = {
        "variant_id": "d56h_w49_freeze_phi_y_m4cov",
        "mod": str(mod_out.relative_to(ROOT)),
        "data": str(data_out.relative_to(ROOT)),
        "start_mode": str(mode_out.relative_to(ROOT)),
        "source_mod": str(SRC_MOD.relative_to(ROOT)),
        "source_mode": str(SRC_MODE.relative_to(ROOT)),
        "source_mod_sha256": sha256(SRC_MOD),
        "source_data_sha256": sha256(SRC_DATA),
        "source_mode_sha256": sha256(SRC_MODE),
        "variant_sha256": sha256(mod_out),
        "data_sha256": sha256(data_out),
        "start_mode_sha256": sha256(mode_out),
        "projection": projection,
        "frozen_parameter_assignment": "phi_y = 0.001000000055106728",
        "role": "reduced dynamic phi_y-freeze covariance localization diagnostic",
        "non_claim": "Diagnostic only; no production prior, posterior, convergence, equivalence, or final BGS model claim.",
    }
    (PACKAGE / "run/d56h_variant_manifest.json").write_text(json.dumps([row], indent=2) + "\n", encoding="utf-8")
    header = ["variant_id", "mod", "data", "start_mode", "variant_sha256", "role", "non_claim"]
    (PACKAGE / "run/d56h_variant_manifest.tsv").write_text(
        "\t".join(header) + "\n" + "\t".join(str(row[key]) for key in header) + "\n",
        encoding="utf-8",
    )
    (PACKAGE / "progress_ledger.md").write_text(
        (PACKAGE / "progress_ledger.md").read_text(encoding="utf-8")
        + "| 2026-06-21 build | Built package-local phi_y-freeze variant and projected 49-parameter start mode. | `run/d56h_variant_manifest.*` | completed |\n",
        encoding="utf-8",
    )
    print(json.dumps(row, indent=2))


if __name__ == "__main__":
    main()

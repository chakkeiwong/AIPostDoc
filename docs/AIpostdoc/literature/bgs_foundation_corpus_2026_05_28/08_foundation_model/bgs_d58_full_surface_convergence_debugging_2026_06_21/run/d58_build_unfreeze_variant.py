#!/usr/bin/env python3
"""Build D58 staged-unfreeze Dynare variants from the D56H W48 base."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import Any

import numpy as np
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PACKAGE = Path(__file__).resolve().parents[1]
LOCAL = PACKAGE / "local_inputs"
D56H_PACKAGE = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
    / "08_foundation_model/bgs_d56h_phi_y_covariance_repair_2026_06_21"
)
D56H_MODE = D56H_PACKAGE / "local_inputs/d56h_w48_freeze_phi_y_lev_m4cov/Output/d56h_w48_freeze_phi_y_lev_m4cov_mode.mat"


RESTORE_ROWS = {
    "phi_y": "phi_y,0.125,0.001,0.5,NORMAL_PDF,0.125,0.05;",
    "LEV": "LEV,3.0,0.5,10,NORMAL_PDF,3.0,1.;",
    "rho_g": "rho_g,0.5,0.01,0.999,BETA_PDF,0.5,0.20;",
    "lamb_cbl": "lamb_cbl,3.0,0.1,20,GAMMA_PDF,3.0,3.0;",
    "theta": "theta,0.95,0.001,0.999,BETA_PDF,0.95,0.05;",
    "pac": "pac,2.0,0.1,20,GAMMA_PDF,2.0,4.0;",
}


INSERT_AFTER = {
    "phi_y": "phi_pi",
    "LEV": "kap_tau",
    "rho_g": "rho_r",
    "lamb_cbl": "LEV",
    "theta": "kap_tau",
    "pac": "kap_tau",
}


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


def load_mode(path: Path) -> tuple[list[str], np.ndarray]:
    data = sio.loadmat(path)
    return mat_names(data["parameter_names"]), np.asarray(data["xparam1"], dtype=float).reshape(-1)


def restore_estimated_row(text: str, name: str, row: str) -> str:
    marker = f"removed from estimated_params"
    lines = text.splitlines()
    for idx, line in enumerate(lines):
        if marker in line and f"{name}," in line:
            lines[idx] = row
            return "\n".join(lines) + "\n"

    after = INSERT_AFTER[name]
    for idx, line in enumerate(lines):
        if line.strip().startswith(f"{after},") or line.strip().startswith(f"stderr {after},"):
            lines.insert(idx + 1, row)
            return "\n".join(lines) + "\n"
    raise ValueError(f"could not place restored row for {name}")


def active_order_from_mod(text: str) -> list[str]:
    in_block = False
    names: list[str] = []
    for raw in text.splitlines():
        line = raw.strip()
        if line == "estimated_params;":
            in_block = True
            continue
        if in_block and line == "end;":
            return names
        if not in_block or not line or line.startswith("//"):
            continue
        line = line.rstrip(";")
        first = line.split(",", 1)[0].strip()
        if first.startswith("stderr "):
            names.append(first.split(None, 1)[1].strip())
        elif "," in line:
            names.append(first)
    raise ValueError("estimated_params block did not end")


def set_assignment(text: str, name: str, value: float, label: str) -> str:
    marker = f"{name} = "
    start = text.find(marker)
    if start == -1:
        raise ValueError(f"assignment not found for {name}")
    end = text.find(";", start)
    if end == -1:
        raise ValueError(f"assignment terminator not found for {name}")
    return text[:start] + f"{name} = {value:.16g}; // D58 active unfreeze start: {label}" + text[end + 1 :]


def build_start_mode(
    source_names: list[str],
    source_xparam: np.ndarray,
    active_order: list[str],
    restored_values: dict[str, float],
    out: Path,
) -> dict[str, Any]:
    source = dict(zip(source_names, source_xparam))
    values: list[float] = []
    missing: list[str] = []
    for name in active_order:
        if name in source:
            values.append(float(source[name]))
        elif name in restored_values:
            values.append(float(restored_values[name]))
        else:
            missing.append(name)
    if missing:
        raise ValueError(f"missing start values for {missing}")
    out.parent.mkdir(parents=True, exist_ok=True)
    sio.savemat(
        out,
        {
            "xparam1": np.asarray(values, dtype=float).reshape(-1, 1),
            "parameter_names": np.asarray(active_order, dtype=object).reshape(-1, 1),
        },
    )
    return {
        "parameter_count": len(active_order),
        "restored_values": restored_values,
        "active_order": active_order,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--restore", nargs="+", required=True)
    parser.add_argument("--values", nargs="+", type=float, required=True)
    parser.add_argument("--value-label", required=True)
    parser.add_argument("--variant-id", required=True)
    parser.add_argument("--mode-compute", default="4")
    parser.add_argument("--cova-compute", default="1")
    args = parser.parse_args()

    if len(args.restore) != len(args.values):
        raise SystemExit("--restore and --values must have same length")
    for name in args.restore:
        if name not in RESTORE_ROWS:
            raise SystemExit(f"unknown restore name: {name}")

    base_mod = LOCAL / "d58_base_w48.mod"
    variant_mod = LOCAL / f"{args.variant_id}.mod"
    start_mode = LOCAL / f"{args.variant_id}_start_mode.mat"
    text = base_mod.read_text(encoding="utf-8")
    text = text.replace("d56h_w48_freeze_phi_y_lev_m4cov", args.variant_id)
    text = text.replace("BGS_est_data_d56h.csv", "BGS_est_data_d58.csv")

    restored_values = dict(zip(args.restore, args.values))
    for name in args.restore:
        text = restore_estimated_row(text, name, RESTORE_ROWS[name])
        text = set_assignment(text, name, restored_values[name], args.value_label)

    new_est = (
        f"estimation(mode_file='{args.variant_id}_start_mode', "
        "datafile='BGS_est_data_d58.csv', first_obs=1, nobs=187, "
        f"mode_compute={args.mode_compute}, mh_replic=0, mh_nblocks=1, mh_drop=0, "
        f"mh_jscale=0.05, cova_compute={args.cova_compute}, lik_init=2, prefilter=0, "
        "sub_draws=0, nodisplay, nograph, nodiagnostic);"
    )
    text, replacements = re.subn(r"estimation\(.*?\);", new_est, text, count=1, flags=re.S)
    if replacements != 1:
        raise SystemExit(f"expected exactly one estimation line, found {replacements}")
    variant_mod.write_text(text, encoding="utf-8")

    source_names, source_xparam = load_mode(D56H_MODE)
    active_order = active_order_from_mod(text)
    mode_manifest = build_start_mode(source_names, source_xparam, active_order, restored_values, start_mode)

    manifest = {
        "variant_id": args.variant_id,
        "restore": args.restore,
        "restored_values": restored_values,
        "value_label": args.value_label,
        "mod": str(variant_mod.relative_to(ROOT)),
        "start_mode": str(start_mode.relative_to(ROOT)),
        "data": str((LOCAL / "BGS_est_data_d58.csv").relative_to(ROOT)),
        "base_mode": str(D56H_MODE.relative_to(ROOT)),
        "mode_manifest": mode_manifest,
        "base_mod_sha256": sha256(base_mod),
        "variant_sha256": sha256(variant_mod),
        "start_mode_sha256": sha256(start_mode),
        "non_claim": "Staged unfreeze diagnostic only; no posterior/convergence/final BGS claim.",
    }
    (OUT := PACKAGE / "run").mkdir(exist_ok=True)
    (OUT / f"{args.variant_id}_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    rows = ["field\tvalue"] + [f"{key}\t{value}" for key, value in manifest.items()]
    (OUT / f"{args.variant_id}_manifest.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")

    progress = PACKAGE / "progress_ledger.md"
    progress.write_text(
        progress.read_text(encoding="utf-8")
        + f"| 2026-06-21 build | Built staged-unfreeze variant `{args.variant_id}` restoring `{','.join(args.restore)}` from D56H W48 base. | `run/{args.variant_id}_manifest.*` | completed |\n",
        encoding="utf-8",
    )
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()

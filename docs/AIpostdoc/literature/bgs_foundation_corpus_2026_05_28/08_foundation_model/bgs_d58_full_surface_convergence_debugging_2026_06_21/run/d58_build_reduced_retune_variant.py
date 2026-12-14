#!/usr/bin/env python3
"""Build a D58 reduced-surface retune variant from one-by-one diagnostics."""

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


DEFAULT_FIXED_VALUES = {
    "phi_y": 0.0010011977950567376,
    "LEV": 3.6033855053320085,
    "rho_g": 0.8775287996184566,
    "lamb_cbl": 0.10000000471505609,
    "theta": 0.9457165063009714,
    "pac": 0.1000000597180711,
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


def set_assignment(text: str, name: str, value: float) -> str:
    marker = f"{name} = "
    start = text.find(marker)
    if start == -1:
        raise ValueError(f"assignment not found for {name}")
    end = text.find(";", start)
    if end == -1:
        raise ValueError(f"assignment terminator not found for {name}")
    old = text[start : end + 1]
    new = f"{name} = {value:.16g}; // D58 reduced-retune fixed from one-by-one diagnostic"
    return text[:start] + new + text[end + 1 :], old, new


def build_start_mode(source_names: list[str], source_xparam: np.ndarray, active_order: list[str], out: Path) -> None:
    source = dict(zip(source_names, source_xparam))
    missing = [name for name in active_order if name not in source]
    if missing:
        raise ValueError(f"missing active start values for {missing}")
    values = [float(source[name]) for name in active_order]
    sio.savemat(
        out,
        {
            "xparam1": np.asarray(values, dtype=float).reshape(-1, 1),
            "parameter_names": np.asarray(active_order, dtype=object).reshape(-1, 1),
        },
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--variant-id", default="d58_w48_reduced_retune_implied_fixed_m4cov")
    parser.add_argument(
        "--only",
        nargs="*",
        default=None,
        help="Only apply these fixed-value updates; default applies all six.",
    )
    parser.add_argument("--mode-compute", default="4")
    parser.add_argument("--cova-compute", default="1")
    args = parser.parse_args()
    if args.only is not None:
        unknown = sorted(set(args.only) - set(DEFAULT_FIXED_VALUES))
        if unknown:
            raise SystemExit(f"unknown --only names: {unknown}")

    base_mod = LOCAL / "d58_base_w48.mod"
    variant_mod = LOCAL / f"{args.variant_id}.mod"
    start_mode = LOCAL / f"{args.variant_id}_start_mode.mat"
    text = base_mod.read_text(encoding="utf-8")
    text = text.replace("d56h_w48_freeze_phi_y_lev_m4cov", args.variant_id)
    text = text.replace("BGS_est_data_d56h.csv", "BGS_est_data_d58.csv")

    assignment_changes: dict[str, Any] = {}
    selected_fixed_values = {
        name: value
        for name, value in DEFAULT_FIXED_VALUES.items()
        if args.only is None or name in set(args.only)
    }
    for name, value in selected_fixed_values.items():
        text, old, new = set_assignment(text, name, value)
        assignment_changes[name] = {"old": old, "new": new, "value": value}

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
    build_start_mode(source_names, source_xparam, active_order, start_mode)

    manifest = {
        "variant_id": args.variant_id,
        "active_parameter_count": len(active_order),
        "fixed_values": selected_fixed_values,
        "fixed_value_selection": "all" if args.only is None else args.only,
        "assignment_changes": assignment_changes,
        "mod": str(variant_mod.relative_to(ROOT)),
        "start_mode": str(start_mode.relative_to(ROOT)),
        "data": str((LOCAL / "BGS_est_data_d58.csv").relative_to(ROOT)),
        "base_mode": str(D56H_MODE.relative_to(ROOT)),
        "active_order": active_order,
        "base_mod_sha256": sha256(base_mod),
        "variant_sha256": sha256(variant_mod),
        "start_mode_sha256": sha256(start_mode),
        "non_claim": "Reduced-retune diagnostic only; no full 54-parameter equivalence/posterior/final BGS claim.",
    }
    (PACKAGE / "run" / f"{args.variant_id}_manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n",
        encoding="utf-8",
    )
    rows = ["field\tvalue"] + [f"{key}\t{value}" for key, value in manifest.items()]
    (PACKAGE / "run" / f"{args.variant_id}_manifest.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")

    progress = PACKAGE / "progress_ledger.md"
    progress.write_text(
        progress.read_text(encoding="utf-8")
        + f"| 2026-06-21 build | Built reduced-boundary retune variant `{args.variant_id}` from one-by-one fixed values. | `run/{args.variant_id}_manifest.*` | completed |\n",
        encoding="utf-8",
    )
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()

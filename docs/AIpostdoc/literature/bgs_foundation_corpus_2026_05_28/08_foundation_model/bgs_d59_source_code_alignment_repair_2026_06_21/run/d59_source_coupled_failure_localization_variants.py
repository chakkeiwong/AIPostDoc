#!/usr/bin/env python3
"""Build D59 source-coupled failure-localization variants."""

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
RUN = PACKAGE / "run"

BASE_MOD = LOCAL / "d59_base_sourcepac_d58m.mod"
BASE_MODE = LOCAL / "d59_base_sourcepac_d58m_start_mode.mat"

SOURCE_VALUES = {
    "mean_term_spread": 0.1975,
    "mean_spread": 0.5739,
    "rho_gz": 0.01,
}

VARIANTS = {
    "d59d_gzonly47_m4cov": ["rho_gz"],
    "d59d_spronly46_m4cov": ["mean_term_spread", "mean_spread"],
    "d59d_termonly47_m4cov": ["mean_term_spread"],
    "d59d_gzonly_term47_m4cov": ["rho_gz", "mean_term_spread"],
    "d59d_spreadonly47_m4cov": ["mean_spread"],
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


def replace_one(text: str, pattern: str, repl: str, *, flags: int = 0) -> str:
    text, count = re.subn(pattern, repl, text, count=1, flags=flags)
    if count != 1:
        raise RuntimeError(f"expected one replacement for pattern {pattern!r}, got {count}")
    return text


def set_assignment(text: str, name: str, value: float, comment: str) -> str:
    return replace_one(
        text,
        rf"{name}[ \t]*=[ \t]*[-+0-9.eE]+;[ \t]*(?://[^\n]*)?",
        f"{name} = {value:.16g}; // {comment}",
    )


def freeze_estimated_row(text: str, name: str, comment: str) -> str:
    lines = text.splitlines()
    for idx, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith(f"{name},"):
            lines[idx] = f"// {comment}: removed from estimated_params: {stripped}"
            return "\n".join(lines) + "\n"
    raise RuntimeError(f"estimated_params row not found for {name}")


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
    raise RuntimeError("estimated_params block did not end")


def write_start_mode(active_order: list[str], out: Path) -> dict[str, Any]:
    base_names, base_xparam = load_mode(BASE_MODE)
    base = dict(zip(base_names, base_xparam))
    values: list[float] = []
    missing: list[str] = []
    for name in active_order:
        if name in base:
            values.append(float(base[name]))
        else:
            missing.append(name)
    if missing:
        raise RuntimeError(f"missing start values for {missing}")
    sio.savemat(
        out,
        {
            "xparam1": np.asarray(values, dtype=float).reshape(-1, 1),
            "parameter_names": np.asarray(active_order, dtype=object).reshape(-1, 1),
        },
    )
    return {"parameter_count": len(active_order), "active_order": active_order}


def build_variant(variant_id: str, fixed_names: list[str]) -> dict[str, Any]:
    text = BASE_MOD.read_text(encoding="utf-8")
    text = text.replace("d58m_w48_pac_source1_m4cov", variant_id)
    text = text.replace("BGS_est_data_d58.csv", "BGS_est_data_d59.csv")
    for name in fixed_names:
        text = set_assignment(text, name, SOURCE_VALUES[name], "D59 Node 006 isolated source-fixed value")
        text = freeze_estimated_row(text, name, "D59 Node 006 isolated source-fixed row")
    text = replace_one(
        text,
        r"estimation\(.*?\);",
        (
            f"estimation(mode_file='{variant_id}_start_mode', datafile='BGS_est_data_d59.csv', "
            "first_obs=1, nobs=187, mode_compute=4, mh_replic=0, mh_nblocks=1, mh_drop=0, "
            "mh_jscale=0.05, cova_compute=1, lik_init=2, prefilter=0, sub_draws=0, "
            "nodisplay, nograph, nodiagnostic);"
        ),
        flags=re.S,
    )
    variant_mod = LOCAL / f"{variant_id}.mod"
    start_mode = LOCAL / f"{variant_id}_start_mode.mat"
    variant_mod.write_text(text, encoding="utf-8")
    mode_manifest = write_start_mode(active_order_from_mod(text), start_mode)
    manifest = {
        "variant_id": variant_id,
        "node_card": "node_cards/d59_node_006_source_coupled_failure_localization.md",
        "baseline": "d59_base_sourcepac_d58m",
        "fixed_names": fixed_names,
        "fixed_values": {name: SOURCE_VALUES[name] for name in fixed_names},
        "mod": str(variant_mod.relative_to(ROOT)),
        "start_mode": str(start_mode.relative_to(ROOT)),
        "data": str((LOCAL / "BGS_est_data_d59.csv").relative_to(ROOT)),
        "mode_manifest": mode_manifest,
        "base_mod_sha256": sha256(BASE_MOD),
        "variant_mod_sha256": sha256(variant_mod),
        "start_mode_sha256": sha256(start_mode),
        "non_claim": "D59 source-coupled failure-localization diagnostic only; no posterior/convergence/final BGS claim.",
    }
    (RUN / f"{variant_id}_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    rows = ["field\tvalue"] + [f"{key}\t{value}" for key, value in manifest.items()]
    (RUN / f"{variant_id}_manifest.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
    return manifest


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--all", action="store_true")
    args = parser.parse_args()
    if not args.all:
        raise SystemExit("Use --all to build the reviewed D59 Node 006 variant set.")
    RUN.mkdir(parents=True, exist_ok=True)
    manifests = [build_variant(variant_id, fixed_names) for variant_id, fixed_names in VARIANTS.items()]
    summary = {
        "node": "D59 Node 006",
        "variants": [item["variant_id"] for item in manifests],
        "non_claim": "Build only; runtime diagnostics decide finite/PD or blocker status.",
    }
    (RUN / "d59d_source_coupled_failure_localization_variant_set.json").write_text(
        json.dumps(summary, indent=2) + "\n",
        encoding="utf-8",
    )
    progress = PACKAGE / "progress_ledger.md"
    progress.write_text(
        progress.read_text(encoding="utf-8")
        + "| 2026-06-21 build | Built D59 Node 006 source-coupled failure-localization variants. | `run/d59d_*_manifest.*` | completed |\n",
        encoding="utf-8",
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

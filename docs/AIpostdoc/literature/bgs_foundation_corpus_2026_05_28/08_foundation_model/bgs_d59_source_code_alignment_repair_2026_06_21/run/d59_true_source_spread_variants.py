#!/usr/bin/env python3
"""Build D59 source-spread true-freeze variants for LEV and rho_g."""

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

RESTORE_ROWS = {
    "LEV": "LEV,3.0,0.5,10,NORMAL_PDF,3.0,1.;",
    "rho_g": "rho_g,0.5,0.01,0.999,BETA_PDF,0.5,0.20;",
}

SOURCE_FIXES = {
    "mean_term_spread": 0.1975,
    "mean_spread": 0.5739,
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


def freeze_estimated_row(text: str, name: str) -> str:
    lines = text.splitlines()
    for idx, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith(f"{name},"):
            lines[idx] = f"// D59 true source-spread freeze: removed from estimated_params: {stripped}"
            return "\n".join(lines) + "\n"
    raise RuntimeError(f"estimated_params row not found for {name}")


def restore_estimated_row(text: str, name: str) -> str:
    row = RESTORE_ROWS[name]
    lines = text.splitlines()
    for idx, line in enumerate(lines):
        if "removed from estimated_params" in line and f"{name}," in line:
            lines[idx] = row
            return "\n".join(lines) + "\n"
    raise RuntimeError(f"removed estimated_params comment not found for {name}")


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


def write_start_mode(
    active_order: list[str],
    restored_values: dict[str, float],
    out: Path,
) -> dict[str, Any]:
    base_names, base_xparam = load_mode(BASE_MODE)
    base = dict(zip(base_names, base_xparam))
    values: list[float] = []
    missing: list[str] = []
    for name in active_order:
        if name in restored_values:
            values.append(float(restored_values[name]))
        elif name in base:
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
    return {
        "parameter_count": len(active_order),
        "active_order": active_order,
        "restored_values": restored_values,
        "removed_estimated_params": sorted(SOURCE_FIXES),
    }


def build_variant(variant_id: str, restore_name: str, restore_start: float, start_label: str) -> dict[str, Any]:
    text = BASE_MOD.read_text(encoding="utf-8")
    text = text.replace("d58m_w48_pac_source1_m4cov", variant_id)
    text = text.replace("BGS_est_data_d58.csv", "BGS_est_data_d59.csv")

    for name, value in SOURCE_FIXES.items():
        text = set_assignment(text, name, value, "D59 true source-spread freeze from YAML calibration")
        text = freeze_estimated_row(text, name)

    text = restore_estimated_row(text, restore_name)
    text = set_assignment(
        text,
        restore_name,
        restore_start,
        f"D59 Node 001 restored active start: {start_label}",
    )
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
    mode_manifest = write_start_mode(
        active_order_from_mod(text),
        {restore_name: restore_start},
        start_mode,
    )
    manifest = {
        "variant_id": variant_id,
        "node_card": "node_cards/d59_node_001_true_source_spread_freeze_for_lev_rhog.md",
        "baseline": "d59_base_sourcepac_d58m",
        "source_fix": SOURCE_FIXES,
        "restore_name": restore_name,
        "restore_start": restore_start,
        "restore_start_label": start_label,
        "mod": str(variant_mod.relative_to(ROOT)),
        "start_mode": str(start_mode.relative_to(ROOT)),
        "data": str((LOCAL / "BGS_est_data_d59.csv").relative_to(ROOT)),
        "mode_manifest": mode_manifest,
        "base_mod_sha256": sha256(BASE_MOD),
        "variant_mod_sha256": sha256(variant_mod),
        "start_mode_sha256": sha256(start_mode),
        "non_claim": "D59 source-spread true-freeze diagnostic only; no posterior/convergence/final BGS claim.",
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
        raise SystemExit("Use --all to build the reviewed D59 Node 001 variant set.")
    RUN.mkdir(parents=True, exist_ok=True)
    specs = [
        ("d59a_lev_spr2_m4cov", "LEV", 2.0, "YAML source calibration LEV=2.00"),
        ("d59a_lev_spr3_m4cov", "LEV", 3.0, "Dynare/pydsge prior mean LEV=3.0"),
        ("d59a_rhog_spr08_m4cov", "rho_g", 0.8, "YAML source calibration rho_g=0.8"),
        ("d59a_rhog_spr05_m4cov", "rho_g", 0.5, "Dynare/pydsge prior mean rho_g=0.5"),
    ]
    manifests = [build_variant(*spec) for spec in specs]
    summary = {
        "node": "D59 Node 001",
        "variants": [item["variant_id"] for item in manifests],
        "non_claim": "Build only; runtime diagnostics decide finite/PD or blocker status.",
    }
    (RUN / "d59a_true_source_spread_variant_set.json").write_text(
        json.dumps(summary, indent=2) + "\n",
        encoding="utf-8",
    )
    progress = PACKAGE / "progress_ledger.md"
    progress.write_text(
        progress.read_text(encoding="utf-8")
        + "| 2026-06-21 build | Built D59 Node 001 true source-spread freeze variants for `LEV` and `rho_g`. | `run/d59a_*_manifest.*` | completed |\n",
        encoding="utf-8",
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Build D59 one-at-a-time six-blocker retests from the D59F finite base."""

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

BASE_MOD = LOCAL / "d59f_spreadgz_termsrc46_m4cov.mod"
BASE_MODE = LOCAL / "d59f_spreadgz_termsrc46_m4cov" / "Output" / "d59f_spreadgz_termsrc46_m4cov_mode.mat"

RESTORE_ROWS = {
    "phi_y": "phi_y,0.125,0.001,0.5,NORMAL_PDF,0.125,0.05;",
    "LEV": "LEV,2.0,0.5,10,NORMAL_PDF,3.0,1.;",
    "rho_g": "rho_g,0.8,0.01,0.999,BETA_PDF,0.5,0.20;",
    "theta": "theta,0.95,0.001,0.999,BETA_PDF,0.95,0.05;",
    "lamb_cbl": "lamb_cbl,2.0,0.1,20,GAMMA_PDF,3.0,3.0;",
    "pac": "pac,1.0,0.1,20,GAMMA_PDF,2.0,4.0;",
}

VARIANTS = {
    "d59g_phiy_from_f46_m4cov": "phi_y",
    "d59g_lev_from_f46_m4cov": "LEV",
    "d59g_rhog_from_f46_m4cov": "rho_g",
    "d59g_theta_from_f46_m4cov": "theta",
    "d59g_lcbl_from_f46_m4cov": "lamb_cbl",
    "d59g_pac_from_f46_m4cov": "pac",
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


def restore_or_insert_estimated_row(text: str, name: str, row: str) -> str:
    lines = text.splitlines()
    for idx, line in enumerate(lines):
        if "removed from estimated_params" in line and f"{name}," in line:
            lines[idx] = row
            return "\n".join(lines) + "\n"
    for idx, line in enumerate(lines):
        if name == "theta" and "quarantined: theta prior" in line:
            lines[idx] = f"// D59 Node 009 restores active theta after D56 quarantine for D59F-base retest.\n{row}"
            return "\n".join(lines) + "\n"
        if name == "pac" and "quarantined: pac prior" in line:
            lines[idx] = f"// D59 Node 009 restores active pac after D56 quarantine for D59F-base retest.\n{row}"
            return "\n".join(lines) + "\n"
    raise RuntimeError(f"could not restore or insert estimated_params row for {name}")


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


def write_start(active_order: list[str], restored_name: str, restored_start: float, out: Path) -> dict[str, Any]:
    base_names, base_values = load_mode(BASE_MODE)
    base = dict(zip(base_names, base_values))
    values: list[float] = []
    missing: list[str] = []
    for name in active_order:
        if name == restored_name:
            values.append(float(restored_start))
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
        "restored_start": {restored_name: restored_start},
        "base_mode": str(BASE_MODE.relative_to(ROOT)),
    }


def set_estimation(text: str, variant_id: str) -> str:
    return replace_one(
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


def build_variant(variant_id: str, restored_name: str) -> dict[str, Any]:
    row = RESTORE_ROWS[restored_name]
    source_start = float(row.split(",", 2)[1])
    text = BASE_MOD.read_text(encoding="utf-8")
    text = text.replace("d59f_spreadgz_termsrc46_m4cov", variant_id)
    text = restore_or_insert_estimated_row(text, restored_name, row)
    text = set_assignment(text, restored_name, source_start, "D59 Node 009 active source-backed start")
    text = set_estimation(text, variant_id)
    variant_mod = LOCAL / f"{variant_id}.mod"
    start_mode = LOCAL / f"{variant_id}_start_mode.mat"
    variant_mod.write_text(text, encoding="utf-8")
    mode_manifest = write_start(active_order_from_mod(text), restored_name, source_start, start_mode)
    manifest = {
        "variant_id": variant_id,
        "node_card": "node_cards/d59_node_009_six_blocker_retests_from_d59f_base.md",
        "base_variant": "d59f_spreadgz_termsrc46_m4cov",
        "restored_active_row": restored_name,
        "restored_row": row,
        "mod": str(variant_mod.relative_to(ROOT)),
        "start_mode": str(start_mode.relative_to(ROOT)),
        "mode_manifest": mode_manifest,
        "base_mod_sha256": sha256(BASE_MOD),
        "variant_mod_sha256": sha256(variant_mod),
        "base_mode_sha256": sha256(BASE_MODE),
        "variant_start_sha256": sha256(start_mode),
        "non_claim": "D59 one-at-a-time six-blocker retest diagnostic only; no posterior/convergence/final BGS claim.",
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
        raise SystemExit("Use --all to build the reviewed D59 Node 009 variant set.")
    RUN.mkdir(parents=True, exist_ok=True)
    manifests = [build_variant(variant_id, name) for variant_id, name in VARIANTS.items()]
    summary = {
        "node": "D59 Node 009",
        "variants": [item["variant_id"] for item in manifests],
        "non_claim": "Build only; runtime diagnostics decide finite/PD or blocker status.",
    }
    (RUN / "d59g_six_blocker_retests_from_fbase_variant_set.json").write_text(
        json.dumps(summary, indent=2) + "\n",
        encoding="utf-8",
    )
    progress = PACKAGE / "progress_ledger.md"
    progress.write_text(
        progress.read_text(encoding="utf-8")
        + "| 2026-06-21 build | Built D59 Node 009 one-at-a-time six-blocker retests from D59F finite base. | `run/d59g_*_manifest.*` | completed |\n",
        encoding="utf-8",
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

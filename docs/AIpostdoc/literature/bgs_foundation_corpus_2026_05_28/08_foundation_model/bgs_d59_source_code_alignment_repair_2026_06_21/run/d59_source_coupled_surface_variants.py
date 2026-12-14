#!/usr/bin/env python3
"""Build D59 corrected source-coupled surface variants."""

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

SOURCE_COUPLED_FIXES = {
    "mean_term_spread": 0.1975,
    "mean_spread": 0.5739,
    "rho_gz": 0.01,
}

SOURCE_SIX_FIXES = {
    "phi_y": 0.125,
    "LEV": 2.0,
    "rho_g": 0.8,
    "theta": 0.95,
    "lamb_cbl": 2.0,
    "pac": 1.0,
}

RESTORE_ROWS = {
    "phi_y": "phi_y,0.125,0.001,0.5,NORMAL_PDF,0.125,0.05;",
    "LEV": "LEV,2.0,0.5,10,NORMAL_PDF,3.0,1.;",
    "theta": "theta,0.95,0.001,0.999,BETA_PDF,0.95,0.05;",
    "lamb_cbl": "lamb_cbl,2.0,0.1,20,GAMMA_PDF,3.0,3.0;",
    "pac": "pac,1.0,0.1,20,GAMMA_PDF,2.0,4.0;",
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


def restore_or_insert_estimated_row(text: str, name: str, row: str) -> str:
    lines = text.splitlines()
    for idx, line in enumerate(lines):
        if "removed from estimated_params" in line and f"{name}," in line:
            lines[idx] = row
            return "\n".join(lines) + "\n"
    for idx, line in enumerate(lines):
        if name == "theta" and "quarantined: theta prior" in line:
            lines[idx] = f"// D59 Node 005 restores active theta after D56 quarantine for source-coupled diagnostic.\n{row}"
            return "\n".join(lines) + "\n"
        if name == "pac" and "quarantined: pac prior" in line:
            lines[idx] = f"// D59 Node 005 restores active pac after D56 quarantine for source-coupled diagnostic.\n{row}"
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


def write_start_mode(active_order: list[str], restored_values: dict[str, float], out: Path) -> dict[str, Any]:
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
        "removed_estimated_params": sorted(SOURCE_COUPLED_FIXES),
    }


def base_text(variant_id: str) -> str:
    text = BASE_MOD.read_text(encoding="utf-8")
    text = text.replace("d58m_w48_pac_source1_m4cov", variant_id)
    text = text.replace("BGS_est_data_d58.csv", "BGS_est_data_d59.csv")
    return text


def apply_source_coupled_fixes(text: str) -> str:
    for name, value in SOURCE_COUPLED_FIXES.items():
        text = set_assignment(text, name, value, "D59 Node 005 corrected source-coupled fixed value")
        text = freeze_estimated_row(text, name, "D59 Node 005 corrected source-coupled freeze")
    return text


def set_estimation_command(text: str, variant_id: str) -> str:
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


def write_variant(
    variant_id: str,
    text: str,
    purpose: str,
    restored_values: dict[str, float] | None = None,
    active_restored: str | None = None,
) -> dict[str, Any]:
    text = set_estimation_command(text, variant_id)
    variant_mod = LOCAL / f"{variant_id}.mod"
    start_mode = LOCAL / f"{variant_id}_start_mode.mat"
    variant_mod.write_text(text, encoding="utf-8")
    mode_manifest = write_start_mode(active_order_from_mod(text), restored_values or {}, start_mode)
    manifest = {
        "variant_id": variant_id,
        "node_card": "node_cards/d59_node_005_corrected_source_coupled_surface.md",
        "baseline": "d59_base_sourcepac_d58m",
        "purpose": purpose,
        "source_coupled_fixes": SOURCE_COUPLED_FIXES,
        "source_six_fixes": SOURCE_SIX_FIXES if "srcfix" in variant_id else {},
        "active_restored": active_restored,
        "mod": str(variant_mod.relative_to(ROOT)),
        "start_mode": str(start_mode.relative_to(ROOT)),
        "data": str((LOCAL / "BGS_est_data_d59.csv").relative_to(ROOT)),
        "mode_manifest": mode_manifest,
        "base_mod_sha256": sha256(BASE_MOD),
        "variant_mod_sha256": sha256(variant_mod),
        "start_mode_sha256": sha256(start_mode),
        "non_claim": "D59 corrected source-coupled diagnostic only; no posterior/convergence/final BGS claim.",
    }
    (RUN / f"{variant_id}_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    rows = ["field\tvalue"] + [f"{key}\t{value}" for key, value in manifest.items()]
    (RUN / f"{variant_id}_manifest.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
    return manifest


def build_bridge45() -> dict[str, Any]:
    variant_id = "d59c_bridge45_gzspr_m4cov"
    text = apply_source_coupled_fixes(base_text(variant_id))
    return write_variant(variant_id, text, "corrected low-lamb_cbl/source-pac bridge with source spreads and rho_gz fixed")


def build_srcfix45() -> dict[str, Any]:
    variant_id = "d59c_srcfix45_gzspr_m4cov"
    text = apply_source_coupled_fixes(base_text(variant_id))
    for name, value in SOURCE_SIX_FIXES.items():
        text = set_assignment(text, name, value, "D59 Node 005 full source-fixed six-dimension surface")
    return write_variant(variant_id, text, "full source-fixed six-dimension surface with source spreads and rho_gz fixed")


def build_active(name: str, variant_id: str) -> dict[str, Any]:
    text = apply_source_coupled_fixes(base_text(variant_id))
    row = RESTORE_ROWS[name]
    text = restore_or_insert_estimated_row(text, name, row)
    source_start = float(row.split(",", 2)[1])
    text = set_assignment(text, name, source_start, f"D59 Node 005 active {name} source-backed start")
    return write_variant(
        variant_id,
        text,
        f"active {name} retest under corrected source-coupled bridge",
        restored_values={name: source_start},
        active_restored=name,
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--all", action="store_true")
    args = parser.parse_args()
    if not args.all:
        raise SystemExit("Use --all to build the reviewed D59 Node 005 variant set.")
    RUN.mkdir(parents=True, exist_ok=True)
    specs = [
        ("LEV", "d59c_lev_gzspr_m4cov"),
        ("phi_y", "d59c_phiy_gzspr_m4cov"),
        ("theta", "d59c_theta_gzspr_m4cov"),
        ("lamb_cbl", "d59c_lcbl_gzspr_m4cov"),
        ("pac", "d59c_pac_gzspr_m4cov"),
    ]
    manifests = [build_bridge45(), build_srcfix45()]
    manifests.extend(build_active(*spec) for spec in specs)
    summary = {
        "node": "D59 Node 005",
        "variants": [item["variant_id"] for item in manifests],
        "non_claim": "Build only; runtime diagnostics decide finite/PD or blocker status.",
    }
    (RUN / "d59c_corrected_source_coupled_variant_set.json").write_text(
        json.dumps(summary, indent=2) + "\n",
        encoding="utf-8",
    )
    progress = PACKAGE / "progress_ledger.md"
    progress.write_text(
        progress.read_text(encoding="utf-8")
        + "| 2026-06-21 build | Built D59 Node 005 corrected source-coupled surface variants. | `run/d59c_*_manifest.*` | completed |\n",
        encoding="utf-8",
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Build D60 initial source-backed variants from the D59F finite base."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import numpy as np
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PACKAGE = Path(__file__).resolve().parents[1]
LOCAL = PACKAGE / "local_inputs"
RUN = PACKAGE / "run"

D59_PACKAGE = PACKAGE.parent / "bgs_d59_source_code_alignment_repair_2026_06_21"
D59_LOCAL = D59_PACKAGE / "local_inputs"
D59_BASE_MOD = D59_LOCAL / "d59f_spreadgz_termsrc46_m4cov.mod"
D59_BASE_MODE = D59_LOCAL / "d59f_spreadgz_termsrc46_m4cov" / "Output" / "d59f_spreadgz_termsrc46_m4cov_mode.mat"
D59_DATA = D59_LOCAL / "BGS_est_data_d59.csv"

BASE_MOD = LOCAL / "d60_base_d59f.mod"
BASE_MODE = LOCAL / "d60_base_d59f_mode.mat"
DATA = LOCAL / "BGS_est_data_d60.csv"

RESTORE_ROWS = {
    "LEV": "LEV,2.0,0.5,10,NORMAL_PDF,3.0,1.;",
    "phi_y": "phi_y,0.125,0.001,0.5,NORMAL_PDF,0.125,0.05;",
    "theta": "theta,0.95,0.001,0.999,BETA_PDF,0.95,0.05;",
    "lamb_cbl": "lamb_cbl,2.0,0.1,20,GAMMA_PDF,3.0,3.0;",
    "pac": "pac,1.0,0.1,20,GAMMA_PDF,2.0,4.0;",
}

SOURCE_CALIBRATION = {
    "LEV": 2.0,
    "mean_term_spread": 0.1975,
    "rho_z": 0.7,
    "rho_i": 0.5,
    "theta": 0.95,
    "lamb_cbl": 2.0,
    "pac": 1.0,
    "phi_y": 0.125,
}


@dataclass(frozen=True)
class VariantSpec:
    variant_id: str
    node_card: str
    purpose: str
    restore_active: tuple[str, ...] = ()
    fixed_assignments: dict[str, float] = field(default_factory=dict)
    start_overrides: dict[str, float] = field(default_factory=dict)


VARIANTS = [
    VariantSpec(
        variant_id="d60a_lev_sourcefix_termsactive_m4cov",
        node_card="node_cards/d60_node_001_termspread_lev_source_scale.md",
        purpose="Fix source LEV=2 while keeping mean_term_spread active from the D59F base.",
        fixed_assignments={"LEV": SOURCE_CALIBRATION["LEV"]},
        start_overrides={"mean_term_spread": 0.9503638092399921},
    ),
    VariantSpec(
        variant_id="d60a_levactive_termfmode_m4cov",
        node_card="node_cards/d60_node_001_termspread_lev_source_scale.md",
        purpose="Restore active LEV while fixing mean_term_spread at the D59F passing mode.",
        restore_active=("LEV",),
        fixed_assignments={"mean_term_spread": 0.9503638092399921},
        start_overrides={"LEV": SOURCE_CALIBRATION["LEV"]},
    ),
    VariantSpec(
        variant_id="d60b_levactive_rhozfmode_m4cov",
        node_card="node_cards/d60_node_002_hessian_row_localization.md",
        purpose="Restore active LEV and freeze rho_z at the D59F passing mode to test the D59G full-row Hessian artifact.",
        restore_active=("LEV",),
        fixed_assignments={"rho_z": 0.9195053741480026},
        start_overrides={"LEV": SOURCE_CALIBRATION["LEV"]},
    ),
    VariantSpec(
        variant_id="d60b_levactive_rhozsrc_m4cov",
        node_card="node_cards/d60_node_002_hessian_row_localization.md",
        purpose="Restore active LEV and freeze rho_z at source calibration 0.7 to test the D59G full-row Hessian artifact.",
        restore_active=("LEV",),
        fixed_assignments={"rho_z": SOURCE_CALIBRATION["rho_z"]},
        start_overrides={"LEV": SOURCE_CALIBRATION["LEV"]},
    ),
    VariantSpec(
        variant_id="d60b_phiyactive_rhoisrc_m4cov",
        node_card="node_cards/d60_node_002_hessian_row_localization.md",
        purpose="Restore active phi_y and freeze rho_i at source calibration 0.5 to test the D59G full-row Hessian artifact.",
        restore_active=("phi_y",),
        fixed_assignments={"rho_i": SOURCE_CALIBRATION["rho_i"]},
        start_overrides={"phi_y": SOURCE_CALIBRATION["phi_y"]},
    ),
    VariantSpec(
        variant_id="d60b_pacactive_rhoisrc_m4cov",
        node_card="node_cards/d60_node_002_hessian_row_localization.md",
        purpose="Restore active pac and freeze rho_i at source calibration 0.5 to test the D59G full-row Hessian artifact.",
        restore_active=("pac",),
        fixed_assignments={"rho_i": SOURCE_CALIBRATION["rho_i"]},
        start_overrides={"pac": SOURCE_CALIBRATION["pac"]},
    ),
    VariantSpec(
        variant_id="d60b_thetaactive_termfmode_m4cov",
        node_card="node_cards/d60_node_002_hessian_row_localization.md",
        purpose="Restore active theta and freeze mean_term_spread at the D59F passing mode to test the D59G term-spread row artifact.",
        restore_active=("theta",),
        fixed_assignments={"mean_term_spread": 0.9503638092399921},
        start_overrides={"theta": SOURCE_CALIBRATION["theta"]},
    ),
]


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


def restore_or_insert_estimated_row(text: str, name: str) -> str:
    row = RESTORE_ROWS[name]
    lines = text.splitlines()
    for idx, line in enumerate(lines):
        if "removed from estimated_params" in line and f"{name}," in line:
            lines[idx] = row
            return "\n".join(lines) + "\n"
    for idx, line in enumerate(lines):
        if name == "theta" and "quarantined: theta prior" in line:
            lines[idx] = f"// D60 restores active theta under reviewed node card.\n{row}"
            return "\n".join(lines) + "\n"
        if name == "pac" and "quarantined: pac prior" in line:
            lines[idx] = f"// D60 restores active pac under reviewed node card.\n{row}"
            return "\n".join(lines) + "\n"
    raise RuntimeError(f"could not restore or insert estimated_params row for {name}")


def remove_estimated_row(text: str, name: str, value: float, reason: str) -> str:
    lines = text.splitlines()
    for idx, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith(f"{name},") and not stripped.startswith("//"):
            lines[idx] = f"// D60 fixed row: removed from estimated_params after {reason}: {line.strip()}"
            return "\n".join(lines) + "\n"
    return text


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


def set_estimation(text: str, variant_id: str) -> str:
    return replace_one(
        text,
        r"estimation\(.*?\);",
        (
            f"estimation(mode_file='{variant_id}_start_mode', datafile='BGS_est_data_d60.csv', "
            "first_obs=1, nobs=187, mode_compute=4, mh_replic=0, mh_nblocks=1, mh_drop=0, "
            "mh_jscale=0.05, cova_compute=1, lik_init=2, prefilter=0, sub_draws=0, "
            "nodisplay, nograph, nodiagnostic);"
        ),
        flags=re.S,
    )


def write_start(active_order: list[str], overrides: dict[str, float], out: Path) -> dict[str, Any]:
    base_names, base_values = load_mode(BASE_MODE)
    base = dict(zip(base_names, base_values))
    values: list[float] = []
    missing: list[str] = []
    for name in active_order:
        if name in overrides:
            values.append(float(overrides[name]))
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
        "start_overrides": overrides,
        "base_mode": str(BASE_MODE.relative_to(ROOT)),
    }


def copy_baselines() -> None:
    LOCAL.mkdir(parents=True, exist_ok=True)
    shutil.copy2(D59_BASE_MOD, BASE_MOD)
    shutil.copy2(D59_BASE_MODE, BASE_MODE)
    shutil.copy2(D59_DATA, DATA)


def build_variant(spec: VariantSpec) -> dict[str, Any]:
    text = BASE_MOD.read_text(encoding="utf-8")
    text = text.replace("d59f_spreadgz_termsrc46_m4cov", spec.variant_id)
    text = text.replace("D59 Node", "D60 inherited D59 Node")
    text = text.replace("BGS_est_data_d59.csv", "BGS_est_data_d60.csv")

    for name in spec.restore_active:
        text = restore_or_insert_estimated_row(text, name)
        if name in SOURCE_CALIBRATION:
            text = set_assignment(text, name, SOURCE_CALIBRATION[name], "D60 active-row source-backed start assignment")

    for name, value in spec.fixed_assignments.items():
        text = remove_estimated_row(text, name, value, spec.variant_id)
        text = set_assignment(text, name, value, f"D60 fixed diagnostic for {spec.variant_id}")

    text = set_estimation(text, spec.variant_id)

    variant_mod = LOCAL / f"{spec.variant_id}.mod"
    start_mode = LOCAL / f"{spec.variant_id}_start_mode.mat"
    variant_mod.write_text(text, encoding="utf-8")
    mode_manifest = write_start(active_order_from_mod(text), spec.start_overrides, start_mode)
    manifest = {
        "variant_id": spec.variant_id,
        "node_card": spec.node_card,
        "base_variant": "d59f_spreadgz_termsrc46_m4cov",
        "purpose": spec.purpose,
        "restore_active": list(spec.restore_active),
        "fixed_assignments": spec.fixed_assignments,
        "start_overrides": spec.start_overrides,
        "mod": str(variant_mod.relative_to(ROOT)),
        "start_mode": str(start_mode.relative_to(ROOT)),
        "mode_manifest": mode_manifest,
        "source_files": {
            "d59_base_mod": str(D59_BASE_MOD.relative_to(ROOT)),
            "d59_base_mode": str(D59_BASE_MODE.relative_to(ROOT)),
            "d59_data": str(D59_DATA.relative_to(ROOT)),
        },
        "hashes": {
            "d59_base_mod_sha256": sha256(D59_BASE_MOD),
            "d60_base_mod_sha256": sha256(BASE_MOD),
            "variant_mod_sha256": sha256(variant_mod),
            "d59_base_mode_sha256": sha256(D59_BASE_MODE),
            "d60_base_mode_sha256": sha256(BASE_MODE),
            "variant_start_sha256": sha256(start_mode),
            "d59_data_sha256": sha256(D59_DATA),
            "d60_data_sha256": sha256(DATA),
        },
        "non_claim": "D60 source-backed diagnostic only; no posterior/convergence/final BGS claim.",
    }
    (RUN / f"{spec.variant_id}_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    rows = ["field\tvalue"] + [f"{key}\t{value}" for key, value in manifest.items()]
    (RUN / f"{spec.variant_id}_manifest.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
    return manifest


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--all", action="store_true")
    args = parser.parse_args()
    if not args.all:
        raise SystemExit("Use --all to build the reviewed D60 initial variant set.")
    RUN.mkdir(parents=True, exist_ok=True)
    copy_baselines()
    manifests = [build_variant(spec) for spec in VARIANTS]
    summary = {
        "node": "D60 initial variants",
        "variants": [item["variant_id"] for item in manifests],
        "base": "d59f_spreadgz_termsrc46_m4cov",
        "non_claim": "Build only; runtime diagnostics decide finite/PD or blocker status.",
    }
    (RUN / "d60_initial_variant_set.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    progress = PACKAGE / "progress_ledger.md"
    progress.write_text(
        progress.read_text(encoding="utf-8")
        + "| 2026-06-21 build | Built D60 initial term-spread/leverage and Hessian-row variants from D59F finite base. | `run/d60_initial_variant_set.json`; `run/d60*_manifest.*` | completed |\n",
        encoding="utf-8",
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

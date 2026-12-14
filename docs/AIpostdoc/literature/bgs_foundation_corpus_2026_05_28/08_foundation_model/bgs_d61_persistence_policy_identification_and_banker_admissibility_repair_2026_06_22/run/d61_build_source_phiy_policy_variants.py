#!/usr/bin/env python3
"""Build D61 source-phi_y policy-identification variants."""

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

D60 = PACKAGE.parent / "bgs_d60_termspread_leverage_repair_2026_06_21"
D60_LOCAL = D60 / "local_inputs"
D60_BASE_MOD = D60_LOCAL / "d60_base_d59f.mod"
D60_BASE_MODE = D60_LOCAL / "d60_base_d59f_mode.mat"
D60_DATA = D60_LOCAL / "BGS_est_data_d60.csv"

BASE_MOD = LOCAL / "d61_base_d60_d59f.mod"
BASE_MODE = LOCAL / "d61_base_d60_d59f_mode.mat"
DATA = LOCAL / "BGS_est_data_d61.csv"

RESTORE_ROWS = {
    "LEV": "LEV,2.0,0.5,10,NORMAL_PDF,3.0,1.;",
    "phi_y": "phi_y,0.125,0.001,0.5,NORMAL_PDF,0.125,0.05;",
    "theta": "theta,0.95,0.001,0.999,BETA_PDF,0.95,0.05;",
    "lamb_cbl": "lamb_cbl,2.0,0.1,20,GAMMA_PDF,3.0,3.0;",
    "pac": "pac,1.0,0.1,20,GAMMA_PDF,2.0,4.0;",
}

SOURCE = {
    "LEV": 2.0,
    "mean_term_spread": 0.1975,
    "rho_z": 0.7,
    "rho_i": 0.5,
    "theta": 0.95,
    "lamb_cbl": 2.0,
    "pac": 1.0,
    "phi_y": 0.125,
    "rootb2": 0.55,
}


@dataclass(frozen=True)
class VariantSpec:
    variant_id: str
    purpose: str
    restore_active: tuple[str, ...] = ()
    fixed_assignments: dict[str, float] = field(default_factory=dict)
    start_overrides: dict[str, float] = field(default_factory=dict)


VARIANTS = [
    VariantSpec(
        variant_id="d61a_lev_sb_phiyfix",
        purpose="Active LEV with source banker support plus fixed source phi_y policy response.",
        restore_active=("LEV",),
        fixed_assignments={"mean_term_spread": 0.1975, "theta": 0.95, "phi_y": 0.125},
        start_overrides={"LEV": 2.0},
    ),
    VariantSpec(
        variant_id="d61a_lcbl_sb_phiyfix",
        purpose="Active lamb_cbl with source banker support plus fixed source phi_y policy response.",
        restore_active=("lamb_cbl",),
        fixed_assignments={"mean_term_spread": 0.1975, "LEV": 2.0, "theta": 0.95, "phi_y": 0.125},
        start_overrides={"lamb_cbl": 2.0},
    ),
    VariantSpec(
        variant_id="d61a_pac_sb_rirb2_phiyfix",
        purpose="Active pac with source banker, rho_i, rootb2, and phi_y support for the known PAC persistence/root interaction.",
        restore_active=("pac",),
        fixed_assignments={
            "mean_term_spread": 0.1975,
            "LEV": 2.0,
            "theta": 0.95,
            "rho_i": 0.5,
            "rootb2": 0.55,
            "phi_y": 0.125,
        },
        start_overrides={"pac": 1.0},
    ),
    VariantSpec(
        variant_id="d61a_phiy_active_sbri",
        purpose="Active phi_y under source banker and source rho_i support after D60 phi_y timeout-only evidence.",
        restore_active=("phi_y",),
        fixed_assignments={"mean_term_spread": 0.1975, "LEV": 2.0, "theta": 0.95, "rho_i": 0.5},
        start_overrides={"phi_y": 0.125},
    ),
]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def mat_names(raw: np.ndarray) -> list[str]:
    names: list[str] = []
    for item in np.asarray(raw)[:, 0]:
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
            lines[idx] = f"// D61 restores active theta under reviewed node card.\n{row}"
            return "\n".join(lines) + "\n"
        if name == "pac" and "quarantined: pac prior" in line:
            lines[idx] = f"// D61 restores active pac under reviewed node card.\n{row}"
            return "\n".join(lines) + "\n"
    raise RuntimeError(f"could not restore or insert estimated_params row for {name}")


def remove_estimated_row(text: str, name: str, reason: str) -> str:
    lines = text.splitlines()
    for idx, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith(f"{name},") and not stripped.startswith("//"):
            lines[idx] = f"// D61 fixed row: removed from estimated_params after {reason}: {line.strip()}"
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
            f"estimation(mode_file='{variant_id}_start_mode', datafile='BGS_est_data_d61.csv', "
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
    shutil.copy2(D60_BASE_MOD, BASE_MOD)
    shutil.copy2(D60_BASE_MODE, BASE_MODE)
    shutil.copy2(D60_DATA, DATA)


def build_variant(spec: VariantSpec) -> dict[str, Any]:
    text = BASE_MOD.read_text(encoding="utf-8")
    text = text.replace("d60_base_d59f", spec.variant_id)
    text = text.replace("BGS_est_data_d60.csv", "BGS_est_data_d61.csv")

    header = (
        f"// D61 source-phi_y policy-identification node.\n"
        f"// variant_id = {spec.variant_id}\n"
        f"// node_card = node_cards/d61_node_001_source_phi_y_policy_identification_repair.md\n"
        f"// purpose = {spec.purpose}\n"
        "// Nonclaim: bounded diagnostic only; no posterior/final BGS truth claim.\n"
    )
    text = header + text

    for name in spec.restore_active:
        text = restore_or_insert_estimated_row(text, name)
        if name in SOURCE:
            text = set_assignment(text, name, SOURCE[name], "D61 active-row source-backed start assignment")

    for name, value in spec.fixed_assignments.items():
        text = remove_estimated_row(text, name, spec.variant_id)
        text = set_assignment(text, name, value, f"D61 source-backed fixed support for {spec.variant_id}")

    text = set_estimation(text, spec.variant_id)

    variant_mod = LOCAL / f"{spec.variant_id}.mod"
    start_mode = LOCAL / f"{spec.variant_id}_start_mode.mat"
    variant_mod.write_text(text, encoding="utf-8")
    mode_manifest = write_start(active_order_from_mod(text), spec.start_overrides, start_mode)
    manifest = {
        "variant_id": spec.variant_id,
        "node_card": "node_cards/d61_node_001_source_phi_y_policy_identification_repair.md",
        "base_variant": "d60_base_d59f",
        "purpose": spec.purpose,
        "restore_active": list(spec.restore_active),
        "fixed_assignments": spec.fixed_assignments,
        "start_overrides": spec.start_overrides,
        "mod": str(variant_mod.relative_to(ROOT)),
        "start_mode": str(start_mode.relative_to(ROOT)),
        "mode_manifest": mode_manifest,
        "source_files": {
            "d60_base_mod": str(D60_BASE_MOD.relative_to(ROOT)),
            "d60_base_mode": str(D60_BASE_MODE.relative_to(ROOT)),
            "d60_data": str(D60_DATA.relative_to(ROOT)),
        },
        "hashes": {
            "d60_base_mod_sha256": sha256(D60_BASE_MOD),
            "d61_base_mod_sha256": sha256(BASE_MOD),
            "variant_mod_sha256": sha256(variant_mod),
            "d60_base_mode_sha256": sha256(D60_BASE_MODE),
            "d61_base_mode_sha256": sha256(BASE_MODE),
            "variant_start_sha256": sha256(start_mode),
            "d60_data_sha256": sha256(D60_DATA),
            "d61_data_sha256": sha256(DATA),
        },
        "non_claim": "D61 source-backed diagnostic only; no posterior/convergence/final BGS claim.",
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
        raise SystemExit("Use --all to build the reviewed D61 source-phi_y variant set.")
    RUN.mkdir(parents=True, exist_ok=True)
    copy_baselines()
    manifests = [build_variant(spec) for spec in VARIANTS]
    summary = {
        "node": "D61 Node 001 source phi_y policy-identification repair",
        "variants": [item["variant_id"] for item in manifests],
        "base": "d60_base_d59f",
        "non_claim": "Build only; runtime diagnostics decide finite/PD or blocker status.",
    }
    (RUN / "d61a_source_phiy_policy_variant_set.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    progress = PACKAGE / "progress_ledger.md"
    progress.write_text(
        progress.read_text(encoding="utf-8")
        + "| 2026-06-22 build | Built D61 Node 001 source-phi_y policy-identification variants. | `run/d61a_source_phiy_policy_variant_set.json`; `run/d61a_*_manifest.*` | completed |\n",
        encoding="utf-8",
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

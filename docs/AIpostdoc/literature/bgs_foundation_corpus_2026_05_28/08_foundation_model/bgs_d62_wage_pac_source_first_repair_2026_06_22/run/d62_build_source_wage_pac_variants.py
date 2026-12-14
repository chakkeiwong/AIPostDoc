#!/usr/bin/env python3
"""Build D62 source-backed wage/PAC variants."""

from __future__ import annotations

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

D61 = PACKAGE.parent / "bgs_d61_persistence_policy_identification_and_banker_admissibility_repair_2026_06_22"
D61_LOCAL = D61 / "local_inputs"
D61_RUN = D61 / "run"

DATA_IN = D61_LOCAL / "BGS_est_data_d61.csv"
DATA_OUT = LOCAL / "BGS_est_data_d62.csv"

RESTORE_ROWS = {
    "LEV": "LEV,2.0,0.5,10,NORMAL_PDF,3.0,1.;",
    "lamb_cbl": "lamb_cbl,2.0,0.1,20,GAMMA_PDF,3.0,3.0;",
    "pac": "pac,1.0,0.1,20,GAMMA_PDF,2.0,4.0;",
    "phi_y": "phi_y,0.125,0.001,0.5,NORMAL_PDF,0.125,0.05;",
}


@dataclass(frozen=True)
class VariantSpec:
    variant_id: str
    node_card: str
    base_mod: str
    base_mode: str
    purpose: str
    restore_active: tuple[str, ...] = ()
    remove_estimated: tuple[str, ...] = ()
    fixed_assignments: dict[str, float] = field(default_factory=dict)
    start_overrides: dict[str, float] = field(default_factory=dict)


VARIANTS = [
    VariantSpec(
        variant_id="d62w_lev_zwsrc",
        node_card="node_cards/d62_node_001_source_zeta_w_fixed_support.md",
        base_mod="d61c_lev_sb_phiy_rw_rzfix.mod",
        base_mode="d61c_lev_sb_phiy_rw_rzfix/Output/d61c_lev_sb_phiy_rw_rzfix_mode.mat",
        purpose="Active LEV after source-calibrated zeta_w restriction.",
        remove_estimated=("zeta_w",),
        fixed_assignments={"zeta_w": 0.7, "pac": 1.0, "theta": 0.95, "phi_y": 0.125, "rho_w": 0.7, "rho_z": 0.7},
        start_overrides={"LEV": 2.0},
    ),
    VariantSpec(
        variant_id="d62w_lcbl_zwsrc",
        node_card="node_cards/d62_node_001_source_zeta_w_fixed_support.md",
        base_mod="d61c_lcbl_sb_phiy_rw_rzfix.mod",
        base_mode="d61c_lcbl_sb_phiy_rw_rzfix/Output/d61c_lcbl_sb_phiy_rw_rzfix_mode.mat",
        purpose="Active lamb_cbl after source-calibrated zeta_w restriction.",
        remove_estimated=("zeta_w",),
        fixed_assignments={"zeta_w": 0.7, "pac": 1.0, "theta": 0.95, "phi_y": 0.125, "rho_w": 0.7, "rho_z": 0.7, "LEV": 2.0},
        start_overrides={"lamb_cbl": 2.0},
    ),
    VariantSpec(
        variant_id="d62w_lev_lcblsrc_zwsrc",
        node_card="node_cards/d62_node_001_source_zeta_w_fixed_support.md",
        base_mod="d61c_lev_sb_phiy_rw_rzfix.mod",
        base_mode="d61c_lev_sb_phiy_rw_rzfix/Output/d61c_lev_sb_phiy_rw_rzfix_mode.mat",
        purpose="Active LEV after source-calibrated zeta_w and source lamb_cbl restrictions.",
        remove_estimated=("zeta_w",),
        fixed_assignments={
            "zeta_w": 0.7,
            "lamb_cbl": 2.0,
            "pac": 1.0,
            "theta": 0.95,
            "phi_y": 0.125,
            "rho_w": 0.7,
            "rho_z": 0.7,
        },
        start_overrides={"LEV": 2.0},
    ),
    VariantSpec(
        variant_id="d62w_joint_lev_lcbl_zwsrc",
        node_card="node_cards/d62_node_001_source_zeta_w_fixed_support.md",
        base_mod="d61c_lcbl_sb_phiy_rw_rzfix.mod",
        base_mode="d61c_lcbl_sb_phiy_rw_rzfix/Output/d61c_lcbl_sb_phiy_rw_rzfix_mode.mat",
        purpose="Joint active LEV and lamb_cbl after source-calibrated zeta_w restriction.",
        restore_active=("LEV",),
        remove_estimated=("zeta_w",),
        fixed_assignments={"zeta_w": 0.7, "pac": 1.0, "theta": 0.95, "phi_y": 0.125, "rho_w": 0.7, "rho_z": 0.7},
        start_overrides={"LEV": 2.0, "lamb_cbl": 2.0},
    ),
    VariantSpec(
        variant_id="d62p_pac_active_source_stress",
        node_card="node_cards/d62_node_002_source_pac_calibrated_family.md",
        base_mod="d61b_pac_sb_rirb2_phiy_rwfix.mod",
        base_mode="d61b_pac_sb_rirb2_phiy_rwfix/Output/d61b_pac_sb_rirb2_phiy_rwfix_mode.mat",
        purpose="Active-PAC stress test under source wage/persistence/banker support.",
        remove_estimated=("zeta_w",),
        fixed_assignments={
            "zeta_w": 0.7,
            "rho_z": 0.7,
            "rho_w": 0.7,
            "rho_i": 0.5,
            "rootb2": 0.55,
            "LEV": 2.0,
            "theta": 0.95,
            "lamb_cbl": 2.0,
            "phi_y": 0.125,
        },
        start_overrides={"pac": 1.0},
    ),
    VariantSpec(
        variant_id="d62i_phiy_lcblsrc_zwsrc",
        node_card="node_cards/d62_node_003_source_calibrated_phi_y_lev_integration.md",
        base_mod="d61c_phiy_active_sbri_rw_rzfix.mod",
        base_mode="d61c_phiy_active_sbri_rw_rzfix/Output/d61c_phiy_active_sbri_rw_rzfix_mode.mat",
        purpose="Active phi_y integration check under source zeta_w and source lamb_cbl support.",
        remove_estimated=("zeta_w",),
        fixed_assignments={
            "zeta_w": 0.7,
            "lamb_cbl": 2.0,
            "pac": 1.0,
            "theta": 0.95,
            "LEV": 2.0,
            "rho_i": 0.5,
            "rho_w": 0.7,
            "rho_z": 0.7,
        },
        start_overrides={"phi_y": 0.125},
    ),
    VariantSpec(
        variant_id="d62i_phiy_lev_lcblsrc_zwsrc",
        node_card="node_cards/d62_node_003_source_calibrated_phi_y_lev_integration.md",
        base_mod="d61c_phiy_active_sbri_rw_rzfix.mod",
        base_mode="d61c_phiy_active_sbri_rw_rzfix/Output/d61c_phiy_active_sbri_rw_rzfix_mode.mat",
        purpose="Joint active phi_y and LEV integration check under source zeta_w/lamb_cbl support.",
        restore_active=("LEV",),
        remove_estimated=("zeta_w",),
        fixed_assignments={
            "zeta_w": 0.7,
            "lamb_cbl": 2.0,
            "pac": 1.0,
            "theta": 0.95,
            "rho_i": 0.5,
            "rho_w": 0.7,
            "rho_z": 0.7,
        },
        start_overrides={"phi_y": 0.125, "LEV": 2.0},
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
        raise RuntimeError(f"expected one replacement for {pattern!r}, got {count}")
    return text


def set_assignment(text: str, name: str, value: float, comment: str) -> str:
    return replace_one(
        text,
        rf"{name}[ \t]*=[ \t]*[-+0-9.eE]+;[ \t]*(?://[^\n]*)?",
        f"{name} = {value:.16g}; // {comment}",
    )


def remove_estimated_row(text: str, name: str, reason: str) -> str:
    lines = text.splitlines()
    for idx, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith(f"{name},") and not stripped.startswith("//"):
            lines[idx] = f"// D62 fixed source row: removed from estimated_params after {reason}: {stripped}"
            return "\n".join(lines) + "\n"
    return text


def restore_active_row(text: str, name: str) -> str:
    row = RESTORE_ROWS[name]
    lines = text.splitlines()
    for idx, line in enumerate(lines):
        if f"{name}," in line and "removed from estimated_params" in line:
            lines[idx] = row
            return "\n".join(lines) + "\n"
        if name == "pac" and "quarantined: pac prior" in line:
            lines[idx] = f"// D62 restores active pac for bounded stress test.\n{row}"
            return "\n".join(lines) + "\n"
    raise RuntimeError(f"could not restore active row for {name}")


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
            f"estimation(mode_file='{variant_id}_start_mode', datafile='BGS_est_data_d62.csv', "
            "first_obs=1, nobs=187, mode_compute=4, mh_replic=0, mh_nblocks=1, mh_drop=0, "
            "mh_jscale=0.05, cova_compute=1, lik_init=2, prefilter=0, sub_draws=0, "
            "nodisplay, nograph, nodiagnostic);"
        ),
        flags=re.S,
    )


def write_start(active_order: list[str], base_mode: Path, overrides: dict[str, float], out: Path) -> dict[str, Any]:
    base_names, base_values = load_mode(base_mode)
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
    return {"parameter_count": len(active_order), "active_order": active_order, "start_overrides": overrides}


def build_variant(spec: VariantSpec) -> dict[str, Any]:
    base_mod = D61_LOCAL / spec.base_mod
    base_mode = D61_LOCAL / spec.base_mode
    text = base_mod.read_text(encoding="utf-8")
    header = (
        "// D62 source-first wage/PAC repair variant.\n"
        f"// variant_id = {spec.variant_id}\n"
        f"// node_card = {spec.node_card}\n"
        f"// purpose = {spec.purpose}\n"
        "// Nonclaim: bounded diagnostic only; no posterior/final BGS truth claim.\n"
    )
    text = header + text
    for name in spec.restore_active:
        text = restore_active_row(text, name)
        if name in spec.start_overrides:
            text = set_assignment(text, name, spec.start_overrides[name], f"D62 active-row start assignment for {spec.variant_id}")
    for name in spec.remove_estimated:
        text = remove_estimated_row(text, name, spec.variant_id)
    for name, value in spec.fixed_assignments.items():
        text = remove_estimated_row(text, name, spec.variant_id)
        text = set_assignment(text, name, value, f"D62 source-backed fixed support for {spec.variant_id}")
    text = set_estimation(text, spec.variant_id)

    variant_mod = LOCAL / f"{spec.variant_id}.mod"
    start_mode = LOCAL / f"{spec.variant_id}_start_mode.mat"
    variant_mod.write_text(text, encoding="utf-8")
    start_manifest = write_start(active_order_from_mod(text), base_mode, spec.start_overrides, start_mode)
    manifest = {
        "variant_id": spec.variant_id,
        "node_card": spec.node_card,
        "base_mod": str(base_mod.relative_to(ROOT)),
        "base_mode": str(base_mode.relative_to(ROOT)),
        "purpose": spec.purpose,
        "restore_active": list(spec.restore_active),
        "remove_estimated": list(spec.remove_estimated),
        "fixed_assignments": spec.fixed_assignments,
        "start_overrides": spec.start_overrides,
        "mod": str(variant_mod.relative_to(ROOT)),
        "start_mode": str(start_mode.relative_to(ROOT)),
        "start_manifest": start_manifest,
        "hashes": {
            "base_mod_sha256": sha256(base_mod),
            "variant_mod_sha256": sha256(variant_mod),
            "base_mode_sha256": sha256(base_mode),
            "variant_start_sha256": sha256(start_mode),
            "data_in_sha256": sha256(DATA_IN),
            "data_out_sha256": sha256(DATA_OUT),
        },
        "non_claim": "D62 source-backed diagnostic only; no posterior/convergence/final BGS claim.",
    }
    (RUN / f"{spec.variant_id}_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    rows = ["field\tvalue"] + [f"{key}\t{value}" for key, value in manifest.items()]
    (RUN / f"{spec.variant_id}_manifest.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
    return manifest


def main() -> None:
    LOCAL.mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    shutil.copy2(DATA_IN, DATA_OUT)
    manifests = [build_variant(spec) for spec in VARIANTS]
    summary = {
        "variants": [item["variant_id"] for item in manifests],
        "question": "Do source-calibrated wage and PAC restrictions repair D61 remaining fronts?",
        "non_claim": "Build only; runtime diagnostics decide finite/PD or blocker status.",
    }
    (RUN / "d62_source_wage_pac_variant_set.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    progress = PACKAGE / "progress_ledger.md"
    progress.write_text(
        progress.read_text(encoding="utf-8")
        + "| 2026-06-22 build | Built D62 source-backed wage/PAC variants. | `run/d62_source_wage_pac_variant_set.json`; `run/d62*_manifest.*` | completed |\n",
        encoding="utf-8",
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

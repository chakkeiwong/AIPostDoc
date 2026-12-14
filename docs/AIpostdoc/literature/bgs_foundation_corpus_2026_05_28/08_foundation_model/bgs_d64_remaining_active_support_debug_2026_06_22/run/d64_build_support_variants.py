#!/usr/bin/env python3
"""Build D64 source-backed support variants from the D63 candidate."""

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

D63 = PACKAGE.parent / "bgs_d63_final_candidate_mechanics_and_report_2026_06_22"
D63_LOCAL = D63 / "local_inputs"

BASE_MOD = D63_LOCAL / "d63_candidate_mh40.mod"
BASE_MODE = D63_LOCAL / "d63_candidate_mode.mat"
DATA_IN = D63_LOCAL / "BGS_est_data_d63.csv"
DATA_OUT = LOCAL / "BGS_est_data_d64.csv"


@dataclass(frozen=True)
class VariantSpec:
    variant_id: str
    node_card: str
    purpose: str
    restore_rows: dict[str, str] = field(default_factory=dict)
    fixed_assignments: dict[str, float] = field(default_factory=dict)
    start_overrides: dict[str, float] = field(default_factory=dict)
    estimation_mode_compute: int = 4


VARIANTS = [
    VariantSpec(
        variant_id="d64a_lcbl_low_support",
        node_card="node_cards/d64_node_001_lamb_cbl_low_support.md",
        purpose="Active lamb_cbl with support lowered below the old 0.1 bound.",
        restore_rows={"lamb_cbl": "lamb_cbl,0.149,1e-6,20,GAMMA_PDF,3.0,3.0;"},
        fixed_assignments={"pac": 1.0, "theta": 0.95},
        start_overrides={"lamb_cbl": 0.149},
    ),
    VariantSpec(
        variant_id="d64b_pac_low_support",
        node_card="node_cards/d64_node_002_pac_low_support.md",
        purpose="Active pac with support lowered below the old 0.1 bound.",
        restore_rows={"pac": "pac,0.572,1e-6,20,GAMMA_PDF,2.0,4.0;"},
        fixed_assignments={"lamb_cbl": 2.0, "theta": 0.95},
        start_overrides={"pac": 0.572},
    ),
    VariantSpec(
        variant_id="d64c_theta_postmean_support",
        node_card="node_cards/d64_node_003_theta_admissible_support.md",
        purpose="Active theta started near the paper posterior mean with upper support below the danger region.",
        restore_rows={"theta": "theta,0.823,0.5,0.98,BETA_PDF,0.95,0.05;"},
        fixed_assignments={"lamb_cbl": 2.0, "pac": 1.0},
        start_overrides={"theta": 0.823},
    ),
    VariantSpec(
        variant_id="d64d_lcbl_pac_low_support_joint",
        node_card="node_cards/d64_node_001_lamb_cbl_low_support.md; node_cards/d64_node_002_pac_low_support.md",
        purpose="Joint active lamb_cbl and pac low-support probe with theta fixed.",
        restore_rows={
            "lamb_cbl": "lamb_cbl,0.149,1e-6,20,GAMMA_PDF,3.0,3.0;",
            "pac": "pac,0.572,1e-6,20,GAMMA_PDF,2.0,4.0;",
        },
        fixed_assignments={"theta": 0.95},
        start_overrides={"lamb_cbl": 0.149, "pac": 0.572},
    ),
    VariantSpec(
        variant_id="d64e_pac_low_support_levfix",
        node_card="node_cards/d64_node_004_coupling_isolation.md",
        purpose="Active pac low-support isolation with LEV fixed at the D63 finite/PD mode value.",
        restore_rows={"pac": "pac,0.572,1e-6,20,GAMMA_PDF,2.0,4.0;"},
        fixed_assignments={"lamb_cbl": 2.0, "theta": 0.95, "LEV": 1.2985157165401524},
        start_overrides={"pac": 0.572},
    ),
    VariantSpec(
        variant_id="d64f_theta_postmean_phiyfix",
        node_card="node_cards/d64_node_004_coupling_isolation.md",
        purpose="Active theta admissible-support isolation with phi_y fixed at the D63 finite/PD mode value.",
        restore_rows={"theta": "theta,0.823,0.5,0.98,BETA_PDF,0.95,0.05;"},
        fixed_assignments={"lamb_cbl": 2.0, "pac": 1.0, "phi_y": 0.017880989391151434},
        start_overrides={"theta": 0.823},
    ),
    VariantSpec(
        variant_id="d64g_theta_postmean_phiylevfix",
        node_card="node_cards/d64_node_004_coupling_isolation.md",
        purpose="Active theta admissible-support isolation with phi_y and LEV fixed at D63 finite/PD mode values.",
        restore_rows={"theta": "theta,0.823,0.5,0.98,BETA_PDF,0.95,0.05;"},
        fixed_assignments={
            "lamb_cbl": 2.0,
            "pac": 1.0,
            "phi_y": 0.017880989391151434,
            "LEV": 1.2985157165401524,
        },
        start_overrides={"theta": 0.823},
    ),
    VariantSpec(
        variant_id="d64h_pac_theta_phiy_levfix",
        node_card="node_cards/d64_node_004_coupling_isolation.md",
        purpose="Integrated active pac and active theta with phi_y and LEV fixed at D63 finite/PD mode values.",
        restore_rows={
            "pac": "pac,0.572,1e-6,20,GAMMA_PDF,2.0,4.0;",
            "theta": "theta,0.823,0.5,0.98,BETA_PDF,0.95,0.05;",
        },
        fixed_assignments={
            "lamb_cbl": 2.0,
            "phi_y": 0.017880989391151434,
            "LEV": 1.2985157165401524,
        },
        start_overrides={"pac": 0.572, "theta": 0.823},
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


def comment_estimated_row(text: str, name: str, reason: str) -> str:
    lines = text.splitlines()
    for idx, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith(f"{name},") and not stripped.startswith("//"):
            lines[idx] = f"// D64 fixed row after {reason}: {stripped}"
            return "\n".join(lines) + "\n"
    return text


def restore_or_insert_row(text: str, name: str, row: str) -> str:
    lines = text.splitlines()
    for idx, line in enumerate(lines):
        if f"{name}," in line and ("removed from estimated_params" in line or "quarantined:" in line or "fixed row" in line):
            lines[idx] = row
            return "\n".join(lines) + "\n"
    for idx, line in enumerate(lines):
        if line.strip() == "LEV,2.0,0.5,10,NORMAL_PDF,3.0,1.;":
            lines.insert(idx, row)
            return "\n".join(lines) + "\n"
    raise RuntimeError(f"could not restore/insert row for {name}")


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


def set_estimation(text: str, variant_id: str, mode_compute: int) -> str:
    return replace_one(
        text,
        r"estimation\(.*?\);",
        (
            f"estimation(mode_file='{variant_id}_start_mode', datafile='BGS_est_data_d64.csv', "
            "first_obs=1, nobs=187, "
            f"mode_compute={mode_compute}, mh_replic=0, mh_nblocks=1, mh_drop=0, "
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
    text = BASE_MOD.read_text(encoding="utf-8")
    header = (
        "// D64 source-backed remaining-active support debug variant.\n"
        f"// variant_id = {spec.variant_id}\n"
        f"// node_card = {spec.node_card}\n"
        f"// purpose = {spec.purpose}\n"
        "// Nonclaim: bounded diagnostic only; no posterior/final BGS truth claim.\n"
    )
    text = header + text
    for name, row in spec.restore_rows.items():
        text = restore_or_insert_row(text, name, row)
        text = set_assignment(text, name, spec.start_overrides[name], f"D64 active-row start assignment for {spec.variant_id}")
    for name, value in spec.fixed_assignments.items():
        text = comment_estimated_row(text, name, spec.variant_id)
        text = set_assignment(text, name, value, f"D64 fixed support for {spec.variant_id}")
    text = set_estimation(text, spec.variant_id, spec.estimation_mode_compute)

    variant_mod = LOCAL / f"{spec.variant_id}.mod"
    start_mode = LOCAL / f"{spec.variant_id}_start_mode.mat"
    variant_mod.write_text(text, encoding="utf-8")
    start_manifest = write_start(active_order_from_mod(text), BASE_MODE, spec.start_overrides, start_mode)
    manifest = {
        "variant_id": spec.variant_id,
        "node_card": spec.node_card,
        "base_mod": str(BASE_MOD.relative_to(ROOT)),
        "base_mode": str(BASE_MODE.relative_to(ROOT)),
        "purpose": spec.purpose,
        "restore_rows": spec.restore_rows,
        "fixed_assignments": spec.fixed_assignments,
        "start_overrides": spec.start_overrides,
        "mod": str(variant_mod.relative_to(ROOT)),
        "start_mode": str(start_mode.relative_to(ROOT)),
        "start_manifest": start_manifest,
        "hashes": {
            "base_mod_sha256": sha256(BASE_MOD),
            "variant_mod_sha256": sha256(variant_mod),
            "base_mode_sha256": sha256(BASE_MODE),
            "variant_start_sha256": sha256(start_mode),
            "data_in_sha256": sha256(DATA_IN),
            "data_out_sha256": sha256(DATA_OUT),
        },
        "non_claim": "D64 source-backed diagnostic only; no posterior/convergence/final BGS claim.",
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
        "question": "Can remaining active D63-fixed dimensions be repaired by source-backed support changes?",
        "non_claim": "Build only; runtime diagnostics decide finite/PD or source-backed blocker status.",
    }
    (RUN / "d64_support_variant_set.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    progress = PACKAGE / "progress_ledger.md"
    progress.write_text(
        progress.read_text(encoding="utf-8")
        + "| 2026-06-22 build | Built D64 source-backed support variants. | `run/d64_support_variant_set.json`; `run/d64*_manifest.*` | completed |\n",
        encoding="utf-8",
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

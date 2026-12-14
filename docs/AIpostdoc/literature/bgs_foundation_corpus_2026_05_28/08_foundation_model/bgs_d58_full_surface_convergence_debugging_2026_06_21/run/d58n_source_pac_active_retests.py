#!/usr/bin/env python3
"""Build D58-N one-at-a-time active retests from the source-pac W48 bridge."""

from __future__ import annotations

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

BASE_ID = "d58m_w48_pac_source1_m4cov"
BASE_MODE = LOCAL / BASE_ID / "Output" / f"{BASE_ID}_mode.mat"

RESTORE_ROWS = {
    "phi_y": "phi_y,0.125,0.001,0.5,NORMAL_PDF,0.125,0.05;",
    "LEV": "LEV,3.0,0.5,10,NORMAL_PDF,3.0,1.;",
    "rho_g": "rho_g,0.5,0.01,0.999,BETA_PDF,0.5,0.20;",
    "theta": "theta,0.95,0.001,0.999,BETA_PDF,0.95,0.05;",
    "lamb_cbl": "lamb_cbl,3.0,0.1,20,GAMMA_PDF,3.0,3.0;",
    "pac": "pac,2.0,0.1,20,GAMMA_PDF,2.0,4.0;",
}

INSERT_AFTER = {
    "phi_y": "phi_pi",
    "LEV": "kap_tau",
    "rho_g": "rho_r",
    "theta": "kap_tau",
    "lamb_cbl": "LEV",
    "pac": "kap_tau",
}

START_VALUES = {
    "phi_y": 0.125,
    "LEV": 3.0,
    "rho_g": 0.8,
    "theta": 0.95,
    "lamb_cbl": 0.10000000471505609,
    "pac": 1.0,
}

SHORT_IDS = {
    "phi_y": "d58n_phiy_m4cov",
    "LEV": "d58n_lev_m4cov",
    "rho_g": "d58n_rhog_m4cov",
    "theta": "d58n_theta_m4cov",
    "lamb_cbl": "d58n_lcbl_m4cov",
    "pac": "d58n_pac_m4cov",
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


def replace_estimation(text: str, variant_id: str) -> str:
    new_estimation = (
        f"estimation(mode_file='{variant_id}_start_mode', datafile='BGS_est_data_d58.csv', "
        "first_obs=1, nobs=187, mode_compute=4, mh_replic=0, mh_nblocks=1, "
        "mh_drop=0, mh_jscale=0.05, cova_compute=1, lik_init=2, prefilter=0, "
        "sub_draws=0, nodisplay, nograph, nodiagnostic);"
    )
    text, count = re.subn(r"estimation\(.*?\);", new_estimation, text, count=1, flags=re.S)
    if count != 1:
        raise RuntimeError(f"expected one estimation replacement; got {count}")
    return text


def restore_estimated_row(text: str, name: str) -> str:
    row = RESTORE_ROWS[name]
    pattern = rf"// [^\n]*removed from estimated_params[^\n]*: {name},[^\n]*"
    text_new, count = re.subn(pattern, row, text, count=1)
    if count == 1:
        return text_new
    if count > 1:
        raise RuntimeError(f"expected at most one commented restore row for {name}; got {count}")

    lines = text.splitlines()
    in_block = False
    for idx, raw in enumerate(lines):
        line = raw.strip()
        if line == "estimated_params;":
            in_block = True
            continue
        if in_block and line == "end;":
            break
        if not in_block:
            continue
        if line.startswith(f"{name},"):
            raise RuntimeError(f"{name} is already active")
        anchor = INSERT_AFTER[name]
        if line.startswith(f"{anchor},") or line.startswith(f"stderr {anchor},"):
            lines.insert(idx + 1, row)
            return "\n".join(lines) + "\n"
    raise RuntimeError(f"could not restore or insert row for {name}")


def write_start_mode(active_order: list[str], restored_name: str, out: Path) -> dict[str, Any]:
    data = sio.loadmat(BASE_MODE)
    base_names = mat_names(data["parameter_names"])
    base_values = np.asarray(data["xparam1"], dtype=float).reshape(-1)
    base = dict(zip(base_names, base_values))
    values: list[float] = []
    source_by_name: dict[str, str] = {}
    for name in active_order:
        if name in base:
            values.append(float(base[name]))
            source_by_name[name] = "d58m_source_pac_base_mode"
        elif name == restored_name:
            values.append(float(START_VALUES[name]))
            source_by_name[name] = "declared_restored_start_value"
        else:
            raise RuntimeError(f"no start value for active parameter {name}")
    sio.savemat(
        out,
        {
            "xparam1": np.asarray(values, dtype=float).reshape(-1, 1),
            "parameter_names": np.asarray(active_order, dtype=object).reshape(-1, 1),
        },
    )
    return {
        "active_parameter_count": len(active_order),
        "restored_name": restored_name,
        "restored_start_value": START_VALUES[restored_name],
        "active_order": active_order,
        "source_by_name": source_by_name,
    }


def build_variant(name: str) -> dict[str, Any]:
    variant_id = SHORT_IDS[name]
    source_mod = LOCAL / f"{BASE_ID}.mod"
    variant_mod = LOCAL / f"{variant_id}.mod"
    start_mode = LOCAL / f"{variant_id}_start_mode.mat"

    text = source_mod.read_text(encoding="utf-8").replace(BASE_ID, variant_id)
    text = restore_estimated_row(text, name)
    text = replace_estimation(text, variant_id)
    variant_mod.write_text(text, encoding="utf-8")
    active_order = active_order_from_mod(text)
    start_manifest = write_start_mode(active_order, name, start_mode)
    manifest = {
        "variant_id": variant_id,
        "source_id": BASE_ID,
        "restore_active": name,
        "restore_row": RESTORE_ROWS[name],
        "start_value": START_VALUES[name],
        "source_mod": str(source_mod.relative_to(ROOT)),
        "variant_mod": str(variant_mod.relative_to(ROOT)),
        "base_mode": str(BASE_MODE.relative_to(ROOT)),
        "variant_start_mode": str(start_mode.relative_to(ROOT)),
        "start_manifest": start_manifest,
        "source_mod_sha256": sha256(source_mod),
        "variant_mod_sha256": sha256(variant_mod),
        "variant_start_mode_sha256": sha256(start_mode),
        "non_claim": "D58-N one-at-a-time active retest only; no posterior/convergence/final BGS claim.",
    }
    (RUN / f"{variant_id}_manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n",
        encoding="utf-8",
    )
    rows = ["field\tvalue"] + [f"{key}\t{value}" for key, value in manifest.items()]
    (RUN / f"{variant_id}_manifest.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
    return manifest


def main() -> None:
    RUN.mkdir(parents=True, exist_ok=True)
    manifests = [build_variant(name) for name in ["phi_y", "LEV", "rho_g", "theta", "lamb_cbl", "pac"]]
    progress = PACKAGE / "progress_ledger.md"
    progress.write_text(
        progress.read_text(encoding="utf-8")
        + "| 2026-06-21 build | Built D58-N source-pac one-at-a-time active retest variants. | `run/d58n_*_manifest.*` | completed |\n",
        encoding="utf-8",
    )
    print(json.dumps({"variants": [item["variant_id"] for item in manifests]}, indent=2))


if __name__ == "__main__":
    main()

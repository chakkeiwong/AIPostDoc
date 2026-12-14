#!/usr/bin/env python3
"""Build D61 joint source-rho_z/rho_w variants."""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path


PACKAGE = Path(__file__).resolve().parents[1]
RUN = PACKAGE / "run"
BUILDER = RUN / "d61_build_source_phiy_policy_variants.py"


def load_builder():
    spec = importlib.util.spec_from_file_location("d61_phiy_builder", BUILDER)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load D61 source-phi_y builder")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["d61_phiy_builder"] = mod
    spec.loader.exec_module(mod)
    return mod


def main() -> None:
    mod = load_builder()
    mod.copy_baselines()
    variants = [
        mod.VariantSpec(
            variant_id="d61c_lev_sb_phiy_rw_rzfix",
            purpose="Active LEV with joint source rho_w/rho_z support after D61-B migrated to rho_z.",
            restore_active=("LEV",),
            fixed_assignments={
                "mean_term_spread": 0.1975,
                "theta": 0.95,
                "phi_y": 0.125,
                "rho_w": 0.7,
                "rho_z": 0.7,
            },
            start_overrides={"LEV": 2.0},
        ),
        mod.VariantSpec(
            variant_id="d61c_lcbl_sb_phiy_rw_rzfix",
            purpose="Active lamb_cbl with joint source rho_w/rho_z support after D61-B migrated to rho_z.",
            restore_active=("lamb_cbl",),
            fixed_assignments={
                "mean_term_spread": 0.1975,
                "LEV": 2.0,
                "theta": 0.95,
                "phi_y": 0.125,
                "rho_w": 0.7,
                "rho_z": 0.7,
            },
            start_overrides={"lamb_cbl": 2.0},
        ),
        mod.VariantSpec(
            variant_id="d61c_phiy_active_sbri_rw_rzfix",
            purpose="Active phi_y with source rho_i plus joint source rho_w/rho_z support after D61-B migrated to rho_z.",
            restore_active=("phi_y",),
            fixed_assignments={
                "mean_term_spread": 0.1975,
                "LEV": 2.0,
                "theta": 0.95,
                "rho_i": 0.5,
                "rho_w": 0.7,
                "rho_z": 0.7,
            },
            start_overrides={"phi_y": 0.125},
        ),
    ]
    manifests = [mod.build_variant(item) for item in variants]
    summary = {
        "node": "D61 Node 003 joint source rho_z/rho_w support",
        "variants": [item["variant_id"] for item in manifests],
        "diagnostic_question": "Does joint source rho_z/rho_w support repair the D61-B migration fronts?",
        "stop_rule": "If failures migrate to another persistence row, stop persistence fixing and classify PI support decision.",
        "non_claim": "Build only; runtime diagnostics decide finite/PD or blocker status.",
    }
    (RUN / "d61c_joint_rhoz_rhow_variant_set.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    progress = PACKAGE / "progress_ledger.md"
    progress.write_text(
        progress.read_text(encoding="utf-8")
        + "| 2026-06-22 build | Built D61 Node 003 joint source-rho_z/rho_w variants. | `run/d61c_joint_rhoz_rhow_variant_set.json`; `run/d61c_*_manifest.*` | completed |\n",
        encoding="utf-8",
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

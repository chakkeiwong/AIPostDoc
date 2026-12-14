#!/usr/bin/env python3
"""Build D60 Node 003 row-migration variants."""

from __future__ import annotations

import json
import sys
from pathlib import Path


PACKAGE = Path(__file__).resolve().parents[1]
RUN = PACKAGE / "run"
BUILDER = RUN / "d60_build_initial_variants.py"


def main() -> None:
    # Reuse the initial builder utilities by importing after ensuring package path.
    import importlib.util

    spec = importlib.util.spec_from_file_location("d60_initial", BUILDER)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load D60 initial builder")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["d60_initial"] = mod
    spec.loader.exec_module(mod)

    mod.copy_baselines()
    variants = [
        mod.VariantSpec(
            variant_id="d60c_lev_rzfm_tfm_m4cov",
            node_card="node_cards/d60_node_003_hessian_row_migration.md",
            purpose="Active LEV with rho_z fixed at D59F mode and mean_term_spread fixed at D59F mode after row migration to term spread.",
            restore_active=("LEV",),
            fixed_assignments={"rho_z": 0.9195053741480026, "mean_term_spread": 0.9503638092399921},
            start_overrides={"LEV": 2.0},
        ),
        mod.VariantSpec(
            variant_id="d60c_lev_rzsrc_rwsrc_m4cov",
            node_card="node_cards/d60_node_003_hessian_row_migration.md",
            purpose="Active LEV with source rho_z and source rho_w fixed after row migration to rho_w.",
            restore_active=("LEV",),
            fixed_assignments={"rho_z": 0.7, "rho_w": 0.7},
            start_overrides={"LEV": 2.0},
        ),
        mod.VariantSpec(
            variant_id="d60c_pac_risrc_rb2src_m4cov",
            node_card="node_cards/d60_node_003_hessian_row_migration.md",
            purpose="Active pac with source rho_i and source rootb2 fixed after row migration to rootb2.",
            restore_active=("pac",),
            fixed_assignments={"rho_i": 0.5, "rootb2": 0.55},
            start_overrides={"pac": 1.0},
        ),
    ]
    manifests = [mod.build_variant(item) for item in variants]
    summary = {
        "node": "D60 Node 003 row migration",
        "variants": [item["variant_id"] for item in manifests],
        "non_claim": "Build only; runtime diagnostics decide finite/PD or blocker status.",
    }
    (RUN / "d60c_row_migration_variant_set.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    progress = PACKAGE / "progress_ledger.md"
    progress.write_text(
        progress.read_text(encoding="utf-8")
        + "| 2026-06-21 build | Built D60 Node 003 row-migration variants. | `run/d60c_row_migration_variant_set.json`; `run/d60c_*_manifest.*` | completed |\n",
        encoding="utf-8",
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

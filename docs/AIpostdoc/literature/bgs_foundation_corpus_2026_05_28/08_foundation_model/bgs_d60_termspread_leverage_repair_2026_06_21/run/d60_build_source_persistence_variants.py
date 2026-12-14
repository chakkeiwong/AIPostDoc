#!/usr/bin/env python3
"""Build D60 Node 005 source-persistence support variants."""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path


PACKAGE = Path(__file__).resolve().parents[1]
RUN = PACKAGE / "run"
BUILDER = RUN / "d60_build_initial_variants.py"


def load_builder():
    spec = importlib.util.spec_from_file_location("d60_initial", BUILDER)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load D60 initial builder")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["d60_initial"] = mod
    spec.loader.exec_module(mod)
    return mod


def main() -> None:
    mod = load_builder()
    mod.copy_baselines()
    variants = [
        mod.VariantSpec(
            variant_id="d60e_lev_sbrz",
            node_card="node_cards/d60_node_005_source_persistence_support.md",
            purpose=(
                "Active LEV with source banker support and source rho_z after "
                "D60-D localized active-LEV failure to a full rho_z Hessian row."
            ),
            restore_active=("LEV",),
            fixed_assignments={"mean_term_spread": 0.1975, "theta": 0.95, "rho_z": 0.7},
            start_overrides={"LEV": 2.0},
        ),
        mod.VariantSpec(
            variant_id="d60e_lcbl_sbrz",
            node_card="node_cards/d60_node_005_source_persistence_support.md",
            purpose=(
                "Active lamb_cbl with source banker support and source rho_z after "
                "D60-D localized active-CBL failure to a full rho_z Hessian row."
            ),
            restore_active=("lamb_cbl",),
            fixed_assignments={"mean_term_spread": 0.1975, "LEV": 2.0, "theta": 0.95, "rho_z": 0.7},
            start_overrides={"lamb_cbl": 2.0},
        ),
    ]
    manifests = [mod.build_variant(item) for item in variants]
    summary = {
        "node": "D60 Node 005 source-persistence support",
        "variants": [item["variant_id"] for item in manifests],
        "diagnostic_question": (
            "Does source rho_z support repair the repeated D60-D full-row failure "
            "for active LEV and active lamb_cbl?"
        ),
        "non_claim": "Build only; runtime diagnostics decide finite/PD or blocker status.",
    }
    (RUN / "d60e_source_persistence_variant_set.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    progress = PACKAGE / "progress_ledger.md"
    progress.write_text(
        progress.read_text(encoding="utf-8")
        + "| 2026-06-22 build | Built D60 Node 005 source-persistence support variants. | `run/d60e_source_persistence_variant_set.json`; `run/d60e_*_manifest.*` | completed |\n",
        encoding="utf-8",
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

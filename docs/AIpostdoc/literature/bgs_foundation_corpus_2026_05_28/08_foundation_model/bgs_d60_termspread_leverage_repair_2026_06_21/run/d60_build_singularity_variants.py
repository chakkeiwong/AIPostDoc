#!/usr/bin/env python3
"""Build D60 Node 004 banker-SDF singularity variants."""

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
            variant_id="d60d_lev_sb",
            node_card="node_cards/d60_node_004_banker_sdf_singularity.md",
            purpose=(
                "Active LEV with source banker support: fix source mean_term_spread "
                "and theta to test whether leverage can be estimated away from the "
                "banker-SDF singularity frontier."
            ),
            restore_active=("LEV",),
            fixed_assignments={"mean_term_spread": 0.1975, "theta": 0.95},
            start_overrides={"LEV": 2.0},
        ),
        mod.VariantSpec(
            variant_id="d60d_theta_sb",
            node_card="node_cards/d60_node_004_banker_sdf_singularity.md",
            purpose=(
                "Active theta with source term-spread and source leverage support "
                "to test whether survival can move without forcing OM_den to zero."
            ),
            restore_active=("theta",),
            fixed_assignments={"mean_term_spread": 0.1975, "LEV": 2.0},
            start_overrides={"theta": 0.95},
        ),
        mod.VariantSpec(
            variant_id="d60d_lcbl_sb",
            node_card="node_cards/d60_node_004_banker_sdf_singularity.md",
            purpose=(
                "Active lamb_cbl with source banker support to test whether CBL "
                "failure is independent or amplified by near-singular OM/NU_CBL."
            ),
            restore_active=("lamb_cbl",),
            fixed_assignments={"mean_term_spread": 0.1975, "LEV": 2.0, "theta": 0.95},
            start_overrides={"lamb_cbl": 2.0},
        ),
    ]
    manifests = [mod.build_variant(item) for item in variants]
    summary = {
        "node": "D60 Node 004 banker SDF / new-bank-worth singularity",
        "variants": [item["variant_id"] for item in manifests],
        "diagnostic_question": (
            "Do source-supported banker steady-state restrictions move the active "
            "surfaces away from OM_den near zero, or do failures persist/migrate?"
        ),
        "non_claim": "Build only; runtime diagnostics decide finite/PD or blocker status.",
    }
    (RUN / "d60d_singularity_variant_set.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    progress = PACKAGE / "progress_ledger.md"
    progress.write_text(
        progress.read_text(encoding="utf-8")
        + "| 2026-06-22 build | Built D60 Node 004 banker-SDF singularity variants. | `run/d60d_singularity_variant_set.json`; `run/d60d_*_manifest.*` | completed |\n",
        encoding="utf-8",
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

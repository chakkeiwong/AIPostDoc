#!/usr/bin/env python3
"""Build D59 spread-start localization variants."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

import numpy as np
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PACKAGE = Path(__file__).resolve().parents[1]
LOCAL = PACKAGE / "local_inputs"
RUN = PACKAGE / "run"

BASES = {
    "spreadonly": {
        "mod": LOCAL / "d59d_spreadonly47_m4cov.mod",
        "mode": LOCAL / "d59d_spreadonly47_m4cov_start_mode.mat",
    },
    "termonly": {
        "mod": LOCAL / "d59d_termonly47_m4cov.mod",
        "mode": LOCAL / "d59d_termonly47_m4cov_start_mode.mat",
    },
}

VARIANTS = {
    "d59e_spreadonly_termsrc47_m4cov": {
        "base": "spreadonly",
        "old_id": "d59d_spreadonly47_m4cov",
        "start_overrides": {"mean_term_spread": 0.1975},
        "rationale": "source mean_spread fixed; active mean_term_spread starts at source value",
    },
    "d59e_spreadonly_termprior47_m4cov": {
        "base": "spreadonly",
        "old_id": "d59d_spreadonly47_m4cov",
        "start_overrides": {"mean_term_spread": 0.5},
        "rationale": "source mean_spread fixed; active mean_term_spread starts at prior mean",
    },
    "d59e_termonly_spreadsrc47_m4cov": {
        "base": "termonly",
        "old_id": "d59d_termonly47_m4cov",
        "start_overrides": {"mean_spread": 0.5739},
        "rationale": "source mean_term_spread fixed; active mean_spread starts at source value",
    },
    "d59e_termonly_spreadprior47_m4cov": {
        "base": "termonly",
        "old_id": "d59d_termonly47_m4cov",
        "start_overrides": {"mean_spread": 0.5},
        "rationale": "source mean_term_spread fixed; active mean_spread starts at prior mean",
    },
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


def load_start(path: Path) -> tuple[list[str], np.ndarray]:
    data = sio.loadmat(path)
    return mat_names(data["parameter_names"]), np.asarray(data["xparam1"], dtype=float).reshape(-1)


def write_start(base_mode: Path, out: Path, overrides: dict[str, float]) -> dict[str, Any]:
    names, values = load_start(base_mode)
    values = values.copy()
    before: dict[str, float] = {}
    for name, value in overrides.items():
        if name not in names:
            raise RuntimeError(f"start override {name!r} not present in active order")
        idx = names.index(name)
        before[name] = float(values[idx])
        values[idx] = float(value)
    sio.savemat(
        out,
        {
            "xparam1": values.reshape(-1, 1),
            "parameter_names": np.asarray(names, dtype=object).reshape(-1, 1),
        },
    )
    return {
        "parameter_count": len(names),
        "active_order": names,
        "start_before": before,
        "start_overrides": overrides,
    }


def build_variant(variant_id: str, spec: dict[str, Any]) -> dict[str, Any]:
    base = BASES[spec["base"]]
    old_id = spec["old_id"]
    text = base["mod"].read_text(encoding="utf-8")
    text = text.replace(old_id, variant_id)
    variant_mod = LOCAL / f"{variant_id}.mod"
    start_mode = LOCAL / f"{variant_id}_start_mode.mat"
    variant_mod.write_text(text, encoding="utf-8")
    mode_manifest = write_start(base["mode"], start_mode, spec["start_overrides"])
    manifest = {
        "variant_id": variant_id,
        "node_card": "node_cards/d59_node_007_spread_start_localization.md",
        "base_variant": old_id,
        "rationale": spec["rationale"],
        "start_mode": str(start_mode.relative_to(ROOT)),
        "mod": str(variant_mod.relative_to(ROOT)),
        "mode_manifest": mode_manifest,
        "base_mod_sha256": sha256(base["mod"]),
        "variant_mod_sha256": sha256(variant_mod),
        "base_start_sha256": sha256(base["mode"]),
        "variant_start_sha256": sha256(start_mode),
        "non_claim": "D59 spread-start localization diagnostic only; no posterior/convergence/final BGS claim.",
    }
    (RUN / f"{variant_id}_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    rows = ["field\tvalue"] + [f"{key}\t{value}" for key, value in manifest.items()]
    (RUN / f"{variant_id}_manifest.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
    return manifest


def append_progress() -> None:
    progress = PACKAGE / "progress_ledger.md"
    progress.write_text(
        progress.read_text(encoding="utf-8")
        + "| 2026-06-21 build | Built D59 Node 007 spread-start localization variants. | `run/d59e_*_manifest.*` | completed |\n",
        encoding="utf-8",
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--all", action="store_true")
    args = parser.parse_args()
    if not args.all:
        raise SystemExit("Use --all to build the reviewed D59 Node 007 variant set.")
    RUN.mkdir(parents=True, exist_ok=True)
    manifests = [build_variant(variant_id, spec) for variant_id, spec in VARIANTS.items()]
    summary = {
        "node": "D59 Node 007",
        "variants": [item["variant_id"] for item in manifests],
        "non_claim": "Build only; runtime diagnostics decide finite/PD or blocker status.",
    }
    (RUN / "d59e_spread_start_localization_variant_set.json").write_text(
        json.dumps(summary, indent=2) + "\n",
        encoding="utf-8",
    )
    append_progress()
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

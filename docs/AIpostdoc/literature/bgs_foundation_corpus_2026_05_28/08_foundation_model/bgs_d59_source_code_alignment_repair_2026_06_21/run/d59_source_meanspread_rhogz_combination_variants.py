#!/usr/bin/env python3
"""Build D59 source mean-spread plus source-rho_gz combination variants."""

from __future__ import annotations

import argparse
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

BASES = {
    "termsrc": {
        "mod": LOCAL / "d59e_spreadonly_termsrc47_m4cov.mod",
        "mode": LOCAL / "d59e_spreadonly_termsrc47_m4cov_start_mode.mat",
        "old_id": "d59e_spreadonly_termsrc47_m4cov",
    },
    "termprior": {
        "mod": LOCAL / "d59e_spreadonly_termprior47_m4cov.mod",
        "mode": LOCAL / "d59e_spreadonly_termprior47_m4cov_start_mode.mat",
        "old_id": "d59e_spreadonly_termprior47_m4cov",
    },
}

VARIANTS = {
    "d59f_spreadgz_termsrc46_m4cov": "termsrc",
    "d59f_spreadgz_termprior46_m4cov": "termprior",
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


def freeze_estimated_row(text: str, name: str, comment: str) -> str:
    lines = text.splitlines()
    for idx, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith(f"{name},"):
            lines[idx] = f"// {comment}: removed from estimated_params: {stripped}"
            return "\n".join(lines) + "\n"
    raise RuntimeError(f"estimated_params row not found for {name}")


def load_start(path: Path) -> tuple[list[str], np.ndarray]:
    data = sio.loadmat(path)
    return mat_names(data["parameter_names"]), np.asarray(data["xparam1"], dtype=float).reshape(-1)


def write_start(base_mode: Path, out: Path, dropped: str) -> dict[str, Any]:
    names, values = load_start(base_mode)
    kept_names: list[str] = []
    kept_values: list[float] = []
    dropped_value: float | None = None
    for name, value in zip(names, values):
        if name == dropped:
            dropped_value = float(value)
            continue
        kept_names.append(name)
        kept_values.append(float(value))
    if dropped_value is None:
        raise RuntimeError(f"dropped start value {dropped!r} not present")
    sio.savemat(
        out,
        {
            "xparam1": np.asarray(kept_values, dtype=float).reshape(-1, 1),
            "parameter_names": np.asarray(kept_names, dtype=object).reshape(-1, 1),
        },
    )
    return {
        "parameter_count": len(kept_names),
        "active_order": kept_names,
        "dropped_start": {dropped: dropped_value},
    }


def build_variant(variant_id: str, base_key: str) -> dict[str, Any]:
    base = BASES[base_key]
    text = base["mod"].read_text(encoding="utf-8")
    text = text.replace(base["old_id"], variant_id)
    text = set_assignment(text, "rho_gz", 0.01, "D59 Node 008 source-fixed value")
    text = freeze_estimated_row(text, "rho_gz", "D59 Node 008 source-fixed row")
    variant_mod = LOCAL / f"{variant_id}.mod"
    start_mode = LOCAL / f"{variant_id}_start_mode.mat"
    variant_mod.write_text(text, encoding="utf-8")
    mode_manifest = write_start(base["mode"], start_mode, "rho_gz")
    manifest = {
        "variant_id": variant_id,
        "node_card": "node_cards/d59_node_008_source_meanspread_rhogz_combination.md",
        "base_variant": base["old_id"],
        "fixed_rows": {"mean_spread": 0.5739, "rho_gz": 0.01},
        "active_companion": "mean_term_spread",
        "mod": str(variant_mod.relative_to(ROOT)),
        "start_mode": str(start_mode.relative_to(ROOT)),
        "mode_manifest": mode_manifest,
        "base_mod_sha256": sha256(base["mod"]),
        "variant_mod_sha256": sha256(variant_mod),
        "base_start_sha256": sha256(base["mode"]),
        "variant_start_sha256": sha256(start_mode),
        "non_claim": "D59 source mean-spread plus source-rho_gz combination diagnostic only; no posterior/convergence/final BGS claim.",
    }
    (RUN / f"{variant_id}_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    rows = ["field\tvalue"] + [f"{key}\t{value}" for key, value in manifest.items()]
    (RUN / f"{variant_id}_manifest.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
    return manifest


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--all", action="store_true")
    args = parser.parse_args()
    if not args.all:
        raise SystemExit("Use --all to build the reviewed D59 Node 008 variant set.")
    RUN.mkdir(parents=True, exist_ok=True)
    manifests = [build_variant(variant_id, base_key) for variant_id, base_key in VARIANTS.items()]
    summary = {
        "node": "D59 Node 008",
        "variants": [item["variant_id"] for item in manifests],
        "non_claim": "Build only; runtime diagnostics decide finite/PD or blocker status.",
    }
    (RUN / "d59f_source_meanspread_rhogz_combination_variant_set.json").write_text(
        json.dumps(summary, indent=2) + "\n",
        encoding="utf-8",
    )
    progress = PACKAGE / "progress_ledger.md"
    progress.write_text(
        progress.read_text(encoding="utf-8")
        + "| 2026-06-21 build | Built D59 Node 008 source mean-spread plus source-rho_gz combination variants. | `run/d59f_*_manifest.*` | completed |\n",
        encoding="utf-8",
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

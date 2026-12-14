#!/usr/bin/env python3
"""Inspect tiny D56F Metropolis mechanics outputs for finiteness only."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PACKAGE = Path(__file__).resolve().parents[1]


def finite_count(values: np.ndarray) -> str:
    return f"{int(np.isfinite(values).sum())}/{int(values.size)}"


def inspect_mat(path: Path) -> dict[str, object]:
    out: dict[str, object] = {
        "path": str(path.relative_to(ROOT)) if path.exists() else str(path),
        "present": path.exists(),
    }
    if not path.exists():
        return out
    data = sio.loadmat(path)
    keys = sorted(key for key in data if not key.startswith("__"))
    out["keys"] = keys
    for key in keys:
        value = np.asarray(data[key])
        if np.issubdtype(value.dtype, np.number):
            out[f"{key}_shape"] = list(value.shape)
            out[f"{key}_finite"] = finite_count(value)
    return out


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("model_dir")
    parser.add_argument("--label", required=True)
    args = parser.parse_args()

    model_dir = Path(args.model_dir)
    if not model_dir.is_absolute():
        model_dir = (PACKAGE / "local_inputs" / model_dir).resolve()
    metropolis = model_dir / "metropolis"
    output = model_dir / "Output"
    result = {
        "model_dir": str(model_dir.relative_to(ROOT)) if model_dir.exists() else str(model_dir),
        "model_dir_present": model_dir.exists(),
        "metropolis_files": sorted(path.name for path in metropolis.glob("*")) if metropolis.exists() else [],
        "output_files": sorted(path.name for path in output.glob("*")) if output.exists() else [],
        "chain": inspect_mat(metropolis / f"{model_dir.name}_mh1_blck1.mat"),
        "history": inspect_mat(metropolis / f"{model_dir.name}_mh_history_0.mat"),
        "mode": inspect_mat(output / f"{model_dir.name}_mh_mode.mat"),
        "non_claim": "Tiny MH mechanics finiteness only; no convergence, posterior validity, or BGS truth claim.",
    }
    json_path = PACKAGE / f"run/{args.label}_mh_mechanics_inspection.json"
    tsv_path = PACKAGE / f"run/{args.label}_mh_mechanics_inspection.tsv"
    json_path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    lines = ["field\tvalue"]
    for key, value in result.items():
        if isinstance(value, (dict, list)):
            value = json.dumps(value)
        lines.append(f"{key}\t{value}")
    tsv_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

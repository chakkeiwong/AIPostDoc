#!/usr/bin/env python3
"""Build a D56H package-local freeze variant from a saved mode file."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PACKAGE = Path(__file__).resolve().parents[1]
LOCAL = PACKAGE / "local_inputs"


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


def project_mode(src: Path, out: Path, drop_names: list[str]) -> dict[str, object]:
    data = sio.loadmat(src)
    names = mat_names(data["parameter_names"])
    xparam1 = np.asarray(data["xparam1"], dtype=float).reshape(-1, 1)
    dropped = []
    keep_indices = []
    for idx, name in enumerate(names):
        if name in drop_names:
            dropped.append({"parameter": name, "index_zero_based": idx, "value": float(xparam1[idx, 0])})
        else:
            keep_indices.append(idx)
    missing = sorted(set(drop_names) - {item["parameter"] for item in dropped})
    if missing:
        raise ValueError(f"drop names not found in mode file: {missing}")
    projected_xparam1 = xparam1[keep_indices, :]
    projected_names = np.asarray([names[idx] for idx in keep_indices], dtype=object).reshape(-1, 1)
    out.parent.mkdir(parents=True, exist_ok=True)
    sio.savemat(out, {"xparam1": projected_xparam1, "parameter_names": projected_names})
    return {
        "source_parameter_count": len(names),
        "projected_parameter_count": int(projected_xparam1.shape[0]),
        "dropped": dropped,
        "projected_names": [str(name) for name in projected_names.reshape(-1)],
    }


def freeze_assignment(text: str, name: str, value: float) -> str:
    marker = f"{name} = "
    start = text.find(marker)
    if start == -1:
        raise ValueError(f"could not find assignment for {name}")
    end = text.find(";", start)
    if end == -1:
        raise ValueError(f"could not find assignment terminator for {name}")
    old = text[start : end + 1]
    new = f"{name} = {value:.16g}; // D56H diagnostic freeze at previous saved-mode value"
    return text[:start] + new + text[end + 1 :]


def comment_estimated_param_row(text: str, name: str) -> str:
    lines = text.splitlines()
    for idx, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith(f"{name},") and not stripped.startswith("//"):
            lines[idx] = (
                f"// D56H diagnostic freeze: removed from estimated_params after Hessian localization: {stripped}"
            )
            return "\n".join(lines) + "\n"
    raise ValueError(f"could not find active estimated_params row for {name}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-mod", required=True)
    parser.add_argument("--base-mode", required=True)
    parser.add_argument("--variant-id", required=True)
    parser.add_argument("--drop", nargs="+", required=True)
    parser.add_argument("--data", default="BGS_est_data_d56h.csv")
    parser.add_argument("--manifest-label", required=True)
    args = parser.parse_args()

    base_mod = (PACKAGE / args.base_mod).resolve() if not Path(args.base_mod).is_absolute() else Path(args.base_mod)
    base_mode = (PACKAGE / args.base_mode).resolve() if not Path(args.base_mode).is_absolute() else Path(args.base_mode)
    variant_mod = LOCAL / f"{args.variant_id}.mod"
    start_mode = LOCAL / f"{args.variant_id}_start_mode.mat"
    projection = project_mode(base_mode, start_mode, args.drop)
    drop_values = {item["parameter"]: item["value"] for item in projection["dropped"]}

    text = base_mod.read_text(encoding="utf-8")
    old_stem = base_mod.stem
    text = text.replace(old_stem, args.variant_id)
    text = text.replace("mode_file='d56h_w49_freeze_phi_y_start_mode'", f"mode_file='{args.variant_id}_start_mode'")
    for name, value in drop_values.items():
        text = freeze_assignment(text, name, value)
        text = comment_estimated_param_row(text, name)
    text = text.replace(
        "// D56H phi_y-freeze covariance diagnostic:",
        f"// D56H {','.join(args.drop)}-freeze successor covariance diagnostic:\n// D56H phi_y-freeze covariance diagnostic:",
        1,
    )
    variant_mod.write_text(text, encoding="utf-8")

    row = {
        "variant_id": args.variant_id,
        "mod": str(variant_mod.relative_to(ROOT)),
        "data": str((LOCAL / args.data).relative_to(ROOT)),
        "start_mode": str(start_mode.relative_to(ROOT)),
        "base_mod": str(base_mod.relative_to(ROOT)),
        "base_mode": str(base_mode.relative_to(ROOT)),
        "drop_names": args.drop,
        "projection": projection,
        "base_mod_sha256": sha256(base_mod),
        "base_mode_sha256": sha256(base_mode),
        "variant_sha256": sha256(variant_mod),
        "start_mode_sha256": sha256(start_mode),
        "role": f"package-local freeze diagnostic dropping {','.join(args.drop)} from active covariance surface",
        "non_claim": "Diagnostic only; no production prior, posterior, convergence, equivalence, or final BGS model claim.",
    }
    json_path = PACKAGE / f"run/{args.manifest_label}.json"
    tsv_path = PACKAGE / f"run/{args.manifest_label}.tsv"
    json_path.write_text(json.dumps([row], indent=2) + "\n", encoding="utf-8")
    header = ["variant_id", "mod", "start_mode", "drop_names", "variant_sha256", "role", "non_claim"]
    tsv_path.write_text(
        "\t".join(header) + "\n" + "\t".join(json.dumps(row[key]) if isinstance(row[key], list) else str(row[key]) for key in header) + "\n",
        encoding="utf-8",
    )
    progress = PACKAGE / "progress_ledger.md"
    progress.write_text(
        progress.read_text(encoding="utf-8")
        + f"| 2026-06-21 build | Built package-local freeze successor `{args.variant_id}` dropping `{','.join(args.drop)}`. | `run/{args.manifest_label}.*` | completed |\n",
        encoding="utf-8",
    )
    print(json.dumps(row, indent=2))


if __name__ == "__main__":
    main()

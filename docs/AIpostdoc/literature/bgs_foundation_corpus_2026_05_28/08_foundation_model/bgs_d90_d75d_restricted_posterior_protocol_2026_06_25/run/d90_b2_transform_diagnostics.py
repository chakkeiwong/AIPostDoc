#!/usr/bin/env python3
"""D90 B2 source-transform diagnostics for failed posterior R-hat.

This script is read-only with respect to D90 chain artifacts. It checks whether
top offender roots are worse in primitive root coordinates than in the source
coordinates that actually enter the model equations.
"""

from __future__ import annotations

import csv
import json
import math
from pathlib import Path
from typing import Any

import numpy as np
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
STEM = "d900335_b2_d75d_j0p2"
CHAIN_DIR = LOCAL / STEM / "metropolis"
SOURCE_RESULT = RUN / "d90_d75d_restricted_posterior_protocol_result.json"
OUT_TSV = RUN / "d90_b2_transform_rhat_diagnostics.tsv"
WINDOW_TSV = RUN / "d90_b2_windowed_transform_rhat_diagnostics.tsv"
OUT_JSON = RUN / "d90_b2_transform_diagnostics_result.json"


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def load_mat(path: Path) -> dict[str, Any]:
    return {k: v for k, v in sio.loadmat(path).items() if not k.startswith("__")}


def split_arrays(chains: list[np.ndarray], drop_fraction: float) -> np.ndarray:
    splits: list[np.ndarray] = []
    for chain in chains:
        start = int(math.floor(chain.shape[0] * drop_fraction))
        kept = chain[start:, :]
        half = kept.shape[0] // 2
        splits.append(kept[:half, :])
        splits.append(kept[-half:, :])
    n = min(split.shape[0] for split in splits)
    return np.stack([split[:n, :] for split in splits], axis=0)


def split_rhat(values: np.ndarray, drop_fraction: float = 0.3) -> float:
    splits = split_arrays([v.reshape(-1, 1) for v in values], drop_fraction)
    _, n, _ = splits.shape
    means = splits.mean(axis=1)
    within = splits.var(axis=1, ddof=1).mean(axis=0)
    between = n * means.var(axis=0, ddof=1)
    with np.errstate(divide="ignore", invalid="ignore"):
        var_hat = ((n - 1) / n) * within + between / n
        out = np.sqrt(var_hat / within)
    return float(out.reshape(-1)[0])


def ess_one(series: np.ndarray, max_lag: int = 200) -> float:
    x = np.asarray(series, dtype=float)
    x = x[np.isfinite(x)]
    n = x.size
    if n < 4:
        return math.nan
    x = x - np.mean(x)
    var = float(np.dot(x, x) / n)
    if not np.isfinite(var) or var <= 0:
        return math.nan
    total = 0.0
    for lag in range(1, min(max_lag, n - 1) + 1):
        ac = float(np.dot(x[:-lag], x[lag:]) / ((n - lag) * var))
        if not np.isfinite(ac) or ac <= 0:
            break
        total += ac
    tau = 1.0 + 2.0 * total
    return float(n / tau) if tau > 0 else math.nan


def chain_ess(values: np.ndarray) -> float:
    return float(np.nansum([ess_one(v) for v in values]))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    result = json.loads(SOURCE_RESULT.read_text(encoding="utf-8"))
    names = result["source_mode_names"]
    idx = {name: i for i, name in enumerate(names)}
    chains = [np.asarray(load_mat(path)["x2"], dtype=float) for path in sorted(CHAIN_DIR.glob(f"{STEM}_mh1_blck*.mat"))]
    if len(chains) != 4:
        raise RuntimeError(f"expected 4 B2 chains, found {len(chains)}")

    def col(name: str) -> np.ndarray:
        return np.stack([chain[:, idx[name]] for chain in chains], axis=0)

    primitive = {
        "rootb1": col("rootb1"),
        "rootb2": col("rootb2"),
        "rootk1": col("rootk1"),
        "rootk2": col("rootk2"),
        "rho_lk": col("rho_lk"),
        "e_lk": col("e_lk"),
        "phi_y": col("phi_y"),
        "LEV": col("LEV"),
        "pac": col("pac"),
    }
    transforms = {
        "rho_qe_b1=rootb1+rootb2": primitive["rootb1"] + primitive["rootb2"],
        "rho_qe_b2=-rootb1*rootb2": -primitive["rootb1"] * primitive["rootb2"],
        "rootb_sorted_low": np.minimum(primitive["rootb1"], primitive["rootb2"]),
        "rootb_sorted_high": np.maximum(primitive["rootb1"], primitive["rootb2"]),
        "rho_qe_k1=rootk1+rootk2": primitive["rootk1"] + primitive["rootk2"],
        "rho_qe_k2=-rootk1*rootk2": -primitive["rootk1"] * primitive["rootk2"],
        "lk_shock_loading=10*e_lk": 10.0 * primitive["e_lk"],
    }
    rows: list[dict[str, Any]] = []
    for group, items in [("primitive", primitive), ("source_transform", transforms)]:
        for name, values in items.items():
            rows.append(
                {
                    "group": group,
                    "quantity": name,
                    "split_rhat": split_rhat(values),
                    "ess": chain_ess(values),
                    "mean": float(np.mean(values)),
                    "sd": float(np.std(values, ddof=1)),
                    "min": float(np.min(values)),
                    "max": float(np.max(values)),
                }
            )
    write_tsv(OUT_TSV, rows, ["group", "quantity", "split_rhat", "ess", "mean", "sd", "min", "max"])

    window_rows: list[dict[str, Any]] = []
    watched = {
        **{name: primitive[name] for name in ["rootb1", "rootb2", "rho_lk", "e_lk", "phi_y", "LEV", "pac"]},
        **{name: transforms[name] for name in ["rho_qe_b1=rootb1+rootb2", "rho_qe_b2=-rootb1*rootb2"]},
    }
    for drop in [0.0, 0.1, 0.3, 0.5, 0.7]:
        for name, values in watched.items():
            window_rows.append(
                {
                    "drop_fraction": drop,
                    "quantity": name,
                    "split_rhat": split_rhat(values, drop),
                    "retained_per_chain": int(values.shape[1] - math.floor(values.shape[1] * drop)),
                }
            )
    write_tsv(WINDOW_TSV, window_rows, ["drop_fraction", "quantity", "split_rhat", "retained_per_chain"])

    by_name = {row["quantity"]: row for row in rows}
    verdict = (
        "D90_B2_ROOT_LABEL_SYMMETRY_SOURCE_TRANSFORM_STILL_BLOCKED"
        if by_name["rho_qe_b1=rootb1+rootb2"]["split_rhat"] > 1.1
        or by_name["rho_qe_b2=-rootb1*rootb2"]["split_rhat"] > 1.1
        else "D90_B2_ROOT_PRIMITIVE_LABEL_SWITCHING_NOMINATED"
    )
    OUT_JSON.write_text(
        json.dumps(
            {
                "phase": "D90",
                "stem": STEM,
                "chain_files": [rel(path) for path in sorted(CHAIN_DIR.glob(f"{STEM}_mh1_blck*.mat"))],
                "source_transform_contract": "BGS YAML uses rho_qe_b1=rootb1+rootb2 and rho_qe_b2=-rootb1*rootb2.",
                "verdict": verdict,
                "diagnostics_tsv": rel(OUT_TSV),
                "windowed_diagnostics_tsv": rel(WINDOW_TSV),
                "nonclaims": [
                    "diagnostic_only",
                    "no_source_edit",
                    "no_sampler_promotion",
                    "no_posterior_validity",
                    "no_final_bgs_truth",
                ],
            },
            indent=2,
            sort_keys=True,
        )
        + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()

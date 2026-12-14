#!/usr/bin/env python3
"""Inspect D125 HDF backends using actual HDF iteration metadata."""

from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any

import h5py
import numpy as np


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
OUTPUT = RUN / "output"
STATUS_JSON = RUN / "d125_partial_backend_status.json"
STATUS_TSV = RUN / "d125_partial_backend_status.tsv"


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def inspect_backend(path: Path) -> dict[str, Any]:
    row: dict[str, Any] = {"backend": rel(path), "status": "ERROR"}
    try:
        with h5py.File(path, "r") as handle:
            iteration = int(handle["mcmc"].attrs.get("iteration", 0))
            chain_shape = list(handle["mcmc/chain"].shape)
            log_prob = np.asarray(handle["mcmc/log_prob"][:iteration])
            accepted = np.asarray(handle["mcmc/accepted"][:iteration])
        row.update(
            {
                "status": "OK",
                "backend_iteration": iteration,
                "active_nsteps": iteration,
                "allocated_nsteps": chain_shape[0] if chain_shape else "",
                "nwalkers": chain_shape[1] if len(chain_shape) > 1 else "",
                "ndim": chain_shape[2] if len(chain_shape) > 2 else "",
                "log_prob_all_finite": bool(np.isfinite(log_prob).all()) if log_prob.size else False,
                "finite_log_prob_count": int(np.isfinite(log_prob).sum()),
                "log_prob_count": int(log_prob.size),
                "accepted_moves": int(np.asarray(accepted).sum()) if accepted.size else 0,
                "acceptance_fraction": float(np.asarray(accepted).sum() / max(1, log_prob.size)) if log_prob.size else 0.0,
                "log_prob_min": float(np.nanmin(log_prob)) if log_prob.size else "",
                "log_prob_q05": float(np.nanquantile(log_prob, 0.05)) if log_prob.size else "",
                "log_prob_q50": float(np.nanquantile(log_prob, 0.50)) if log_prob.size else "",
                "log_prob_q95": float(np.nanquantile(log_prob, 0.95)) if log_prob.size else "",
                "log_prob_max": float(np.nanmax(log_prob)) if log_prob.size else "",
            }
        )
    except Exception as exc:  # noqa: BLE001
        row.update({"error_type": type(exc).__name__, "error": str(exc)})
    return row


def main() -> None:
    rows = [inspect_backend(path) for path in sorted(OUTPUT.glob("*.h5"))]
    fields = [
        "backend",
        "status",
        "backend_iteration",
        "active_nsteps",
        "allocated_nsteps",
        "nwalkers",
        "ndim",
        "log_prob_all_finite",
        "finite_log_prob_count",
        "log_prob_count",
        "accepted_moves",
        "acceptance_fraction",
        "log_prob_min",
        "log_prob_q05",
        "log_prob_q50",
        "log_prob_q95",
        "log_prob_max",
        "error_type",
        "error",
    ]
    with STATUS_TSV.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    STATUS_JSON.write_text(
        json.dumps(
            {
                "phase": "D125 partial backend diagnostic",
                "nonclaim": "partial backend status does not establish posterior validity or D125 pass/fail",
                "backends": rows,
                "artifacts": {"status_tsv": rel(STATUS_TSV), "status_json": rel(STATUS_JSON)},
            },
            indent=2,
            sort_keys=True,
            default=str,
        )
        + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()

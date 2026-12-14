#!/usr/bin/env python3
"""Inspect D122 HDF backends using actual HDF iteration metadata."""

from __future__ import annotations

import csv
import json
import math
from pathlib import Path
from typing import Any

import h5py
import numpy as np


ROOT = Path(__file__).resolve().parents[7]
RUN = Path(__file__).resolve().parent
OUTPUT = RUN / "output"
STATUS_JSON = RUN / "d122_partial_backend_status.json"
STATUS_TSV = RUN / "d122_partial_backend_status.tsv"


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
            chain_full = np.asarray(handle["mcmc/chain"])
            log_prob_full = np.asarray(handle["mcmc/log_prob"])
            accepted_full = np.asarray(handle["mcmc/accepted"])
            active_nsteps = min(iteration, int(chain_full.shape[0]) if chain_full.ndim >= 1 else 0)
            chain = chain_full[:active_nsteps]
            log_prob = log_prob_full[:active_nsteps]
            accepted = accepted_full[:active_nsteps]
        finite_log = np.isfinite(log_prob)
        row.update(
            {
                "status": "OK",
                "backend_iteration": iteration,
                "active_nsteps": active_nsteps,
                "allocated_nsteps": int(chain_full.shape[0]) if chain_full.ndim >= 1 else 0,
                "nwalkers": int(chain.shape[1]) if chain.ndim >= 2 else 0,
                "ndim": int(chain.shape[2]) if chain.ndim >= 3 else 0,
                "log_prob_all_finite": bool(finite_log.all()) if log_prob.size else False,
                "finite_log_prob_count": int(finite_log.sum()),
                "log_prob_count": int(log_prob.size),
                "accepted_moves": int(np.asarray(accepted).sum()),
                "acceptance_fraction": float(np.asarray(accepted).sum() / max(1, log_prob.size)),
                "log_prob_min": float(np.nanmin(log_prob)) if log_prob.size else math.nan,
                "log_prob_q05": float(np.nanquantile(log_prob, 0.05)) if log_prob.size else math.nan,
                "log_prob_q50": float(np.nanquantile(log_prob, 0.50)) if log_prob.size else math.nan,
                "log_prob_q95": float(np.nanquantile(log_prob, 0.95)) if log_prob.size else math.nan,
                "log_prob_max": float(np.nanmax(log_prob)) if log_prob.size else math.nan,
            }
        )
    except Exception as exc:  # noqa: BLE001
        row["error_type"] = type(exc).__name__
        row["error"] = str(exc)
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
                "phase": "D122 partial backend diagnostic",
                "nonclaim": "partial backend status does not establish posterior validity or D122 pass/fail",
                "backends": rows,
                "artifacts": {"status_tsv": rel(STATUS_TSV), "status_json": rel(STATUS_JSON)},
            },
            indent=2,
            sort_keys=True,
        )
        + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()

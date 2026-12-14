#!/usr/bin/env python3
"""Repair D225 acceptance accounting from saved HDF backends."""

from __future__ import annotations

import csv
import json
from pathlib import Path

import h5py
import numpy as np


RUN = Path(__file__).resolve().parent
PKG = RUN.parent
SUMMARY = RUN / "d225_sample_mechanics_summary.tsv"
RESULT = RUN / "d225_multi_sample_generated_data_posterior_ladder_result.json"
REPAIR = RUN / "d225_acceptance_accounting_repair.json"
PHASE_RESULT = PKG / "d225_phase_result.md"
GAP_LEDGER = PKG / "d225_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d225.md"


def read_tsv(path: Path) -> tuple[list[dict[str, str]], list[str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        return list(reader), list(reader.fieldnames or [])


def write_tsv(path: Path, rows: list[dict[str, object]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    rows, fields = read_tsv(SUMMARY)
    if "accepted_moves" not in fields:
        idx = fields.index("all_log_prob_finite") + 1
        fields[idx:idx] = ["accepted_moves", "proposal_denominator"]
    repaired = []
    for row in rows:
        backend = Path(row["backend_path"])
        with h5py.File(backend, "r") as handle:
            accepted = np.asarray(handle["mcmc/accepted"])
            log_prob = np.asarray(handle["mcmc/log_prob"])
        accepted_moves = int(np.sum(accepted))
        denom = max((int(log_prob.shape[0]) - 1) * int(log_prob.shape[1]), 1)
        row["accepted_moves"] = accepted_moves
        row["proposal_denominator"] = denom
        row["acceptance_fraction"] = accepted_moves / denom
        repaired.append(
            {
                "seed": row["seed"],
                "accepted_moves": accepted_moves,
                "proposal_denominator": denom,
                "acceptance_fraction": accepted_moves / denom,
            }
        )
    write_tsv(SUMMARY, rows, fields)
    result = json.loads(RESULT.read_text(encoding="utf-8"))
    result["mean_acceptance_fraction"] = float(np.mean([float(row["acceptance_fraction"]) for row in rows]))
    result["acceptance_accounting_repaired"] = True
    result["acceptance_accounting_note"] = "HDF backend accepted stores accepted move counts per walker; fraction is accepted_moves/((steps-1)*walkers)."
    RESULT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    REPAIR.write_text(json.dumps({"repaired_rows": repaired, "result": str(RESULT), "summary": str(SUMMARY)}, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    mean_accept = result.get("mean_acceptance_fraction", "UNKNOWN")
    PHASE_RESULT.write_text(
        "# D225 Phase Result: Multi-Sample Generated-Data Posterior Ladder\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"{explanation}\n\n"
        f"Acceptance-accounting repair: the corrected mean tiny-rung acceptance fraction is `{mean_accept}`. "
        "The repair uses the saved HDF backends and changes only the reported fraction, not the finite-chain verdict.\n\n"
        "D225 is a bounded multi-sample posterior-mechanics ladder. It does not claim posterior convergence, publication-grade synthetic validation, final BGS truth, or committee readiness.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D225 Gap Ledger Update\n\n"
        f"Independent synthetic-data/known-truth blocker remains `{result.get('committee_validation_status', 'open')}`.\n\n"
        f"D225 verdict: `{verdict}`.\n\n"
        f"Acceptance-accounting repair: corrected mean tiny-rung acceptance fraction `{mean_accept}`.\n",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "# Senior PI Readout D225\n\n"
        f"D225 verdict: `{verdict}`.\n\n{explanation}\n\n"
        f"Corrected mean tiny-rung acceptance fraction: `{mean_accept}`.\n",
        encoding="utf-8",
    )
    print(json.dumps({"status": "repaired", "mean_acceptance_fraction": mean_accept, "rows": repaired}, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

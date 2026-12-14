#!/usr/bin/env python3
"""D182 bounded amplitude feasibility ladder."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import os
import platform
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"

PROBE = RUN / "d182_simulate_probe.py"
RESULT_JSON = RUN / "d182_synthetic_amplitude_feasibility_ladder_result.json"
ATTEMPTS_TSV = RUN / "d182_amplitude_attempts.tsv"
SUMMARY_TSV = RUN / "d182_scale_acceptance_summary.tsv"
PHASE_RESULT = PKG / "d182_phase_result.md"
READOUT = PKG / "senior_pi_readout_d182.md"
GAP_LEDGER = PKG / "d182_gap_ledger_update.md"
NODE_CARD = PKG / "node_cards/d182_node_001_synthetic_amplitude_feasibility.md"

SCALES = [1.0, 0.75, 0.5, 0.25, 0.2, 0.15, 0.125, 0.1]
SEEDS = [18201, 18202, 18203]
NOBS = 186


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def json_default(obj: Any) -> Any:
    if isinstance(obj, np.integer):
        return int(obj)
    if isinstance(obj, np.floating):
        return float(obj)
    if isinstance(obj, np.bool_):
        return bool(obj)
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    return str(obj)


def git_commit() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), check=False, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    return proc.stdout.strip() or "UNKNOWN"


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def run_logged(cmd: list[str], label: str, timeout_seconds: int) -> tuple[int, float]:
    LOGS.mkdir(parents=True, exist_ok=True)
    started = time.time()
    try:
        proc = subprocess.run(cmd, cwd=str(ROOT), capture_output=True, text=True, timeout=timeout_seconds, check=False)
        (LOGS / f"{label}_stdout.log").write_text(proc.stdout, encoding="utf-8")
        (LOGS / f"{label}_stderr.log").write_text(proc.stderr, encoding="utf-8")
        return proc.returncode, time.time() - started
    except subprocess.TimeoutExpired as exc:
        stdout = exc.stdout.decode() if isinstance(exc.stdout, bytes) else (exc.stdout or "")
        stderr = exc.stderr.decode() if isinstance(exc.stderr, bytes) else (exc.stderr or "")
        (LOGS / f"{label}_stdout.log").write_text(stdout, encoding="utf-8")
        (LOGS / f"{label}_stderr.log").write_text(stderr + "\nTIMEOUT_EXPIRED\n", encoding="utf-8")
        return 124, time.time() - started


def write_text_artifacts(result: dict[str, Any]) -> None:
    classification = result.get("classification", "UNKNOWN")
    explanation = result.get("classification_explanation", "")
    PHASE_RESULT.write_text(
        "# D182 Synthetic Amplitude Feasibility Ladder Phase Result\n\n"
        f"Date: 2026-06-29\n\nClassification: `{classification}`\n\n{explanation}\n\n"
        "D182 is a generation-feasibility ladder only. It is not posterior recovery or committee readiness.\n",
        encoding="utf-8",
    )
    READOUT.write_text(
        "# Senior PI Readout D182\n\n"
        f"Classification: `{classification}`.\n\n{explanation}\n\n"
        "Use D182 to decide whether the next synthetic protocol can move above the low-amplitude D173-D180 paths.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D182 Gap Ledger Update\n\n"
        f"Classification: `{classification}`.\n\n"
        "The synthetic known-truth blocker remains open pending recovery/posterior validation.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D182 Node 001: Synthetic Amplitude Feasibility\n\n"
        "Hypothesis: amplitudes above the D173-D180 low-amplitude scale may be feasible for a stronger synthetic recovery protocol.\n\n"
        f"Classification: `{classification}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D182",
        "objective": "bounded synthetic amplitude feasibility ladder",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": [
            "no_publication_grade_synthetic_recovery",
            "no_posterior_validity",
            "no_committee_submission_readiness",
            "no_final_bgs_truth",
            "no_paper_error_claim",
        ],
    }
    attempts: list[dict[str, Any]] = []
    summaries: list[dict[str, Any]] = []
    try:
        if not PROBE.exists():
            raise RuntimeError(f"missing probe script: {PROBE}")
        for scale in SCALES:
            accepted = 0
            for seed in SEEDS:
                label = f"d182_seed{seed}_n{NOBS}_scale{scale:g}".replace(".", "p")
                out_npz = LOCAL / f"{label}_arrays.npz"
                out_json = LOCAL / f"{label}_result.json"
                rc, seconds = run_logged(
                    [sys.executable, str(PROBE), str(seed), str(NOBS), str(scale), str(out_npz), str(out_json)],
                    f"{label}_probe",
                    240,
                )
                probe = json.loads(out_json.read_text(encoding="utf-8")) if out_json.exists() else {
                    "status": "REJECT_NO_JSON",
                    "finite": False,
                    "flag_any": "UNKNOWN",
                    "error": f"returncode={rc}",
                }
                row = {
                    "seed": seed,
                    "nobs": NOBS,
                    "scale": scale,
                    "status": probe.get("status", "UNKNOWN"),
                    "finite": probe.get("finite", False),
                    "flag_any": probe.get("flag_any", "UNKNOWN"),
                    "returncode": rc,
                    "seconds": round(seconds, 3),
                    "max_abs_resid": probe.get("max_abs_resid", math.nan),
                    "max_abs_obs": probe.get("max_abs_obs", math.nan),
                    "error_type": probe.get("error_type", ""),
                    "error": probe.get("error", ""),
                    "npz_path": rel(out_npz),
                    "json_path": rel(out_json),
                }
                attempts.append(row)
                if row["status"] == "ACCEPT_FINITE_NONZERO" and rc == 0:
                    accepted += 1
            summaries.append(
                {
                    "scale": scale,
                    "accepted_count": accepted,
                    "tested_count": len(SEEDS),
                    "pass_at_least_two_seeds": accepted >= 2,
                }
            )
            if accepted >= 2 and scale > 0.1:
                # Enough to nominate a stronger synthetic protocol; lower scales
                # are no longer needed in this bounded frontier test.
                break
        write_tsv(
            ATTEMPTS_TSV,
            attempts,
            ["seed", "nobs", "scale", "status", "finite", "flag_any", "returncode", "seconds", "max_abs_resid", "max_abs_obs", "error_type", "error", "npz_path", "json_path"],
        )
        write_tsv(SUMMARY_TSV, summaries, ["scale", "accepted_count", "tested_count", "pass_at_least_two_seeds"])
        accepted_scales = [float(row["scale"]) for row in summaries if int(row["accepted_count"]) >= 2]
        highest = max(accepted_scales) if accepted_scales else math.nan
        full_scale = any(float(row["scale"]) == 1.0 and int(row["accepted_count"]) >= 2 for row in summaries)
        if full_scale:
            classification = "full_scale_generation_feasible"
            explanation = "Scale 1.0 produced finite no-flag paths for at least two seeds; this nominates a full-DGP recovery protocol."
        elif accepted_scales and highest > 0.1:
            classification = "intermediate_amplitude_feasible"
            explanation = f"Scale {highest:g} produced finite no-flag paths for at least two seeds, while higher tested scales did not; this nominates an intermediate-amplitude recovery protocol."
        elif accepted_scales:
            classification = "only_low_amplitude_feasible"
            explanation = "Only scale 0.1 produced finite no-flag paths for at least two seeds; full-DGP recovery remains blocked by higher-amplitude generation stability."
        else:
            classification = "generation_blocked_even_low_amplitude"
            explanation = "No tested scale produced finite no-flag paths for at least two seeds."
        result.update(
            {
                "classification": classification,
                "classification_explanation": explanation,
                "highest_accepted_scale_at_least_two_seeds": highest,
                "attempt_rows": attempts,
                "scale_summary": summaries,
                "artifacts": {
                    "attempts": rel(ATTEMPTS_TSV),
                    "scale_summary": rel(SUMMARY_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "senior_pi_readout": rel(READOUT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {"probe_sha256": sha256(PROBE)},
            }
        )
        return 0 if classification != "generation_blocked_even_low_amplitude" else 1
    except Exception as exc:  # noqa: BLE001
        result["classification"] = "amplitude_feasibility_blocked_with_exception"
        result["classification_explanation"] = f"{type(exc).__name__}: {exc}"
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_text_artifacts(result)
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())

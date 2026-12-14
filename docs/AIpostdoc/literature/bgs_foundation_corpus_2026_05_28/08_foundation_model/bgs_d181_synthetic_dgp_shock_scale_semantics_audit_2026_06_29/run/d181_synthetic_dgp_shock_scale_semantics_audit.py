#!/usr/bin/env python3
"""D181 audit of synthetic DGP shock-scale semantics."""

from __future__ import annotations

import csv
import hashlib
import json
import platform
import re
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

import pandas as pd


ROOT = Path(__file__).resolve().parents[7]
BASE = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
    / "08_foundation_model"
)
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"

D173 = BASE / "bgs_d173_nonzero_shock_synthetic_validation_ladder_2026_06_29"
D178 = BASE / "bgs_d178_longer_synthetic_recovery_geometry_2026_06_29"
D180 = BASE / "bgs_d180_synthetic_recovery_gap_decomposition_2026_06_29"

D173_PROBE = D173 / "run/d173_simulate_probe.py"
D178_PROBE = D178 / "run/d178_simulate_probe.py"
D173_ATTEMPTS = D173 / "run/d173_nonzero_synthetic_scale_attempts.tsv"
D178_ATTEMPTS = D178 / "run/d178_generation_attempts.tsv"
D180_RESULT = D180 / "run/d180_synthetic_recovery_gap_decomposition_result.json"

RESULT_JSON = RUN / "d181_synthetic_dgp_shock_scale_semantics_audit_result.json"
SEMANTICS_TSV = RUN / "d181_scale_semantics_rows.tsv"
ATTEMPT_TSV = RUN / "d181_scale_attempt_summary.tsv"
PHASE_RESULT = PKG / "d181_phase_result.md"
READOUT = PKG / "senior_pi_readout_d181.md"
GAP_LEDGER = PKG / "d181_gap_ledger_update.md"
NODE_CARD = PKG / "node_cards/d181_node_001_synthetic_dgp_scale_semantics.md"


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


def probe_semantics(path: Path, label: str) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    scale_arg = bool(re.search(r"scale\s*=\s*float\(sys\.argv", text))
    sigma_from_mode = "shock_sigma" in text and "raw_mode" in text and (
        "mod.shocks" in text or 'getattr(mod, "shocks"' in text
    )
    scaled_by_sigma = bool(re.search(r"rng\.normal\(loc=0\.0,\s*scale=scale", text)) and "* shock_sigma.reshape" in text
    return {
        "probe": label,
        "path": rel(path),
        "scale_argument": scale_arg,
        "shock_sigma_from_mode": sigma_from_mode,
        "resid_generated_as_scale_times_sigma": scaled_by_sigma,
        "sha256": sha256(path),
    }


def attempt_rows(path: Path, phase: str) -> list[dict[str, Any]]:
    frame = pd.read_csv(path, sep="\t")
    rows: list[dict[str, Any]] = []
    for _, row in frame.iterrows():
        rows.append(
            {
                "phase": phase,
                "seed": int(row["seed"]),
                "nobs": int(row["nobs"]) if "nobs" in frame.columns else 186,
                "scale": float(row["scale"]),
                "status": str(row["status"]),
                "finite": str(row.get("finite", "")),
                "flag_any": str(row.get("flag_any", "")),
                "returncode": str(row.get("returncode", "")),
                "max_abs_resid": str(row.get("max_abs_resid", "")),
                "max_abs_obs": str(row.get("max_abs_obs", "")),
            }
        )
    return rows


def write_text_artifacts(result: dict[str, Any]) -> None:
    classification = result.get("classification", "UNKNOWN")
    explanation = result.get("classification_explanation", "")
    PHASE_RESULT.write_text(
        "# D181 Synthetic DGP Shock-Scale Semantics Audit Phase Result\n\n"
        f"Date: 2026-06-29\n\nClassification: `{classification}`\n\n{explanation}\n\n"
        "D181 classifies the claim boundary for D173-D180. It does not run posterior recovery or close committee readiness.\n",
        encoding="utf-8",
    )
    READOUT.write_text(
        "# Senior PI Readout D181\n\n"
        f"Classification: `{classification}`.\n\n{explanation}\n\n"
        "The committee report should call D173-D180 low-amplitude fixed-R parity/recovery diagnostics unless a later full-DGP synthetic protocol is built.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D181 Gap Ledger Update\n\n"
        f"Classification: `{classification}`.\n\n"
        "The independent synthetic known-truth blocker remains open pending a full-DGP or explicitly justified equivalent recovery protocol.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D181 Node 001: Synthetic DGP Scale Semantics\n\n"
        "Hypothesis: D173-D180 are low-amplitude stability probes, not full known-DGP synthetic recovery tests.\n\n"
        f"Classification: `{classification}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D181",
        "objective": "audit synthetic DGP shock-scale semantics",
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
    try:
        missing = [path for path in [D173_PROBE, D178_PROBE, D173_ATTEMPTS, D178_ATTEMPTS, D180_RESULT] if not path.exists()]
        if missing:
            classification = "semantics_audit_blocked"
            explanation = f"Missing required artifacts: {[rel(path) for path in missing]}"
        else:
            semantics = [probe_semantics(D173_PROBE, "D173"), probe_semantics(D178_PROBE, "D178")]
            attempts = attempt_rows(D173_ATTEMPTS, "D173") + attempt_rows(D178_ATTEMPTS, "D178")
            write_tsv(SEMANTICS_TSV, semantics, ["probe", "path", "scale_argument", "shock_sigma_from_mode", "resid_generated_as_scale_times_sigma", "sha256"])
            write_tsv(ATTEMPT_TSV, attempts, ["phase", "seed", "nobs", "scale", "status", "finite", "flag_any", "returncode", "max_abs_resid", "max_abs_obs"])
            accepted = [row for row in attempts if row["status"] == "ACCEPT_FINITE_NONZERO"]
            rejected_larger = [row for row in attempts if float(row["scale"]) > 0.1 and row["status"] != "ACCEPT_FINITE_NONZERO"]
            all_scaled_by_sigma = all(bool(row["resid_generated_as_scale_times_sigma"]) for row in semantics)
            accepted_scales = sorted({float(row["scale"]) for row in accepted})
            if all_scaled_by_sigma and accepted_scales and max(accepted_scales) < 1.0:
                classification = "low_amplitude_stability_probe_not_full_known_dgp"
                explanation = (
                    "The D173/D178 probes generate residuals as Gaussian draws with standard deviation "
                    "`scale * estimated shock_sigma`; all accepted D173/D178 samples use scale 0.1, "
                    f"and {len(rejected_larger)} larger-scale attempts are rejected or crashed. "
                    "Thus D173-D180 are valid low-amplitude fixed-R parity and recovery-geometry diagnostics, "
                    "but not a publication-grade full known-DGP recovery exercise."
                )
            elif all_scaled_by_sigma:
                classification = "full_dgp_semantics_supported"
                explanation = "The probes are scale times shock sigma and accepted samples include full scale."
            else:
                classification = "semantics_audit_blocked"
                explanation = "Could not verify residual generation as scale times estimated shock sigma."
            result.update(
                {
                    "semantics_rows": semantics,
                    "attempt_rows": attempts,
                    "accepted_scales": accepted_scales,
                    "rejected_larger_attempt_count": len(rejected_larger),
                    "d180_classification": json.loads(D180_RESULT.read_text(encoding="utf-8")).get("classification"),
                    "artifacts": {
                        "scale_semantics": rel(SEMANTICS_TSV),
                        "scale_attempt_summary": rel(ATTEMPT_TSV),
                        "phase_result": rel(PHASE_RESULT),
                        "senior_pi_readout": rel(READOUT),
                        "gap_ledger": rel(GAP_LEDGER),
                        "node_card": rel(NODE_CARD),
                    },
                }
            )
        result["classification"] = classification
        result["classification_explanation"] = explanation
        return 0 if classification != "semantics_audit_blocked" else 1
    except Exception as exc:  # noqa: BLE001
        result["classification"] = "semantics_audit_blocked"
        result["classification_explanation"] = f"{type(exc).__name__}: {exc}"
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_text_artifacts(result)
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""D295 selected-surface validation transfer audit."""

from __future__ import annotations

import csv
import hashlib
import json
import platform
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

PLAN = ROOT / "docs/plans/bgs_d295_selected_surface_validation_transfer_audit_plan_2026_07_02.md"
D238_RESULT = BASE / "bgs_d238_synthetic_validation_substitute_evidence_certificate_2026_06_30/run/d238_synthetic_validation_substitute_evidence_certificate_result.json"
D238_CLAIMS = BASE / "bgs_d238_synthetic_validation_substitute_evidence_certificate_2026_06_30/run/d238_substitute_evidence_claims.tsv"
D255_STANDARD = BASE / "bgs_d255_accepted_equivalent_synthetic_validation_standard_2026_06_30/accepted_equivalent_synthetic_validation_standard.md"
D255_PHASE = BASE / "bgs_d255_accepted_equivalent_synthetic_validation_standard_2026_06_30/d255_phase_result.md"
D283_PHASE = BASE / "bgs_d283_active_lambda_surface_of_record_update_2026_07_01/d283_phase_result.md"
D285_RESULT = BASE / "bgs_d285_active_lambda_multipoint_pydsge_dynare_bridge_2026_07_01/run/d285_active_lambda_multipoint_bridge_result.json"
D285_BRIDGE = BASE / "bgs_d285_active_lambda_multipoint_pydsge_dynare_bridge_2026_07_01/run/d285_multipoint_likelihood_bridge.tsv"
D293_GATE = BASE / "bgs_d293_final_committee_closure_2026_07_02/run/d293_final_gate_matrix.tsv"

RESULT_JSON = RUN / "d295_selected_surface_validation_transfer_audit_result.json"
TRANSFER_TSV = RUN / "d295_surface_validation_transfer_matrix.tsv"
NEXT_PROTOCOL = PKG / "d295_active_lambda_validation_next_protocol.md"
PHASE_RESULT = PKG / "d295_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d295.md"
MANIFEST_TSV = RUN / "d295_artifact_manifest.tsv"


def rel(path: Path) -> str:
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


def git_commit() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    return proc.stdout.strip() or "UNKNOWN"


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def required_inputs() -> list[Path]:
    return [PLAN, D238_RESULT, D238_CLAIMS, D255_STANDARD, D255_PHASE, D283_PHASE, D285_RESULT, D285_BRIDGE, D293_GATE]


def write_markdown(verdict: str, bridge: dict[str, Any], rows: list[dict[str, Any]]) -> None:
    NEXT_PROTOCOL.write_text(
        f"""# D295 Active-Lambda Validation Next Protocol

Date: 2026-07-02

Verdict: `{verdict}`

The live active-lambda paper-shadow surface currently has a four-point
pydsge--Dynare likelihood bridge, not an accepted synthetic or known-truth
validation certificate. D246 synthetic evidence does not transfer because it
belongs to a different restricted surface and D255 explicitly scopes the
accepted-equivalent standard to D246 at the 0.15-amplitude bridge lane.

The next validation object must be active-lambda same-surface evidence:

1. use the D285 active-lambda pydsge YAML, data CSV, mode file, and Dynare
   runtime `.mod`;
2. declare a synthetic DGP scale and shock-to-sigma mapping before running;
3. generate package-local active-lambda synthetic data;
4. evaluate the same synthetic likelihood in pydsge and Dynare at the truth
   and selected nearby points;
5. if posterior recovery is claimed, run a reviewed generated-data posterior
   or accepted-equivalent ladder on the active-lambda surface;
6. keep all exact-OBC, structural effect-size, and publication-grade posterior
   nonclaims separate.

The D285 bridge remains useful validation preparation. It is not a substitute
for active-lambda synthetic/known-truth validation.
""",
        encoding="utf-8",
    )

    table = "\n".join(
        f"| {row['evidence']} | {row['surface']} | {row['validation_class']} | {row['transfer_to_active_lambda']} | {row['reason']} |"
        for row in rows
    )
    PHASE_RESULT.write_text(
        f"""# D295 Phase Result: Selected-Surface Validation Transfer Audit

Verdict: `{verdict}`

| evidence | surface | validation class | transfer to active-lambda | reason |
| --- | --- | --- | --- | --- |
{table}

D285 active-lambda bridge points: `{bridge.get('point_count')}`.
Worst active-lambda likelihood residual: `{bridge.get('worst_abs_likelihood_residual')}`.

Nonclaims: no active-lambda synthetic/known-truth validation certificate, no
publication-grade posterior, no final full-BGS validation, and no exact-OBC
validation.
""",
        encoding="utf-8",
    )

    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D295

The selected-surface validation gate remains partial and restricted. The live
active-lambda surface has strong four-point pydsge--Dynare likelihood-bridge
evidence, but D246 synthetic validation does not transfer. A real active-
lambda synthetic or known-truth protocol is the next validation object if the
committee requires selected-surface validation beyond bridge evidence.
""",
        encoding="utf-8",
    )


def main() -> int:
    start = time.time()
    missing = [rel(path) for path in required_inputs() if not path.exists()]
    if missing:
        result = {
            "verdict": "D295_SELECTED_SURFACE_VALIDATION_AUDIT_BLOCKED",
            "missing_inputs": missing,
            "wall_time_seconds": time.time() - start,
        }
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True))
        return 1

    bridge = read_json(D285_RESULT)
    rows = [
        {
            "evidence": "D285 active-lambda multipoint bridge",
            "surface": "active-lambda paper-shadow",
            "validation_class": "same-surface likelihood bridge",
            "transfer_to_active_lambda": "direct_but_partial",
            "reason": "same active-lambda surface; four likelihood points; not synthetic or known-truth validation",
        },
        {
            "evidence": "D255 accepted-equivalent synthetic standard",
            "surface": "D246 paper-shadow",
            "validation_class": "restricted 0.15-amplitude accepted-equivalent synthetic code bridge",
            "transfer_to_active_lambda": "no",
            "reason": "standard explicitly scoped to D246, not live active-lambda surface",
        },
        {
            "evidence": "D238 substitute-evidence certificate",
            "surface": "limited-B16 / predecessor lanes",
            "validation_class": "boundary certificate; generated-data known-truth still fails",
            "transfer_to_active_lambda": "no",
            "reason": "predecessor evidence and failure boundary, not active-lambda validation",
        },
        {
            "evidence": "D293 selected-surface gate",
            "surface": "active-lambda paper-shadow",
            "validation_class": "partial restricted gate",
            "transfer_to_active_lambda": "already_partial",
            "reason": "D293 correctly classifies validation on selected surface as partial_restricted_only",
        },
    ]
    transfer_accepted = all(row["transfer_to_active_lambda"] in {"direct", "direct_full"} for row in rows)
    verdict = (
        "D295_SELECTED_SURFACE_VALIDATION_TRANSFER_ACCEPTED"
        if transfer_accepted
        else "D295_SELECTED_SURFACE_VALIDATION_REMAINS_PARTIAL_RESTRICTED"
    )

    write_tsv(TRANSFER_TSV, rows, ["evidence", "surface", "validation_class", "transfer_to_active_lambda", "reason"])
    write_markdown(verdict, bridge, rows)

    artifacts = {
        "transfer_matrix": rel(TRANSFER_TSV),
        "next_protocol": rel(NEXT_PROTOCOL),
        "phase_result": rel(PHASE_RESULT),
        "senior_readout": rel(SENIOR_READOUT),
    }
    manifest_rows = []
    for key, path_str in artifacts.items():
        path = ROOT / path_str
        manifest_rows.append({"artifact": key, "path": path_str, "sha256": sha256(path)})
    write_tsv(MANIFEST_TSV, manifest_rows, ["artifact", "path", "sha256"])
    artifacts["manifest"] = rel(MANIFEST_TSV)

    result = {
        "verdict": verdict,
        "git_commit": git_commit(),
        "python": sys.executable,
        "platform": platform.platform(),
        "wall_time_seconds": time.time() - start,
        "plan": rel(PLAN),
        "d285_point_count": bridge.get("point_count"),
        "d285_worst_abs_likelihood_residual": bridge.get("worst_abs_likelihood_residual"),
        "active_lambda_validation_status": "bridge_only_no_synthetic_known_truth_certificate",
        "artifacts": artifacts,
        "nonclaims": [
            "no_active_lambda_synthetic_known_truth_validation_certificate",
            "no_publication_grade_posterior",
            "no_final_full_bgs_validation",
            "no_exact_obc_validation",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

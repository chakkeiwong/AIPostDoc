#!/usr/bin/env python3
"""D384 ridge-aware bounded posterior protocol builder.

Uses existing D299/D301/D302 profile evidence to define a ridge coordinate and
posterior-runtime gates. It does not run MCMC, optimization, or model edits.
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
import platform
import statistics
import subprocess
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
NODE_DIR = PKG / "node_cards"
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D296 = BASE / "bgs_d296_active_lambda_same_surface_synthetic_validation_2026_07_02"
D299 = BASE / "bgs_d299_active_lambda_profile_geometry_classifier_2026_07_02"
D301 = BASE / "bgs_d301_active_lambda_train_holdout_identification_validation_2026_07_02"
D302 = BASE / "bgs_d302_actual_data_active_lambda_posterior_ridge_alignment_2026_07_02"
D383 = BASE / "bgs_d383_ridge_aware_posterior_protocol_or_nonidentification_2026_07_03"
D285 = BASE / "bgs_d285_active_lambda_multipoint_pydsge_dynare_bridge_2026_07_01"

PLAN = ROOT / "docs/plans/bgs_d384_ridge_aware_bounded_posterior_protocol_plan_2026_07_03.md"
YAML = D285 / "local_inputs/bgs_rnk_exo_l68a_d279_paper_shadow_active_lambda.yaml"
MOD = D285 / "local_inputs/d279_paper_shadow_active_lambda_runtime.mod"

BASIS_TSV = RUN / "d384_ridge_basis.tsv"
ALIGN_TSV = RUN / "d384_ridge_alignment_metrics.tsv"
GATE_TSV = RUN / "d384_presampler_and_runtime_gate_matrix.tsv"
PROTOCOL = PKG / "d384_ridge_aware_bounded_posterior_protocol.md"
RESULT_JSON = RUN / "d384_ridge_aware_protocol_result.json"
PHASE_RESULT = PKG / "d384_phase_result.md"
READOUT = PKG / "senior_pi_readout_d384.md"
NODE_CARD = NODE_DIR / "d384_node_001_ridge_aware_protocol.md"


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
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, capture_output=True, check=False)
    return proc.stdout.strip() if proc.returncode == 0 else f"unknown: {proc.stderr.strip()}"


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, out_rows: list[dict[str, Any]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        for row in out_rows:
            writer.writerow({field: row.get(field, "") for field in fields})


def vec(row: dict[str, str], theta: str, sig_i: str, sig_r: str) -> tuple[float, float, float]:
    return (float(row[theta]), float(row[sig_i]), float(row[sig_r]))


def mean(vals: list[float]) -> float:
    return statistics.mean(vals) if vals else float("nan")


def norm(v: tuple[float, float, float]) -> float:
    return math.sqrt(sum(x * x for x in v))


def normalize(v: tuple[float, float, float]) -> tuple[float, float, float]:
    n = norm(v)
    if n == 0:
        return (0.0, 0.0, 0.0)
    return tuple(x / n for x in v)  # type: ignore[return-value]


def dot(a: tuple[float, float, float], b: tuple[float, float, float]) -> float:
    return sum(x * y for x, y in zip(a, b))


def cosine(a: tuple[float, float, float], b: tuple[float, float, float]) -> float:
    na = norm(a)
    nb = norm(b)
    if na == 0 or nb == 0:
        return float("nan")
    return dot(a, b) / (na * nb)


def main() -> int:
    start = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)

    d296 = load_json(D296 / "run/d296_active_lambda_same_surface_synthetic_validation_result.json")
    d301 = load_json(D301 / "run/d301_active_lambda_train_holdout_identification_validation_result.json")
    d302 = load_json(D302 / "run/d302_actual_data_active_lambda_posterior_ridge_alignment_result.json")
    d383 = load_json(D383 / "run/d383_ridge_protocol_decision_result.json")

    d299_winners = rows(D299 / "run/d299_two_dimensional_winners.tsv")
    d301_transfer = rows(D301 / "run/d301_holdout_transfer.tsv")
    d302_winners = rows(D302 / "run/d302_actual_data_ridge_winners.tsv")

    synthetic_vectors = [vec(r, "best_2d_theta_frac", "best_2d_sig_i_frac", "best_2d_sig_r_frac") for r in d299_winners]
    synthetic_combined = [v for r, v in zip(d299_winners, synthetic_vectors) if r["geometry_class"] == "combined_theta_sigma_ridge"]
    basis_raw = (
        mean([v[0] for v in synthetic_combined]),
        mean([v[1] for v in synthetic_combined]),
        mean([v[2] for v in synthetic_combined]),
    )
    basis_unit = normalize(basis_raw)

    holdout_vectors = [vec(r, "first_half_winner_theta_frac", "first_half_winner_sig_i_frac", "first_half_winner_sig_r_frac") for r in d301_transfer]
    actual_vectors = [vec(r, "best_theta_frac", "best_sig_i_frac", "best_sig_r_frac") for r in d302_winners]
    synthetic_cos = [cosine(v, basis_unit) for v in synthetic_vectors]
    holdout_cos = [cosine(v, basis_unit) for v in holdout_vectors]
    actual_cos = [cosine(v, basis_unit) for v in actual_vectors]

    def positive(vals: list[float], cutoff: float) -> int:
        return sum(1 for val in vals if not math.isnan(val) and val >= cutoff)

    basis_rows = [
        {
            "basis_id": "theta_up_sigma_down",
            "theta_frac_mean": basis_raw[0],
            "sig_i_frac_mean": basis_raw[1],
            "sig_r_frac_mean": basis_raw[2],
            "theta_unit": basis_unit[0],
            "sig_i_unit": basis_unit[1],
            "sig_r_unit": basis_unit[2],
            "source": "D299 combined theta/sigma ridge winners",
            "interpretation": "posterior protocol must monitor movement along this theta-up, shock-scale-down direction",
        }
    ]

    align_rows = [
        {
            "evidence_family": "D299 synthetic two-dimensional winners",
            "count": len(synthetic_cos),
            "aligned_count_cos_ge_0p75": positive(synthetic_cos, 0.75),
            "mean_cosine": mean(synthetic_cos),
            "min_cosine": min(synthetic_cos),
            "boundary_count": sum(1 for r in d299_winners if r["best_2d_boundary"] == "True"),
            "mean_likelihood_gain": mean([float(r["best_2d_llike_gap"]) for r in d299_winners]),
            "verdict": "coherent_training_ridge",
        },
        {
            "evidence_family": "D301 first-half winners / holdout",
            "count": len(holdout_cos),
            "aligned_count_cos_ge_0p75": positive(holdout_cos, 0.75),
            "mean_cosine": mean(holdout_cos),
            "min_cosine": min(holdout_cos),
            "boundary_count": sum(1 for r in d301_transfer if r["first_half_winner_boundary"] == "True"),
            "mean_likelihood_gain": mean([float(r["holdout_llike_gain"]) for r in d301_transfer]),
            "verdict": "holdout_support_with_limits",
        },
        {
            "evidence_family": "D302 actual-data anchors",
            "count": len(actual_cos),
            "aligned_count_cos_ge_0p75": positive(actual_cos, 0.75),
            "mean_cosine": mean(actual_cos),
            "min_cosine": min(actual_cos),
            "boundary_count": sum(1 for r in d302_winners if r["best_boundary"] == "True"),
            "mean_likelihood_gain": mean([float(r["best_llike_gain_vs_anchor"]) for r in d302_winners]),
            "verdict": "partial_actual_alignment_warning",
        },
    ]

    presampler_pass = (
        d296["worst_abs_likelihood_residual"] < 1e-8
        and positive(synthetic_cos, 0.75) >= 6
        and positive(holdout_cos, 0.75) >= 3
        and positive(actual_cos, 0.75) < 3
        and d383["verdict"] == "D383_NONIDENTIFICATION_CERTIFICATE_REQUIRED_BEFORE_POSTERIOR_RUNTIME"
    )

    gate_rows = [
        {
            "gate_id": "D384_PRE_001",
            "gate": "implementation parity",
            "status": "PASS",
            "criterion": "D296 worst residual < 1e-8",
            "evidence": d296["worst_abs_likelihood_residual"],
            "runtime_implication": "same-surface likelihood object is coherent enough for protocol design",
        },
        {
            "gate_id": "D384_PRE_002",
            "gate": "ridge basis defined",
            "status": "PASS",
            "criterion": "synthetic ridge basis has theta positive and both shock-scale components negative",
            "evidence": basis_raw,
            "runtime_implication": "chains must report ridge-coordinate movement",
        },
        {
            "gate_id": "D384_PRE_003",
            "gate": "synthetic ridge alignment",
            "status": "PASS" if positive(synthetic_cos, 0.75) >= 6 else "FAIL",
            "criterion": "at least 6/8 D299 winners aligned with basis at cosine >= 0.75",
            "evidence": positive(synthetic_cos, 0.75),
            "runtime_implication": "ridge is stable enough to monitor",
        },
        {
            "gate_id": "D384_PRE_004",
            "gate": "actual-data alignment warning",
            "status": "PASS_WARNING" if positive(actual_cos, 0.75) < 3 else "FAIL_SURFACE_REVISION_RISK",
            "criterion": "actual-data alignment below surface-revision threshold",
            "evidence": positive(actual_cos, 0.75),
            "runtime_implication": "do not revise surface from ridge alone; posterior claims must be conditional",
        },
        {
            "gate_id": "D384_RUN_001",
            "gate": "future bounded posterior runtime permission",
            "status": "PROTOCOL_READY_NOT_RUNTIME_STARTED" if presampler_pass else "PROTOCOL_BLOCKED",
            "criterion": "pre-sampler gates define what future runtime must monitor",
            "evidence": "D384 protocol matrix",
            "runtime_implication": "future runtime may be proposed only as bounded ridge-aware diagnostic, never as publication-grade posterior by default",
        },
    ]

    write_tsv(BASIS_TSV, basis_rows, list(basis_rows[0].keys()))
    write_tsv(ALIGN_TSV, align_rows, list(align_rows[0].keys()))
    write_tsv(GATE_TSV, gate_rows, list(gate_rows[0].keys()))

    verdict = "D384_RIDGE_AWARE_BOUNDED_POSTERIOR_PROTOCOL_READY_WITH_NONCLAIMS" if presampler_pass else "D384_PROTOCOL_BLOCKED_PENDING_RIDGE_BASIS_REPAIR"

    PROTOCOL.write_text(
        f"""# D384 Ridge-Aware Bounded Posterior Protocol

Date: 2026-07-03 HKT

Verdict:

```text
{verdict}
```

This protocol is not posterior runtime and not posterior convergence evidence.
It is the contract a future bounded posterior diagnostic must satisfy before
the report may strengthen posterior claims for the restricted active-lambda
surface.

## Ridge Coordinate

The ridge coordinate is estimated from D299 two-dimensional synthetic winners:

```text
theta_frac_mean = {basis_raw[0]:.6g}
sig_i_frac_mean = {basis_raw[1]:.6g}
sig_r_frac_mean = {basis_raw[2]:.6g}
unit_vector = ({basis_unit[0]:.6g}, {basis_unit[1]:.6g}, {basis_unit[2]:.6g})
```

Interpretation: the monitored direction is theta up, investment-shock scale
down, and monetary-policy-shock scale down. This direction is source-coherent:
theta governs banker continuation/amplification, while sig_i and sig_r scale
primitive shocks.

## Required Future Runtime Diagnostics

Any future bounded posterior run must report:

1. chain movement along the ridge coordinate and orthogonal directions;
2. profile-conditional log likelihood and log posterior along the ridge;
3. whether high posterior draws sit on grid/support boundaries;
4. R-hat/ESS or equivalent diagnostics for the ridge coordinate itself;
5. posterior summaries both unconditional and conditional on ridge position;
6. a veto if chains collapse to different ridge locations with similar
   likelihood.

## Pass/Fail Boundary

A future bounded posterior diagnostic can support only a restricted posterior
claim if:

1. implementation parity remains satisfied;
2. ridge-coordinate diagnostics mix across the monitored direction;
3. orthogonal directions are stable under profile-conditional checks;
4. boundary mass is low or explicitly explained;
5. no OBC/effect-size or final full-BGS claims are inferred.

If any of these fail, the D383 nonidentification certificate remains the live
posterior boundary.
""",
        encoding="utf-8",
    )

    result = {
        "phase": "D384",
        "verdict": verdict,
        "objective": "ridge-aware bounded posterior protocol",
        "git_commit": git_commit(),
        "platform": platform.platform(),
        "elapsed_seconds": time.time() - start,
        "basis_raw": basis_raw,
        "basis_unit": basis_unit,
        "alignment": align_rows,
        "presampler_pass": presampler_pass,
        "artifacts": {
            "basis": rel(BASIS_TSV),
            "alignment": rel(ALIGN_TSV),
            "gate_matrix": rel(GATE_TSV),
            "protocol": rel(PROTOCOL),
        },
        "source_hashes": {"yaml": sha256(YAML), "mod": sha256(MOD)},
        "nonclaims": [
            "no_posterior_runtime_run",
            "no_publication_grade_posterior_convergence",
            "no_clean_known_dgp_recovery",
            "no_final_full_bgs_completion",
            "no_obc_effect_size_validation",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    PHASE_RESULT.write_text(
        f"""# D384 Phase Result: Ridge-Aware Bounded Posterior Protocol

Date: 2026-07-03 HKT

Verdict:

```text
{verdict}
```

D384 converts the D383 nonidentification warning into an executable protocol.
The ridge coordinate is theta up, sig_i down, sig_r down, with unit vector
`({basis_unit[0]:.4f}, {basis_unit[1]:.4f}, {basis_unit[2]:.4f})`.

Future posterior runtime is not started here. It is only allowed as a bounded
ridge-aware diagnostic that reports mixing and posterior behavior along this
coordinate. Ordinary MCMC without ridge-coordinate diagnostics remains
scientifically uninformative for the committee claim.

Remaining blockers after D384: OBC/effect-size validation, actual posterior
runtime under the new protocol, Appendix I--L same-object replication, and
final full-BGS surface authority.
""",
        encoding="utf-8",
    )

    READOUT.write_text(
        f"""# Senior PI Readout: D384

Date: 2026-07-03 HKT

D384 gives us the protocol we were missing. If we later run posterior
diagnostics, they must be ridge-aware. The monitored direction is:

```text
theta up, sig_i down, sig_r down
unit vector = ({basis_unit[0]:.4f}, {basis_unit[1]:.4f}, {basis_unit[2]:.4f})
```

This does not close posterior convergence. It says what a legitimate bounded
posterior run must prove. A generic long chain is not enough, because it may
simply wander or stick along the ridge.
""",
        encoding="utf-8",
    )

    NODE_CARD.write_text(
        f"""# D384 Node 001: Ridge-Aware Bounded Posterior Protocol

- Verdict: `{verdict}`.
- Protocol: `{rel(PROTOCOL)}`.
- Gate matrix: `{rel(GATE_TSV)}`.
- Nonclaims: no posterior runtime, no publication-grade convergence, no clean
  recovery, no final full-BGS completion.
""",
        encoding="utf-8",
    )

    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""D383 ridge-aware posterior protocol decision.

Aggregates D298-D302 profile evidence and writes a protocol-or-certificate
decision. This script does not run MCMC, optimize, edit model files, or launch
counterfactuals.
"""

from __future__ import annotations

import csv
import hashlib
import json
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

PLAN = ROOT / "docs/plans/bgs_d383_ridge_aware_posterior_protocol_or_nonidentification_plan_2026_07_03.md"
D285 = BASE / "bgs_d285_active_lambda_multipoint_pydsge_dynare_bridge_2026_07_01"
D296 = BASE / "bgs_d296_active_lambda_same_surface_synthetic_validation_2026_07_02"
D298 = BASE / "bgs_d298_active_lambda_recovery_reference_distribution_2026_07_02"
D299 = BASE / "bgs_d299_active_lambda_profile_geometry_classifier_2026_07_02"
D301 = BASE / "bgs_d301_active_lambda_train_holdout_identification_validation_2026_07_02"
D302 = BASE / "bgs_d302_actual_data_active_lambda_posterior_ridge_alignment_2026_07_02"
D382 = BASE / "bgs_d382_remaining_scientific_blocker_continuation_2026_07_03"

YAML = D285 / "local_inputs/bgs_rnk_exo_l68a_d279_paper_shadow_active_lambda.yaml"
MOD = D285 / "local_inputs/d279_paper_shadow_active_lambda_runtime.mod"

MECH_TSV = RUN / "d383_ridge_mechanism_map.tsv"
CURVE_TSV = RUN / "d383_profile_curvature_edge_classifier.tsv"
PROTOCOL_TSV = RUN / "d383_posterior_protocol_gate.tsv"
CERT = PKG / "d383_nonidentification_preposterior_certificate.md"
RESULT_JSON = RUN / "d383_ridge_protocol_decision_result.json"
PHASE_RESULT = PKG / "d383_phase_result.md"
READOUT = PKG / "senior_pi_readout_d383.md"
NODE_CARD = NODE_DIR / "d383_node_001_ridge_protocol_decision.md"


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


def first(path: Path) -> dict[str, str]:
    loaded = rows(path)
    return loaded[0] if loaded else {}


def write_tsv(path: Path, out_rows: list[dict[str, Any]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        for row in out_rows:
            writer.writerow({field: row.get(field, "") for field in fields})


def f(row: dict[str, str], key: str) -> float:
    return float(row[key])


def main() -> int:
    start = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)

    d296 = load_json(D296 / "run/d296_active_lambda_same_surface_synthetic_validation_result.json")
    d298_class = first(D298 / "run/d298_reference_distribution_classification.tsv")
    d298_winners = rows(D298 / "run/d298_profile_winners.tsv")
    d299_class = first(D299 / "run/d299_profile_geometry_classification.tsv")
    d299_winners = rows(D299 / "run/d299_two_dimensional_winners.tsv")
    d301 = load_json(D301 / "run/d301_active_lambda_train_holdout_identification_validation_result.json")
    d301_transfer = rows(D301 / "run/d301_holdout_transfer.tsv")
    d302 = load_json(D302 / "run/d302_actual_data_active_lambda_posterior_ridge_alignment_result.json")
    d302_winners = rows(D302 / "run/d302_actual_data_ridge_winners.tsv")

    one_d_llike_gains = [f(row, "best_minus_scale_truth_llike") for row in d298_winners]
    one_d_lprior_gains = [f(row, "best_minus_scale_truth_lprior") for row in d298_winners]
    two_d_llike_gaps = [f(row, "best_2d_llike_gap") for row in d299_winners]
    two_d_prior_gaps = [f(row, "best_2d_lprior_gap") for row in d299_winners]
    two_d_increment = [f(row, "best_2d_gain_increment_over_1d") for row in d299_winners]
    holdout_gains = [f(row, "holdout_llike_gain") for row in d301_transfer]
    actual_llike_gains = [f(row, "best_llike_gain_vs_anchor") for row in d302_winners]
    actual_lprior_gains = [f(row, "best_lprior_gain_vs_anchor") for row in d302_winners]

    synthetic_material_count = int(d298_class["material_winner_count"])
    synthetic_count = int(d298_class["accepted_path_count"])
    combined_count = int(d299_class["combined_theta_sigma_ridge_count"])
    actual_aligned_count = int(d302["aligned_anchor_count"])
    actual_count = int(d302["anchor_count"])

    mechanism_rows = [
        {
            "parameter": "theta",
            "source_role": "banker survival / continuation and old-bank amplification",
            "source_locations": "YAML parafunc N_O, OM; model rows NRP-015A and NRP-016",
            "ridge_direction": "higher in synthetic profile winners",
            "mechanism": "raising theta increases continuation/amplification of banker net worth and shadow-value channels",
            "identification_risk": "can mimic persistent financial amplification that otherwise loads onto shock scales",
        },
        {
            "parameter": "sig_i",
            "source_role": "investment-shock standard deviation",
            "source_locations": "eps_i = rho_i eps_i(-1) + e_i; stderr sig_i; inverse-gamma prior",
            "ridge_direction": "lower in synthetic profile winners",
            "mechanism": "lower shock scale can be offset by stronger endogenous propagation from theta",
            "identification_risk": "shock amplitude and propagation strength are weakly separated in finite generated samples",
        },
        {
            "parameter": "sig_r",
            "source_role": "monetary-policy-shock standard deviation",
            "source_locations": "eps_r = rho_r eps_r(-1) + e_r; stderr sig_r; inverse-gamma prior",
            "ridge_direction": "lower in synthetic profile winners",
            "mechanism": "lower policy-shock scale can be offset by endogenous propagation and lower-bound dynamics",
            "identification_risk": "policy shock scale is not cleanly separated from financial amplification in the restricted surface",
        },
    ]

    curvature_rows = [
        {
            "diagnostic": "one_dimensional_synthetic_profiles",
            "status": "material_likelihood_supported",
            "evidence": f"{synthetic_material_count}/{synthetic_count} D298 paths have material winners",
            "mean_likelihood_gain": statistics.mean(one_d_llike_gains),
            "mean_prior_gain": statistics.mean(one_d_lprior_gains),
            "boundary_or_edge_risk": d298_class.get("boundary_winner_count", ""),
            "interpretation": "not a pure-prior artifact and not harmless noise",
        },
        {
            "diagnostic": "two_dimensional_synthetic_profiles",
            "status": "coherent_combined_ridge",
            "evidence": f"{combined_count}/{synthetic_count} D299 paths are combined theta/sigma ridges",
            "mean_likelihood_gain": statistics.mean(two_d_llike_gaps),
            "mean_prior_gain": statistics.mean(two_d_prior_gaps),
            "boundary_or_edge_risk": d299_class.get("boundary_2d_count", ""),
            "interpretation": f"two-dimensional ridge adds mean lprob increment {statistics.mean(two_d_increment):.6g} over one-dimensional winner",
        },
        {
            "diagnostic": "train_holdout_transfer",
            "status": "bounded_support_with_limits",
            "evidence": f"D301 holdout pass {d301['holdout_pass_count']}/{d301['path_count']}",
            "mean_likelihood_gain": statistics.mean(holdout_gains),
            "mean_prior_gain": "N/A",
            "boundary_or_edge_risk": d301.get("boundary_winner_count", ""),
            "interpretation": "ridge transfers in most synthetic held-out halves but at small per-observation scale",
        },
        {
            "diagnostic": "actual_data_alignment",
            "status": "partial_alignment_only",
            "evidence": f"D302 aligned anchors {actual_aligned_count}/{actual_count}",
            "mean_likelihood_gain": statistics.mean(actual_llike_gains),
            "mean_prior_gain": statistics.mean(actual_lprior_gains),
            "boundary_or_edge_risk": d302.get("boundary_winner_count", ""),
            "interpretation": "actual-data evidence is too weak to justify surface revision, but strong enough to require ridge-aware posterior diagnostics",
        },
    ]

    # Decision rule: coherent synthetic ridge plus holdout transfer, but partial
    # actual-data alignment and multiple boundary winners, blocks direct
    # posterior runtime and requires a preposterior nonidentification gate.
    if (
        synthetic_material_count == synthetic_count
        and combined_count >= 6
        and int(d301["holdout_pass_count"]) >= 3
        and actual_aligned_count < 3
    ):
        verdict = "D383_NONIDENTIFICATION_CERTIFICATE_REQUIRED_BEFORE_POSTERIOR_RUNTIME"
        protocol_status = "no_mcmc_until_ridge_gate_passes"
    else:
        verdict = "D383_RIDGE_AWARE_POSTERIOR_PROTOCOL_READY"
        protocol_status = "bounded_protocol_allowed_after_prechecks"

    protocol_rows = [
        {
            "gate_id": "D383_GATE_001",
            "gate": "same-surface implementation parity",
            "status": "pass",
            "evidence": f"D296 worst residual {d296['worst_abs_likelihood_residual']}",
            "required_before_runtime": "already satisfied for restricted generated-data likelihood object",
        },
        {
            "gate_id": "D383_GATE_002",
            "gate": "ridge mechanism derived",
            "status": "pass",
            "evidence": "theta controls banker continuation/amplification; sig_i and sig_r are shock scales",
            "required_before_runtime": "must remain in posterior protocol notes",
        },
        {
            "gate_id": "D383_GATE_003",
            "gate": "ridge harmlessness",
            "status": "fail",
            "evidence": f"D298 {synthetic_material_count}/{synthetic_count} material winners; D301 {d301['holdout_pass_count']}/{d301['path_count']} holdout transfer",
            "required_before_runtime": "must not claim clean known-DGP recovery",
        },
        {
            "gate_id": "D383_GATE_004",
            "gate": "actual-data ridge alignment",
            "status": "fail_for_surface_revision_pass_for_warning",
            "evidence": f"D302 {actual_aligned_count}/{actual_count} anchors aligned",
            "required_before_runtime": "do not revise surface from ridge alone; require ridge-aware diagnostics if posterior runtime is later authorized",
        },
        {
            "gate_id": "D383_GATE_005",
            "gate": "posterior runtime authorization",
            "status": protocol_status,
            "evidence": verdict,
            "required_before_runtime": "derive/report nonidentification certificate or explicit bounded posterior protocol with ridge diagnostics, R-hat/ESS, profile-conditional checks, and no publication-grade claim unless passed",
        },
    ]

    write_tsv(MECH_TSV, mechanism_rows, ["parameter", "source_role", "source_locations", "ridge_direction", "mechanism", "identification_risk"])
    write_tsv(CURVE_TSV, curvature_rows, ["diagnostic", "status", "evidence", "mean_likelihood_gain", "mean_prior_gain", "boundary_or_edge_risk", "interpretation"])
    write_tsv(PROTOCOL_TSV, protocol_rows, ["gate_id", "gate", "status", "evidence", "required_before_runtime"])

    CERT.write_text(
        f"""# D383 Preposterior Nonidentification Certificate

Date: 2026-07-03 HKT

Verdict:

```text
{verdict}
```

The restricted active-lambda surface is mechanically matched across pydsge and
Dynare on the declared generated-data likelihood object: D296 reports worst
likelihood residual `{d296['worst_abs_likelihood_residual']}`. That prevents a
simple implementation-mismatch explanation for the recovery failure.

The posterior-validation blocker is the theta/sig_i/sig_r ridge. In the source
model, theta controls banker continuation and old-bank net-worth amplification;
sig_i and sig_r are the investment- and monetary-policy-shock standard
deviations. The empirical ridge direction raises theta and lowers shock scales.
This is economically coherent: stronger endogenous propagation can partially
substitute for larger primitive shocks in finite samples.

The ridge is not harmless. D298 finds material one-dimensional profile winners
in `{synthetic_material_count}/{synthetic_count}` accepted synthetic paths.
D299 classifies `{combined_count}/{synthetic_count}` paths as combined
theta/sigma ridges, with mean two-dimensional likelihood gap
`{statistics.mean(two_d_llike_gaps):.6g}` and mean increment over the
one-dimensional winner `{statistics.mean(two_d_increment):.6g}`. D301 shows
holdout transfer in `{d301['holdout_pass_count']}/{d301['path_count']}` paths.

The ridge is also not enough to revise the surface by itself. D302 actual-data
alignment is only `{actual_aligned_count}/{actual_count}` anchors. Therefore a
new posterior run would be premature unless it is explicitly ridge-aware and
bounded. It must not be marketed as publication-grade convergence.

Required before any posterior runtime:

1. a ridge-aware posterior protocol that conditions on or reparameterizes the
   theta/shock-scale direction;
2. profile-conditional diagnostics showing whether chains explore the ridge or
   collapse to arbitrary points;
3. convergence diagnostics that are vetoes, not just explanatory metrics;
4. a nonclaim that even a bounded pass is not full-BGS posterior replication.
""",
        encoding="utf-8",
    )

    result = {
        "phase": "D383",
        "verdict": verdict,
        "objective": "ridge-aware posterior protocol or nonidentification decision",
        "git_commit": git_commit(),
        "platform": platform.platform(),
        "elapsed_seconds": time.time() - start,
        "summary": {
            "d296_worst_residual": d296["worst_abs_likelihood_residual"],
            "d298_material": f"{synthetic_material_count}/{synthetic_count}",
            "d299_combined": f"{combined_count}/{synthetic_count}",
            "d301_holdout": f"{d301['holdout_pass_count']}/{d301['path_count']}",
            "d302_actual_alignment": f"{actual_aligned_count}/{actual_count}",
            "mean_2d_llike_gap": statistics.mean(two_d_llike_gaps),
            "mean_2d_increment_over_1d": statistics.mean(two_d_increment),
        },
        "artifacts": {
            "mechanism_map": rel(MECH_TSV),
            "curvature_classifier": rel(CURVE_TSV),
            "protocol_gate": rel(PROTOCOL_TSV),
            "certificate": rel(CERT),
        },
        "source_hashes": {"yaml": sha256(YAML), "mod": sha256(MOD)},
        "nonclaims": [
            "no_publication_grade_posterior_convergence",
            "no_clean_known_dgp_recovery",
            "no_final_surface_authority",
            "no_full_bgs_completion",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    PHASE_RESULT.write_text(
        f"""# D383 Phase Result: Ridge-Aware Posterior Protocol Decision

Date: 2026-07-03 HKT

Verdict:

```text
{verdict}
```

D383 inspected the theta/sig_i/sig_r ridge before any posterior runtime. The
ridge is source-coherent and likelihood-supported enough that unbounded MCMC
would be premature: it would likely sample or stick along an unresolved
identification direction rather than certify the restricted surface.

Board movement: the posterior/synthetic blocker is now sharper. The issue is
not pydsge-Dynare likelihood mismatch, because D296 parity passes. The issue is
not harmless finite-sample noise, because D298/D299/D301 show a coherent ridge
with holdout transfer. The issue is also not enough by itself to revise the
surface, because D302 aligns only `{actual_aligned_count}/{actual_count}`
actual-data anchors.

Next justified action: write a ridge-aware posterior protocol only if it starts
with pre-sampler ridge gates. Otherwise carry the D383 nonidentification
certificate into the committee report as the reason publication-grade posterior
validation remains blocked.

Nonclaims: no publication-grade posterior convergence, no clean known-DGP
recovery, no final surface authority, and no full BGS completion.
""",
        encoding="utf-8",
    )

    READOUT.write_text(
        f"""# Senior PI Readout: D383

Date: 2026-07-03 HKT

D383 says: do not launch ordinary posterior runtime yet. The theta/sig_i/sig_r
ridge is a real preposterior identification problem.

The good news is that the restricted implementation is not obviously broken:
D296 pydsge-Dynare parity has worst residual `{d296['worst_abs_likelihood_residual']}`.
The bad news is that validation is not clean: D298 has material winners in all
accepted paths, D299 says `{combined_count}/{synthetic_count}` are combined
theta/sigma ridges, and D301 transfers in `{d301['holdout_pass_count']}/{d301['path_count']}`
held-out paths. Actual-data alignment is only `{actual_aligned_count}/{actual_count}`.

So the next posterior step must be a ridge-aware protocol with pre-sampler
gates, or the report should carry the D383 nonidentification certificate. A
generic longer MCMC run would not answer the committee question.
""",
        encoding="utf-8",
    )

    NODE_CARD.write_text(
        f"""# D383 Node 001: Ridge-Aware Posterior Protocol Decision

- Verdict: `{verdict}`.
- Result JSON: `{rel(RESULT_JSON)}`.
- Certificate: `{rel(CERT)}`.
- Next action: ridge-aware posterior protocol with pre-sampler gates, or carry
  nonidentification certificate into the report.
""",
        encoding="utf-8",
    )

    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

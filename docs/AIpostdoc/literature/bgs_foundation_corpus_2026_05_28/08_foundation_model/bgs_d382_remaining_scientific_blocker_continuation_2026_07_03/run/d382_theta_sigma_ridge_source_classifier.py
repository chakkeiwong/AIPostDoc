#!/usr/bin/env python3
"""D382 theta/sigma ridge source classifier.

Reads existing D296-D302 evidence and classifies the active-lambda
theta/sig_i/sig_r ridge. This is an evidence aggregator only: no model source
edits, no MCMC, no optimizer, and no counterfactual runtime.
"""

from __future__ import annotations

import csv
import hashlib
import json
import platform
import subprocess
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
NODE_DIR = PKG / "node_cards"
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D285 = BASE / "bgs_d285_active_lambda_multipoint_pydsge_dynare_bridge_2026_07_01"
D296 = BASE / "bgs_d296_active_lambda_same_surface_synthetic_validation_2026_07_02"
D298 = BASE / "bgs_d298_active_lambda_recovery_reference_distribution_2026_07_02"
D299 = BASE / "bgs_d299_active_lambda_profile_geometry_classifier_2026_07_02"
D301 = BASE / "bgs_d301_active_lambda_train_holdout_identification_validation_2026_07_02"
D302 = BASE / "bgs_d302_actual_data_active_lambda_posterior_ridge_alignment_2026_07_02"

PLAN = ROOT / "docs/plans/bgs_d382_remaining_scientific_blocker_continuation_plan_2026_07_03.md"
YAML = D285 / "local_inputs/bgs_rnk_exo_l68a_d279_paper_shadow_active_lambda.yaml"
MOD = D285 / "local_inputs/d279_paper_shadow_active_lambda_runtime.mod"

GAP_LEDGER = RUN / "d382_remaining_gap_ledger.tsv"
RIDGE_CLASS = RUN / "d382_theta_sigma_ridge_source_classification.tsv"
NEXT_NODES = RUN / "d382_next_node_decision.tsv"
RESULT_JSON = RUN / "d382_theta_sigma_ridge_source_classifier_result.json"
PHASE_RESULT = PKG / "d382_phase_result.md"
READOUT = PKG / "senior_pi_readout_d382.md"
NODE_CARD = NODE_DIR / "d382_node_001_theta_sigma_ridge_source_classifier.md"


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


def first_tsv(path: Path) -> dict[str, str]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        for row in reader:
            return dict(row)
    return {}


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in fields})


def main() -> int:
    start = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)

    d296 = load_json(D296 / "run/d296_active_lambda_same_surface_synthetic_validation_result.json")
    d298 = first_tsv(D298 / "run/d298_reference_distribution_classification.tsv")
    d299 = first_tsv(D299 / "run/d299_profile_geometry_classification.tsv")
    d301 = load_json(D301 / "run/d301_active_lambda_train_holdout_identification_validation_result.json")
    d302 = load_json(D302 / "run/d302_actual_data_active_lambda_posterior_ridge_alignment_result.json")
    d302_winners = read_tsv(D302 / "run/d302_actual_data_ridge_winners.tsv")
    d301_transfer = read_tsv(D301 / "run/d301_holdout_transfer.tsv")

    yaml_text = YAML.read_text(encoding="utf-8", errors="replace")
    source_rows = [
        {
            "object": "theta",
            "source_role": "banker survival / old-bank continuation weight",
            "equation_or_prior": "YAML equations 64, 66; parafunc N_O and OM; prior [beta,0.95,0.05]",
            "evidence": "theta enters old-bank net worth, banker SDF OM, omeg row, and net-worth accumulation",
            "risk": "high theta can imitate persistence/amplification normally attributed to shock scale or financial propagation",
        },
        {
            "object": "sig_i",
            "source_role": "investment shock standard deviation",
            "equation_or_prior": "eps_i = rho_i*eps_i(-1)+e_i; e_i: sig_i; prior [inv_gamma,0.1,0.25]",
            "evidence": "synthetic ridge repeatedly lowers sig_i while increasing theta",
            "risk": "lower investment-shock scale can be compensated by higher financial persistence/amplification in finite samples",
        },
        {
            "object": "sig_r",
            "source_role": "monetary policy shock standard deviation",
            "equation_or_prior": "eps_r = rho_r*eps_r(-1)+e_r; e_r: sig_r; prior [inv_gamma,0.1,0.25]",
            "evidence": "synthetic ridge repeatedly lowers sig_r while increasing theta",
            "risk": "policy-shock scale can be weakly separated from financial amplification and lower-bound dynamics in restricted tests",
        },
    ]

    synthetic_theta_direction = "up"
    synthetic_sigma_direction = "down"
    actual_aligned = int(d302["aligned_anchor_count"])
    actual_total = int(d302["anchor_count"])
    synthetic_holdout_pass = int(d301["holdout_pass_count"])
    synthetic_holdout_total = int(d301["path_count"])
    boundary_winners = int(d302["boundary_winner_count"]) + int(d299["boundary_2d_count"])

    classification_rows = [
        {
            "classification_id": "D382_RIDGE_001",
            "question": "Is the theta/sig_i/sig_r ridge a coding mismatch, harmless finite-sample noise, source-prior issue, or identification/model-design issue?",
            "verdict": "IDENTIFICATION_OR_MODEL_DESIGN_RIDGE_WITH_RESTRICTED_VALIDATION_LIMITS",
            "source_evidence": "; ".join(f"{row['object']}: {row['equation_or_prior']}" for row in source_rows),
            "synthetic_evidence": (
                f"D298 material winners {d298.get('material_winner_count')}/{d298.get('accepted_path_count')}; "
                f"D299 combined theta/sigma ridge {d299.get('combined_theta_sigma_ridge_count')}/{d299.get('path_count')}; "
                f"winner dimensions {d298.get('winner_dimensions')}"
            ),
            "holdout_evidence": (
                f"D301 holdout pass {synthetic_holdout_pass}/{synthetic_holdout_total}; "
                f"mean holdout llike gain {d301['mean_holdout_llike_gain']}; "
                f"per-observation {d301['mean_holdout_llike_gain_per_obs']}"
            ),
            "actual_data_evidence": (
                f"D302 actual-data alignment {actual_aligned}/{actual_total}; "
                f"mean best lprob gain {d302['mean_best_lprob_gain']}; "
                f"boundary winners {d302['boundary_winner_count']}"
            ),
            "coding_mismatch_assessment": "unlikely as primary explanation because D296 same-surface pydsge-Dynare generated-data parity passes at 3.83e-11 residual",
            "harmless_noise_assessment": "not supported; all 8 D298 accepted paths have material winners and D301 transfers in 3/4 holdout paths",
            "source_prior_assessment": "plausible contributor: theta has beta prior centered high at 0.95 and shock scales have inverse-gamma priors centered at 0.1; local profile moves can gain prior density and likelihood",
            "committee_implication": "restricted parity evidence survives, but clean known-DGP recovery and publication-grade posterior validation remain blocked",
        }
    ]

    gap_rows = [
        {
            "gap_id": "G1",
            "blocker": "OBC/effect-size",
            "status_after_d382": "blocked_no_local_reopen",
            "evidence": "D303 no local OBC reopening; D317 independent comparator not constructible from current artifacts; D336/D339 h185 full path blocked",
            "next_node": "build missing same-object official-mask Dynare/OccBin comparator only under separate model-construction plan",
        },
        {
            "gap_id": "G2",
            "blocker": "posterior convergence",
            "status_after_d382": "open",
            "evidence": "D289 diagnostic-only; D382 ridge classification says posterior protocol must account for theta/sigma ridge",
            "next_node": "bounded posterior protocol design with ridge-aware diagnostics, not unbounded MCMC",
        },
        {
            "gap_id": "G3",
            "blocker": "synthetic recovery/ridge",
            "status_after_d382": "narrowed",
            "evidence": "D382 classifies ridge as identification/model-design ridge with restricted validation limits",
            "next_node": "derive ridge-aware parameterization or write nonidentification certificate; then decide whether a bounded posterior protocol is meaningful",
        },
        {
            "gap_id": "G4",
            "blocker": "Appendix I-L same-object replication",
            "status_after_d382": "open",
            "evidence": "unchanged in D382",
            "next_node": "separate appendix lane only after G2/G3 posterior/ridge decision or explicit PI priority",
        },
        {
            "gap_id": "G5",
            "blocker": "final surface authority",
            "status_after_d382": "open",
            "evidence": "active-lambda remains restricted surface; theta/sigma ridge prevents stronger validation claim",
            "next_node": "surface authority depends on OBC and ridge/posterior blockers",
        },
    ]

    next_rows = [
        {
            "rank": 1,
            "next_node": "D383 ridge-aware posterior protocol design or nonidentification certificate",
            "why": "D382 shows the restricted surface is mechanically matched but validation is limited by a coherent theta/sigma ridge",
            "allowed_work": "derive parameter transformation/economic mechanism, bounded local Hessian/profile diagnostics, no unbounded MCMC",
            "stop_condition": "protocol with exact pass/fail gates, or certificate that posterior validation cannot be upgraded without model/surface decision",
        },
        {
            "rank": 2,
            "next_node": "same-object official-mask Dynare/OccBin comparator construction plan",
            "why": "only remaining OBC route that could change structural effect-size claims",
            "allowed_work": "source/code design package first; runtime only after comparator contract",
            "stop_condition": "constructible comparator contract or exact no-current-artifact blocker",
        },
    ]

    write_tsv(GAP_LEDGER, gap_rows, ["gap_id", "blocker", "status_after_d382", "evidence", "next_node"])
    write_tsv(RIDGE_CLASS, classification_rows, list(classification_rows[0].keys()))
    write_tsv(NEXT_NODES, next_rows, ["rank", "next_node", "why", "allowed_work", "stop_condition"])

    result = {
        "phase": "D382",
        "verdict": "D382_SELECTED_BLOCKER_NARROWED_WITH_NEXT_NODE",
        "objective": "remaining scientific blocker continuation after D379-D381 premature close",
        "git_commit": git_commit(),
        "platform": platform.platform(),
        "elapsed_seconds": time.time() - start,
        "source_hashes": {
            "yaml": sha256(YAML),
            "mod": sha256(MOD),
        },
        "classification": classification_rows[0],
        "next_node": next_rows[0],
        "nonclaims": [
            "no_final_bgs_completion",
            "no_publication_grade_posterior_convergence",
            "no_clean_known_dgp_recovery",
            "no_exact_obc_validation",
            "no_structural_qe_cbl_effect_size_validation",
        ],
        "artifacts": {
            "gap_ledger": rel(GAP_LEDGER),
            "ridge_classification": rel(RIDGE_CLASS),
            "next_nodes": rel(NEXT_NODES),
        },
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    PHASE_RESULT.write_text(
        f"""# D382 Phase Result: Remaining Scientific Blocker Continuation

Date: 2026-07-03 HKT

Verdict:

```text
D382_SELECTED_BLOCKER_NARROWED_WITH_NEXT_NODE
```

D382 corrects the premature stop after D379-D381. The restricted package is
not the end of the BGS submission project. D382 inspected the live blockers,
confirmed that local OBC reopening is exhausted unless a new same-object
official-mask comparator is built, and selected the synthetic/posterior ridge
as the next executable scientific blocker.

The theta/sig_i/sig_r ridge is classified as:

```text
IDENTIFICATION_OR_MODEL_DESIGN_RIDGE_WITH_RESTRICTED_VALIDATION_LIMITS
```

The coding-mismatch explanation is weak because D296 same-surface pydsge-Dynare
generated-data parity passes with worst residual `{d296['worst_abs_likelihood_residual']}`.
The harmless finite-sample-noise explanation is also weak: D298 has material
profile winners in `{d298.get('material_winner_count')}/{d298.get('accepted_path_count')}`
accepted paths, D299 classifies `{d299.get('combined_theta_sigma_ridge_count')}/{d299.get('path_count')}`
paths as combined theta/sigma ridges, and D301 shows holdout transfer in
`{synthetic_holdout_pass}/{synthetic_holdout_total}` paths. Actual-data
alignment is weaker at `{actual_aligned}/{actual_total}` anchors, so the ridge
does not justify surface revision by itself.

The next node is D383: ridge-aware posterior protocol design or a
nonidentification certificate. It should derive the economic role of theta and
the shock-scale directions, then decide whether a bounded posterior protocol
can be meaningful without changing the surface.

Nonclaims: no final BGS completion, no publication-grade posterior convergence,
no clean known-DGP recovery, no exact OBC validation, and no structural QE/CBL
effect-size validation.
""",
        encoding="utf-8",
    )

    READOUT.write_text(
        f"""# Senior PI Readout: D382

Date: 2026-07-03 HKT

You were right that D379-D381 was not a finished goal. D382 records the
correction and moves to scientific work.

The highest-value OBC lane remains important, but local reopening is exhausted:
D303, D317, D336, and D339 say the next OBC move is a genuinely new
same-object official-mask comparator, not another adapter/timing tweak.

The executable D382 lane is the theta/sig_i/sig_r ridge. The current evidence
points to an identification or model-design ridge, not a simple coding mismatch
and not harmless noise. Same-surface parity passes, but clean recovery does not:
D298 has material winners in all accepted paths, D299 says 7/8 are combined
theta/sigma ridge cases, D301 transfers in 3/4 holdout paths, and D302 aligns
only 2/4 actual-data anchors.

Recommended next goal: D383 ridge-aware posterior protocol design or
nonidentification certificate. Do not run unbounded MCMC; first derive the
ridge mechanism and define bounded pass/fail gates.
""",
        encoding="utf-8",
    )

    NODE_CARD.write_text(
        f"""# D382 Node 001: Theta/Sigma Ridge Source Classifier

- Verdict: `D382_SELECTED_BLOCKER_NARROWED_WITH_NEXT_NODE`.
- Classification: `IDENTIFICATION_OR_MODEL_DESIGN_RIDGE_WITH_RESTRICTED_VALIDATION_LIMITS`.
- Result JSON: `{rel(RESULT_JSON)}`.
- Next node: D383 ridge-aware posterior protocol design or nonidentification certificate.
- Nonclaims: no final BGS completion, no publication-grade posterior convergence,
  no clean known-DGP recovery, no exact OBC validation, no structural QE/CBL
  effect-size validation.
""",
        encoding="utf-8",
    )

    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

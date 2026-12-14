#!/usr/bin/env python3
"""D378 submission-focused five-gap closure aggregator.

This script reads existing package-local evidence and writes the D378 gate
matrix, code-package index, claim-verdict table, and artifact manifest. It does
not run Dynare, pydsge, MCMC, optimizers, or new counterfactual simulations.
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

PLAN = ROOT / "docs/plans/bgs_d378_submission_five_gap_closure_plan_2026_07_03.md"

D283 = BASE / "bgs_d283_active_lambda_surface_of_record_update_2026_07_01"
D285 = BASE / "bgs_d285_active_lambda_multipoint_pydsge_dynare_bridge_2026_07_01"
D289 = BASE / "bgs_d289_author_sampler_posterior_convergence_dossier_2026_07_01"
D290 = BASE / "bgs_d290_post_d286_obc_boundary_certificate_2026_07_02"
D294 = BASE / "bgs_d294_obc_reopening_sensitivity_no_go_2026_07_02"
D296 = BASE / "bgs_d296_active_lambda_same_surface_synthetic_validation_2026_07_02"
D297 = BASE / "bgs_d297_active_lambda_synthetic_recovery_profile_localizer_2026_07_02"
D298 = BASE / "bgs_d298_active_lambda_recovery_reference_distribution_2026_07_02"
D299 = BASE / "bgs_d299_active_lambda_profile_geometry_classifier_2026_07_02"
D300 = BASE / "bgs_d300_active_lambda_long_sample_ridge_persistence_2026_07_02"
D301 = BASE / "bgs_d301_active_lambda_train_holdout_identification_validation_2026_07_02"
D302 = BASE / "bgs_d302_actual_data_active_lambda_posterior_ridge_alignment_2026_07_02"
D377 = BASE / "bgs_d377_appendix_k_blocker_certificate_integration_2026_07_03"

RESULT_JSON = RUN / "d378_submission_five_gap_closure_result.json"
GATE_TSV = RUN / "d378_submission_gate_matrix.tsv"
CODE_TSV = RUN / "d378_code_package_index.tsv"
CLAIM_TSV = RUN / "d378_claim_verdict_table.tsv"
MANIFEST_TSV = RUN / "d378_artifact_manifest.tsv"
NODE_CARD = NODE_DIR / "d378_node_001_submission_five_gap_closure.md"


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
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=str(ROOT),
        text=True,
        capture_output=True,
        check=False,
    )
    if proc.returncode != 0:
        return f"unknown: {proc.stderr.strip()}"
    return proc.stdout.strip()


def load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def exists_status(path: Path) -> str:
    return "exists" if path.exists() else "missing"


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in fields})


def artifact_row(path: Path, role: str) -> dict[str, str]:
    row = {
        "artifact": rel(path),
        "role": role,
        "status": exists_status(path),
        "sha256": "",
        "size_bytes": "",
    }
    if path.exists() and path.is_file():
        row["sha256"] = sha256(path)
        row["size_bytes"] = str(path.stat().st_size)
    return row


def main() -> int:
    start = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)

    d285_result = load_json(D285 / "run/d285_active_lambda_multipoint_bridge_result.json")
    d289_result = load_json(D289 / "run/d289_author_sampler_posterior_convergence_result.json")
    d296_result = load_json(D296 / "run/d296_active_lambda_same_surface_synthetic_validation_result.json")
    d302_result = load_json(D302 / "run/d302_actual_data_active_lambda_posterior_ridge_alignment_result.json")

    gate_rows = [
        {
            "gap_id": "G1",
            "gap": "final submission scope and surface decision",
            "status": "restricted_closed",
            "evidence": "; ".join(
                [
                    rel(D283 / "d283_phase_result.md"),
                    rel(D285 / "d285_phase_result.md"),
                    rel(D377 / "d377_phase_result.md"),
                ]
            ),
            "key_numbers": "active-lambda surface-of-record; D285 pass_count=4/4; worst_abs_likelihood_residual=0.3258014818303536",
            "allowed_claim": "restricted active-lambda paper-shadow surface is the current report surface with bounded multipoint pydsge-Dynare support",
            "nonclaim": "not final full-BGS model recovery; not same-object Appendix I-L posterior replication; not paper-error proof",
            "next_action": "use restricted surface in submission report; keep full-BGS gates as nonclaims/blockers",
        },
        {
            "gap_id": "G2",
            "gap": "reproducible active-lambda pydsge-Dynare code package",
            "status": "restricted_closed",
            "evidence": "; ".join(
                [
                    rel(D285 / "run/d285_active_lambda_multipoint_pydsge_dynare_bridge.py"),
                    rel(D285 / "run/d285_run_manifest.json"),
                    rel(D285 / "run/d285_multipoint_likelihood_bridge.tsv"),
                    rel(D296 / "run/d296_active_lambda_same_surface_synthetic_validation.py"),
                    rel(D296 / "run/d296_active_lambda_same_surface_synthetic_validation_result.json"),
                ]
            ),
            "key_numbers": f"D285 active_parameter_count={d285_result['active_parameter_count']}; D285 loaded_shape={d285_result['loaded_shape']}; D296 worst residual=3.8259173607002595e-11",
            "allowed_claim": "package-local restricted-surface code/data/model artifacts and rerun scripts exist for bridge and synthetic parity checks",
            "nonclaim": "not global pydsge-Dynare identity; not source YAML/data/model edit; not final full-BGS code package",
            "next_action": "cite D378 code-package index and preserve package-local copies under git tracking review",
        },
        {
            "gap_id": "G3",
            "gap": "OBC/effect-size blocker certificate or accepted comparator evidence",
            "status": "certified_blocked",
            "evidence": "; ".join(
                [
                    rel(D290 / "d290_phase_result.md"),
                    rel(D294 / "d294_phase_result.md"),
                    rel(D294 / "run/d294_obc_reopening_gate_matrix.tsv"),
                    rel(D294 / "committee_obc_reopening_no_go_certificate_d294.md"),
                ]
            ),
            "key_numbers": "D286 fresh extraction still reports 131 strongest-horizon official zero-exact events; no accepted approximation-error bound",
            "allowed_claim": "OBC/effect-size validation remains blocked under exact replay and accepted-approximation standards",
            "nonclaim": "no structural QE/CBL headline effect-size validation; no paper-error claim; no accepted OBC approximation",
            "next_action": "future work requires corrected official object, accepted exact comparator, or quantitative approximation-error object",
        },
        {
            "gap_id": "G4",
            "gap": "posterior evidence boundary for selected restricted surface",
            "status": "restricted_closed_with_publication_grade_blocker",
            "evidence": "; ".join(
                [
                    rel(D289 / "d289_phase_result.md"),
                    rel(D289 / "run/d289_author_sampler_posterior_convergence_result.json"),
                    rel(D289 / "generated_figures/d289_author_sampler_convergence_diagnostics.pdf"),
                ]
            ),
            "key_numbers": f"sampler shape={d289_result['hdf_shape']['chain']}; mean acceptance={d289_result['acceptance']['mean_fraction']}; max split Rhat={d289_result['last500']['max_split_rhat']}",
            "allowed_claim": "captured author sampler supports appendix-style sampler diagnostics with explicit limits and table reproduction evidence",
            "nonclaim": "not publication-grade posterior convergence; not exact Appendix N structure identity; no new independent posterior estimation",
            "next_action": "report posterior as diagnostic/supporting evidence only unless a new bounded posterior protocol is authorized",
        },
        {
            "gap_id": "G5",
            "gap": "synthetic validation certificate or accepted-equivalent/infeasibility standard",
            "status": "restricted_closed_with_recovery_blocker",
            "evidence": "; ".join(
                [
                    rel(D296 / "d296_phase_result.md"),
                    rel(D297 / "d297_phase_result.md"),
                    rel(D298 / "d298_phase_result.md"),
                    rel(D299 / "d299_phase_result.md"),
                    rel(D300 / "d300_phase_result.md"),
                    rel(D301 / "d301_phase_result.md"),
                    rel(D302 / "d302_phase_result.md"),
                ]
            ),
            "key_numbers": f"D296 parity_pass={d296_result['parity_pass']}; D296 accepted_path_count={d296_result['accepted_path_count']}; D302 aligned anchors={d302_result['aligned_anchor_count']}/{d302_result['anchor_count']}",
            "allowed_claim": "same-surface generated-data likelihood parity passes, while synthetic/posterior ridge diagnostics define the restricted validation boundary",
            "nonclaim": "not publication-grade known-truth recovery; not posterior convergence; not final full-BGS validation",
            "next_action": "treat validation as restricted parity plus ridge-boundary evidence; do not claim clean known-DGP recovery",
        },
    ]

    code_rows = [
        {
            "code_id": "D378_CODE_001",
            "role": "active-lambda pydsge/Dynare bridge script",
            "path": rel(D285 / "run/d285_active_lambda_multipoint_pydsge_dynare_bridge.py"),
            "exists": exists_status(D285 / "run/d285_active_lambda_multipoint_pydsge_dynare_bridge.py"),
            "sha256": sha256(D285 / "run/d285_active_lambda_multipoint_pydsge_dynare_bridge.py"),
            "rerun_command": "/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python run/d285_active_lambda_multipoint_pydsge_dynare_bridge.py",
            "claim_boundary": "reproduces D285 restricted multipoint bridge; not global identity",
        },
        {
            "code_id": "D378_CODE_002",
            "role": "active-lambda pydsge YAML copy",
            "path": rel(D285 / "local_inputs/bgs_rnk_exo_l68a_d279_paper_shadow_active_lambda.yaml"),
            "exists": exists_status(D285 / "local_inputs/bgs_rnk_exo_l68a_d279_paper_shadow_active_lambda.yaml"),
            "sha256": sha256(D285 / "local_inputs/bgs_rnk_exo_l68a_d279_paper_shadow_active_lambda.yaml"),
            "rerun_command": "input to D285/D296 scripts",
            "claim_boundary": "package-local copy; source YAML is not edited by D378",
        },
        {
            "code_id": "D378_CODE_003",
            "role": "active-lambda Dynare mod copy",
            "path": rel(D285 / "local_inputs/d279_paper_shadow_active_lambda_runtime.mod"),
            "exists": exists_status(D285 / "local_inputs/d279_paper_shadow_active_lambda_runtime.mod"),
            "sha256": sha256(D285 / "local_inputs/d279_paper_shadow_active_lambda_runtime.mod"),
            "rerun_command": "called by D285 MATLAB/Octave evaluation drivers",
            "claim_boundary": "package-local runtime model for restricted bridge",
        },
        {
            "code_id": "D378_CODE_004",
            "role": "active-lambda estimation data copy",
            "path": rel(D285 / "local_inputs/BGS_est_data_d279_b16.csv"),
            "exists": exists_status(D285 / "local_inputs/BGS_est_data_d279_b16.csv"),
            "sha256": sha256(D285 / "local_inputs/BGS_est_data_d279_b16.csv"),
            "rerun_command": "input to D285/D296 scripts",
            "claim_boundary": "package-local data copy; source data is not edited by D378",
        },
        {
            "code_id": "D378_CODE_005",
            "role": "active-lambda mode point",
            "path": rel(D285 / "local_inputs/d279_paper_shadow_active_lambda_mode.mat"),
            "exists": exists_status(D285 / "local_inputs/d279_paper_shadow_active_lambda_mode.mat"),
            "sha256": sha256(D285 / "local_inputs/d279_paper_shadow_active_lambda_mode.mat"),
            "rerun_command": "input to D285/D296 scripts",
            "claim_boundary": "restricted-surface point, not final full-BGS posterior mode",
        },
        {
            "code_id": "D378_CODE_006",
            "role": "same-surface synthetic validation script",
            "path": rel(D296 / "run/d296_active_lambda_same_surface_synthetic_validation.py"),
            "exists": exists_status(D296 / "run/d296_active_lambda_same_surface_synthetic_validation.py"),
            "sha256": sha256(D296 / "run/d296_active_lambda_same_surface_synthetic_validation.py"),
            "rerun_command": "/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python run/d296_active_lambda_same_surface_synthetic_validation.py",
            "claim_boundary": "generated-data likelihood parity only; no posterior recovery",
        },
    ]

    claim_rows = [
        {
            "claim_id": "D378_CLAIM_001",
            "claim": "restricted active-lambda paper-shadow is the current report surface",
            "verdict": "supported_with_limits",
            "evidence": rel(D283 / "d283_phase_result.md"),
            "nonclaim": "not final full-BGS recovery",
        },
        {
            "claim_id": "D378_CLAIM_002",
            "claim": "active-lambda pydsge and Dynare likelihood objects match on tested points",
            "verdict": "supported_for_declared_bridge",
            "evidence": rel(D285 / "run/d285_multipoint_likelihood_bridge.tsv"),
            "nonclaim": "not global implementation identity",
        },
        {
            "claim_id": "D378_CLAIM_003",
            "claim": "official OBC/effect-size structural validation is closed",
            "verdict": "rejected",
            "evidence": rel(D294 / "committee_obc_reopening_no_go_certificate_d294.md"),
            "nonclaim": "no accepted exact-OBC or approximation standard",
        },
        {
            "claim_id": "D378_CLAIM_004",
            "claim": "captured author sampler supports diagnostic posterior discussion",
            "verdict": "supported_with_limits",
            "evidence": rel(D289 / "run/d289_author_sampler_posterior_convergence_result.json"),
            "nonclaim": "not publication-grade convergence",
        },
        {
            "claim_id": "D378_CLAIM_005",
            "claim": "same-surface synthetic likelihood parity passes",
            "verdict": "supported_for_restricted_surface",
            "evidence": rel(D296 / "run/d296_active_lambda_same_surface_synthetic_validation_result.json"),
            "nonclaim": "not clean known-truth recovery",
        },
    ]

    artifact_paths = [
        (PLAN, "D378 plan"),
        (D283 / "d283_phase_result.md", "surface-of-record evidence"),
        (D285 / "d285_phase_result.md", "bridge phase result"),
        (D285 / "run/d285_active_lambda_multipoint_bridge_result.json", "bridge result JSON"),
        (D285 / "run/d285_multipoint_likelihood_bridge.tsv", "bridge point table"),
        (D285 / "run/d285_run_manifest.json", "bridge run manifest"),
        (D289 / "d289_phase_result.md", "posterior boundary phase result"),
        (D289 / "run/d289_author_sampler_posterior_convergence_result.json", "posterior boundary JSON"),
        (D290 / "d290_phase_result.md", "OBC boundary phase result"),
        (D294 / "d294_phase_result.md", "OBC no-go phase result"),
        (D294 / "run/d294_obc_reopening_gate_matrix.tsv", "OBC no-go matrix"),
        (D294 / "committee_obc_reopening_no_go_certificate_d294.md", "OBC no-go certificate"),
        (D296 / "d296_phase_result.md", "synthetic parity phase result"),
        (D296 / "run/d296_active_lambda_same_surface_synthetic_validation_result.json", "synthetic parity JSON"),
        (D297 / "d297_phase_result.md", "synthetic recovery profile phase result"),
        (D298 / "d298_phase_result.md", "recovery reference distribution phase result"),
        (D299 / "d299_phase_result.md", "profile geometry phase result"),
        (D300 / "d300_phase_result.md", "long-sample ridge phase result"),
        (D301 / "d301_phase_result.md", "train/holdout ridge phase result"),
        (D302 / "d302_phase_result.md", "actual-data ridge alignment phase result"),
        (D377 / "d377_phase_result.md", "Appendix K blocker integration"),
        (D377 / "appendix_k_geometry_blocker_certificate_d375_d376.md", "Appendix K blocker certificate"),
    ]
    manifest_rows = [artifact_row(path, role) for path, role in artifact_paths]

    write_tsv(
        GATE_TSV,
        gate_rows,
        ["gap_id", "gap", "status", "evidence", "key_numbers", "allowed_claim", "nonclaim", "next_action"],
    )
    write_tsv(
        CODE_TSV,
        code_rows,
        ["code_id", "role", "path", "exists", "sha256", "rerun_command", "claim_boundary"],
    )
    write_tsv(
        CLAIM_TSV,
        claim_rows,
        ["claim_id", "claim", "verdict", "evidence", "nonclaim"],
    )
    write_tsv(
        MANIFEST_TSV,
        manifest_rows,
        ["artifact", "role", "status", "sha256", "size_bytes"],
    )

    final_status = "D378_RESOLVED_OR_BLOCKED_SUBMISSION_PACKAGE_WITH_EXACT_GAPS"
    if all(row["status"] in {"restricted_closed", "restricted_closed_with_publication_grade_blocker", "restricted_closed_with_recovery_blocker", "certified_blocked"} for row in gate_rows):
        final_status = "D378_RESTRICTED_ACTIVE_LAMBDA_PACKAGE_WITH_EXACT_NONCLAIMS"

    result = {
        "phase": "D378",
        "status": final_status,
        "objective": "submission-focused five-gap closure after D377",
        "git_commit": git_commit(),
        "platform": platform.platform(),
        "elapsed_seconds": time.time() - start,
        "runtime_scope": "aggregation_only_no_pydsge_dynare_mcmc_optimizer_or_counterfactual_runtime",
        "gate_matrix": rel(GATE_TSV),
        "code_package_index": rel(CODE_TSV),
        "claim_verdict_table": rel(CLAIM_TSV),
        "artifact_manifest": rel(MANIFEST_TSV),
        "rows": gate_rows,
        "nonclaims": [
            "no_final_full_bgs_truth_claim",
            "no_paper_error_claim",
            "no_publication_grade_posterior_convergence",
            "no_exact_obc_or_accepted_approximation_validation",
            "no_structural_qe_cbl_headline_effect_size_validation",
            "no_clean_known_truth_recovery_claim",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    NODE_CARD.write_text(
        "# D378 Node 001: Submission Five-Gap Closure\n\n"
        f"Status: `{final_status}`\n\n"
        "D378 reads prior evidence and classifies the five submission-focused gaps. "
        "It runs no new pydsge, Dynare, MCMC, optimizer, or counterfactual command.\n\n"
        "Main classification:\n\n"
        "- G1 scope: restricted closed for active-lambda paper-shadow, with full-BGS nonclaim.\n"
        "- G2 code package: restricted closed for D285/D296 package-local bridge/parity artifacts.\n"
        "- G3 OBC/effect sizes: certified blocked; no accepted exact OBC or approximation bound.\n"
        "- G4 posterior: restricted diagnostic boundary; publication-grade posterior remains blocked.\n"
        "- G5 synthetic validation: restricted parity/ridge boundary; clean known-truth recovery remains blocked.\n\n"
        "Nonclaims: no final full-BGS truth, no paper-error claim, no publication-grade posterior, "
        "no exact OBC validation, no structural QE/CBL effect-size validation.\n",
        encoding="utf-8",
    )

    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

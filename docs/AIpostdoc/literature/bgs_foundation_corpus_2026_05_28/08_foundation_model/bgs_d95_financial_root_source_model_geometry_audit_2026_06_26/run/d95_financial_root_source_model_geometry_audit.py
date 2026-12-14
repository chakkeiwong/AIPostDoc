#!/usr/bin/env python3
"""D95 deterministic source/model geometry audit after D94."""

from __future__ import annotations

import csv
import importlib.util
import json
import math
import re
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

import h5py
import numpy as np


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
SRC = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources"

D94 = FOUNDATION / "bgs_d94_longer_mode_centered_jacobian_transformed_dime_preflight_2026_06_26"
D93 = FOUNDATION / "bgs_d93_mode_centered_transformed_dime_diagnostic_2026_06_26"
D76 = FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23"
D60 = FOUNDATION / "bgs_d60_termspread_leverage_repair_2026_06_21"
D61 = FOUNDATION / "bgs_d61_persistence_policy_identification_and_banker_admissibility_repair_2026_06_22"
D89 = FOUNDATION / "bgs_d89_posterior_geometry_source_model_identification_repair_gate_2026_06_25"

D94_RESULT = D94 / "run/d94_longer_mode_centered_jacobian_transformed_dime_preflight_result.json"
D94_TOP = D94 / "run/d94_top_rhat_blockers.tsv"
D94_WATCHED = D94 / "run/d94_watched_parameter_summary.tsv"
D94_RHAT = D94 / "run/d94_smoke_rhat.tsv"
D94_SUMMARY = D94 / "run/d94_variant_summary.tsv"
D94_HDF = D94 / "run/output/d94_medium_radius_jacobian_128w256.h5"
D94_YAML = D94 / "local_inputs/bgs_rnk_exo_l68a_d75d_restricted_copy.yaml"
D94_DATA = D94 / "local_inputs/BGS_est_data_d94_copy.csv"
D94_MODE = D94 / "local_inputs/d94_d75d_mode.mat"
D93_RUNNER = D93 / "run/d93_mode_centered_transformed_dime_diagnostic.py"
D76_MAPPING = D76 / "run/d76_parameter_surface_mapping.tsv"
D76_MODE = D76 / "run/d76_pydsge_prior_by_parameter.tsv"
SOURCE_YAML = SRC / "bgs_rnk_exo.yaml"
AUTHOR_SCRIPT = SRC / "projectlib_bgs_estimation_script_raw.py"

RESULT_JSON = RUN / "d95_financial_root_source_model_geometry_audit_result.json"
OFFENDER_TSV = RUN / "d95_offender_source_model_map.tsv"
HYPOTHESIS_TSV = RUN / "d95_hypothesis_nodes.tsv"
SOURCE_ANCHOR_TSV = RUN / "d95_source_anchor_inventory.tsv"
PARITY_TSV = RUN / "d95_author_parity_status.tsv"
NODE_CARD = NODE_CARDS / "d95_node_001_financial_root_source_model_geometry_audit.md"

TOP_N = 15

ROLE_HINTS = {
    "rho_p": ("nominal_markup_persistence", ["eps_p", "mu_p", "Infl", "Pi"]),
    "mu_p": ("nominal_markup_ma_component", ["eps_p", "rho_p", "Infl", "Pi"]),
    "i_w": ("wage_indexation_nominal_block", ["w", "Pi", "Wage"]),
    "rho_u": ("risk_premium_or_preference_persistence", ["u", "eps_u"]),
    "mean_l": ("labor_measurement_mean", ["Lab", "l"]),
    "rho_lk": ("loan_quality_financial_persistence", ["lamb_k", "e_lk", "sig_lk", "GZSpread"]),
    "sig_lk": ("loan_quality_shock_scale", ["lamb_k", "e_lk", "rho_lk", "GZSpread"]),
    "LEV": ("bank_leverage_steady_state", ["LEV", "N_Y", "D_Y", "lev", "GZSpread"]),
    "kap_tau": ("fiscal_debt_feedback", ["kap_tau", "b", "G_Y"]),
    "rootb1": ("qe_bond_root_persistence", ["rho_qe_b1", "rho_qe_b2", "rootb2", "CB_Bonds_10Y"]),
    "rootb2": ("qe_bond_root_persistence", ["rho_qe_b1", "rho_qe_b2", "rootb1", "CB_Bonds_10Y"]),
    "rho_cbl": ("cbl_process_persistence", ["cbl", "CBL", "NU_CBL"]),
    "theta": ("banker_survival_admissibility", ["theta", "N_N", "OM", "NU_CBL"]),
    "pac": ("investment_adjustment_boundary", ["pac", "Inv", "q", "I_K"]),
}

HISTORICAL_TAGS = {
    "rho_p": "D60/D61 persistence-boundary migration evidence; D94 top blocker",
    "rho_lk": "D60/D61 financial shock persistence evidence; D86/D87/D94 offender",
    "LEV": "D60/D61 active leverage boundary evidence; D89 financial delta evidence",
    "sig_lk": "D94 loan-quality shock scale offender; paired with rho_lk",
    "kap_tau": "D86/D87/D94 fiscal/QE-root direction overlap",
    "rootb1": "D87/D94 QE bond-root direction overlap",
    "theta": "D60/D61 banker-survival admissibility evidence",
    "mean_l": "D87/D94 labor measurement/mean-l direction evidence",
    "rho_u": "D86/D94 shock-persistence offender",
    "i_w": "D87/D94 nominal/wage-indexation direction evidence",
    "mu_p": "D94 price-markup ARMA pair with rho_p",
}


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def yaml_lines(path: Path) -> list[tuple[int, str]]:
    return [(idx, line.rstrip("\n")) for idx, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1)]


def anchors_for_parameter(lines: list[tuple[int, str]], parameter: str, hints: list[str]) -> list[dict[str, Any]]:
    patterns = [parameter] + hints
    anchors: list[dict[str, Any]] = []
    for line_no, line in lines:
        for pattern in patterns:
            if re.search(rf"(?<![A-Za-z0-9_]){re.escape(pattern)}(?![A-Za-z0-9_])", line):
                section = "unknown"
                stripped = line.strip()
                if stripped.startswith("~"):
                    section = "equation"
                elif ":" in stripped and not stripped.startswith("#"):
                    section = "mapping_or_prior_or_calibration"
                if "observables" in stripped:
                    section = "observable_header"
                anchors.append({
                    "parameter": parameter,
                    "hint": pattern,
                    "line": line_no,
                    "section_guess": section,
                    "text": stripped[:240],
                })
                break
    return anchors


def parse_float(value: str | None) -> float:
    if value is None or value == "":
        return math.nan
    try:
        return float(value)
    except ValueError:
        return math.nan


def prior_boundary_score(parameter: str, value: float, prior_spec: str) -> tuple[str, float, str]:
    if not math.isfinite(value):
        return "unknown", math.nan, "missing_value"
    spec = prior_spec.lower()
    if "beta" in spec or parameter.startswith("rho_") or parameter.startswith("root"):
        near_upper = 1.0 - value
        near_lower = value
        score = min(near_upper, near_lower)
        if near_upper < 0.05:
            return "near_upper_beta_boundary", near_upper, "persistence/root near 1"
        if near_lower < 0.05:
            return "near_lower_beta_boundary", near_lower, "beta/root near 0"
        return "interior_beta", score, "not close to beta boundary"
    if "normal" in spec:
        return "normal_prior", math.nan, "boundary not primary for normal"
    if "gamma" in spec or "inv_gamma" in spec:
        if value < 0.05:
            return "near_positive_lower_boundary", value, "positive parameter near zero"
        return "positive_prior_interior_or_high", value, "positive parameter"
    return "unknown_prior_family", math.nan, spec


def source_coverage_text(paths: list[Path], needles: list[str]) -> str:
    hits: list[str] = []
    for path in paths:
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for needle in needles:
            if needle in text:
                hits.append(f"{path.name}:{needle}")
    return "; ".join(hits)


def load_d93_module():
    spec = importlib.util.spec_from_file_location("d93_runner_for_d95", D93_RUNNER)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load D93 runner from {D93_RUNNER}")
    module = importlib.util.module_from_spec(spec)
    sys.modules["d93_runner_for_d95"] = module
    spec.loader.exec_module(module)
    return module


def full_raw_chain_summary() -> tuple[dict[str, dict[str, float]], dict[str, Any]]:
    """Back-transform the D94 HDF chain and summarize every raw parameter.

    D95 is an audit, not a new sampler run. This function only reads the D94 HDF
    backend and reconstructs the D92/D93 prior transform so top-offender rows do
    not depend on the watched-parameter subset.
    """
    if not D94_HDF.exists():
        return {}, {"status": "MISSING_HDF", "path": rel(D94_HDF)}
    d93 = load_d93_module()
    d92 = d93.load_d92_module()
    d91 = d92.load_d91_module()
    d91.LOCAL_YAML = D94_YAML
    d91.LOCAL_DATA = D94_DATA
    d91.LOCAL_MODE = D94_MODE
    d91.install_numba_cache_shim()
    d91.install_compat_shims()
    d91.install_pydsge_symbol_shim()

    from pydsge import DSGE
    from emcwrap.tools import get_prior as get_emc_prior

    mod, _loaded = d91.setup_model(DSGE)
    prior_names = d91.prior_names(mod)
    _frozen, _log_prior, bptrans, _initv, _bounds = get_emc_prior(mod.prior, verbose=False)
    with h5py.File(D94_HDF, "r") as handle:
        z_chain = np.asarray(handle["mcmc/chain"])
    raw_chain = bptrans(z_chain, True)
    flat = raw_chain.reshape(-1, raw_chain.shape[-1])
    summary = {
        name: {
            "raw_mean": float(np.nanmean(flat[:, idx])),
            "raw_sd": float(np.nanstd(flat[:, idx])),
            "raw_min": float(np.nanmin(flat[:, idx])),
            "raw_max": float(np.nanmax(flat[:, idx])),
        }
        for idx, name in enumerate(prior_names)
    }
    return summary, {
        "status": "OK",
        "hdf": rel(D94_HDF),
        "chain_shape": list(z_chain.shape),
        "parameter_count": len(prior_names),
    }


def main() -> None:
    started = time.time()
    NODE_CARDS.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D95",
        "goal": "D95_FINANCIAL_ROOT_SOURCE_MODEL_GEOMETRY_AUDIT",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "non_claims": [
            "no_posterior_convergence",
            "no_posterior_validity",
            "no_model_file_edit",
            "no_source_yaml_edit",
            "no_exact_author_bptrans_replication",
            "no_final_bgs_truth",
        ],
    }

    required = [D94_RESULT, D94_TOP, D94_WATCHED, D94_RHAT, D94_SUMMARY, D94_YAML, D94_DATA, D94_MODE, D76_MAPPING, SOURCE_YAML, AUTHOR_SCRIPT]
    missing = [rel(path) for path in required if not path.exists()]
    if missing:
        result["verdict"] = "D95_SOURCE_MODEL_GEOMETRY_AUDIT_BLOCKED_WITH_EXACT_REASON"
        result["missing_inputs"] = missing
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    d94_result = json.loads(D94_RESULT.read_text(encoding="utf-8"))
    top = read_tsv(D94_TOP)[:TOP_N]
    watched = {row["parameter"]: row for row in read_tsv(D94_WATCHED)}
    rhats = {row["parameter"]: row for row in read_tsv(D94_RHAT)}
    mapping = {row["parameter"]: row for row in read_tsv(D76_MAPPING)}
    d76_mode_rows = {row["parameter"]: row for row in read_tsv(D76_MODE)} if D76_MODE.exists() else {}
    raw_summary, raw_summary_status = full_raw_chain_summary()
    yaml_local = yaml_lines(D94_YAML)
    yaml_source = yaml_lines(SOURCE_YAML)

    source_anchor_rows: list[dict[str, Any]] = []
    offender_rows: list[dict[str, Any]] = []
    hypothesis_rows: list[dict[str, Any]] = []

    for rank, row in enumerate(top, start=1):
        parameter = row["parameter"]
        role, hints = ROLE_HINTS.get(parameter, ("unclassified", []))
        mrow = mapping.get(parameter, {})
        wrow = raw_summary.get(parameter, watched.get(parameter, {}))
        rhat = parse_float(row.get("smoke_split_rhat"))
        raw_mean = parse_float(wrow.get("raw_mean"))
        raw_min = parse_float(wrow.get("raw_min"))
        raw_max = parse_float(wrow.get("raw_max"))
        prior_spec = mrow.get("source_prior_spec", "")
        boundary_status, boundary_distance, boundary_note = prior_boundary_score(parameter, raw_mean, prior_spec)
        local_anchors = anchors_for_parameter(yaml_local, parameter, hints)
        source_anchors = anchors_for_parameter(yaml_source, parameter, hints)
        source_anchor_rows.extend({**anchor, "source": "d94_local_yaml"} for anchor in local_anchors[:12])
        source_anchor_rows.extend({**anchor, "source": "source_yaml"} for anchor in source_anchors[:12])
        historical = HISTORICAL_TAGS.get(parameter, "")
        repeated_evidence = source_coverage_text(
            [D60 / "d60_gap_ledger.md", D61 / "d61_gap_ledger.md", D89 / "d89_phase_close_record.md", D89 / "d89_gap_ledger.md"],
            [parameter, role.split("_")[0], "financial", "persistence"],
        )
        offender_rows.append({
            "rank": rank,
            "parameter": parameter,
            "smoke_split_rhat": rhat,
            "role": role,
            "source_prior_spec": prior_spec,
            "raw_mean": raw_mean,
            "raw_min": raw_min,
            "raw_max": raw_max,
            "boundary_status": boundary_status,
            "boundary_distance": boundary_distance,
            "boundary_note": boundary_note,
            "d76_status": mrow.get("d75d_dynare_status", ""),
            "pydsge_status": mrow.get("d76_pydsge_status", ""),
            "local_anchor_count": len(local_anchors),
            "source_anchor_count": len(source_anchors),
            "historical_tag": historical,
            "historical_evidence_hits": repeated_evidence,
        })

    role_counts: dict[str, int] = {}
    boundary_counts: dict[str, int] = {}
    for row in offender_rows:
        role_counts[row["role"]] = role_counts.get(row["role"], 0) + 1
        boundary_counts[row["boundary_status"]] = boundary_counts.get(row["boundary_status"], 0) + 1

    near_boundary = [row for row in offender_rows if str(row["boundary_status"]).startswith("near_")]
    financial = [row for row in offender_rows if any(token in row["role"] for token in ["financial", "loan", "leverage", "qe", "fiscal"])]
    nominal = [row for row in offender_rows if any(token in row["role"] for token in ["nominal", "markup", "wage", "labor"])]

    hypothesis_rows.append({
        "hypothesis_id": "D95-HYP-01",
        "name": "persistence_root_boundary_geometry",
        "evidence": f"{len(near_boundary)} top offenders near beta/root upper boundary: " + ", ".join(row["parameter"] for row in near_boundary),
        "next_test": "run a deterministic transformed-coordinate boundary/probit-scale audit; do not lengthen sampler until parameterization/parity is checked",
        "status": "nominated",
    })
    hypothesis_rows.append({
        "hypothesis_id": "D95-HYP-02",
        "name": "financial_qe_block_identification_ridge",
        "evidence": f"{len(financial)} top offenders are financial/QE/fiscal rows: " + ", ".join(row["parameter"] for row in financial),
        "next_test": "audit source/model measurement contract for GZSpread, CB_Bonds_10Y, CBL, LEV, lamb_k, and QE roots",
        "status": "nominated",
    })
    hypothesis_rows.append({
        "hypothesis_id": "D95-HYP-03",
        "name": "nominal_measurement_coupled_ridge",
        "evidence": f"{len(nominal)} top offenders are nominal/labor rows: " + ", ".join(row["parameter"] for row in nominal),
        "next_test": "compare SW-style nominal shock/indexation block and measurement scaling against source YAML and Dynare bridge",
        "status": "nominated",
    })
    hypothesis_rows.append({
        "hypothesis_id": "D95-HYP-04",
        "name": "exact_author_transform_parity_gap",
        "evidence": "author script uses prep_estim(... use_prior_transform=True), prior_sampler(... check_likelihood=False), mod.bptrans, 200 walkers, tune=500, nsteps=2500; local pydsge object lacks native bptrans",
        "next_test": "search installed historical pydsge/emcwrap APIs and local artifacts for the exact bptrans implementation or saved author sampler HDF metadata",
        "status": "nominated",
    })

    parity_rows = [
        {
            "item": "author_script_use_prior_transform",
            "status": "present",
            "evidence": f"{rel(AUTHOR_SCRIPT)}: mod.prep_estim(... use_prior_transform=True)",
        },
        {
            "item": "author_script_bptrans",
            "status": "present_in_source_script_absent_in_local_object",
            "evidence": f"{rel(AUTHOR_SCRIPT)}: p1 = mod.bptrans(p0, False); D92-D94 native_bptrans_present=false",
        },
        {
            "item": "author_script_walkers_steps",
            "status": "not_matched",
            "evidence": "author script uses nwalks=200, tune=500, nsteps=2500; D94 used 128 walkers, 256 steps as bounded preflight",
        },
        {
            "item": "author_script_start_policy",
            "status": "not_matched",
            "evidence": "author starts from prior_sampler(... check_likelihood=False), then bptrans; D93-D94 used mode-centered starts after broad-start failure",
        },
    ]

    write_tsv(
        OFFENDER_TSV,
        offender_rows,
        [
            "rank",
            "parameter",
            "smoke_split_rhat",
            "role",
            "source_prior_spec",
            "raw_mean",
            "raw_min",
            "raw_max",
            "boundary_status",
            "boundary_distance",
            "boundary_note",
            "d76_status",
            "pydsge_status",
            "local_anchor_count",
            "source_anchor_count",
            "historical_tag",
            "historical_evidence_hits",
        ],
    )
    write_tsv(SOURCE_ANCHOR_TSV, source_anchor_rows, ["source", "parameter", "hint", "line", "section_guess", "text"])
    write_tsv(HYPOTHESIS_TSV, hypothesis_rows, ["hypothesis_id", "name", "evidence", "next_test", "status"])
    write_tsv(PARITY_TSV, parity_rows, ["item", "status", "evidence"])

    result.update({
        "d94_verdict": d94_result.get("verdict"),
        "d94_summary": d94_result.get("summary", {}),
        "raw_summary_status": raw_summary_status,
        "top_offender_count": len(offender_rows),
        "role_counts": role_counts,
        "boundary_counts": boundary_counts,
        "near_boundary_parameters": [row["parameter"] for row in near_boundary],
        "financial_parameters": [row["parameter"] for row in financial],
        "nominal_parameters": [row["parameter"] for row in nominal],
        "hypotheses": hypothesis_rows,
        "recommendation": "D96 exact-author-transform parity search plus source/model financial-root geometry repair; no blind sampler lengthening",
        "verdict": "D95_SOURCE_MODEL_GEOMETRY_AUDIT_REPAIR_NODE_NOMINATED",
    })

    NODE_CARD.write_text(
        "# D95 Node 001: Financial/Root Source-Model Geometry Audit\n\n"
        "D95 maps the D94 residual blockers to source/YAML roles, prior/boundary proximity, "
        "historical blocker evidence, and author-transform parity gaps. It nominates D96: "
        "exact author-transform parity search plus source/model financial-root geometry repair, "
        "not another blind sampler length rung.\n",
        encoding="utf-8",
    )
    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

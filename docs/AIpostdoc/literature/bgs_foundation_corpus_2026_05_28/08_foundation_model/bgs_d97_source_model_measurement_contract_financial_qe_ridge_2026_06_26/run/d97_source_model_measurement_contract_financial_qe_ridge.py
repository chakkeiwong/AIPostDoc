#!/usr/bin/env python3
"""D97 source-model measurement-contract audit for the financial/QE ridge."""

from __future__ import annotations

import csv
import json
import re
import subprocess
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
NODE_CARDS = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
SRC = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources"

SOURCE_YAML = SRC / "bgs_rnk_exo.yaml"
D94_YAML = FOUNDATION / "bgs_d94_longer_mode_centered_jacobian_transformed_dime_preflight_2026_06_26/local_inputs/bgs_rnk_exo_l68a_d75d_restricted_copy.yaml"
D90_MOD = FOUNDATION / "bgs_d90_d75d_restricted_posterior_protocol_2026_06_25/local_inputs/d900320_b1grid1_d75d_j0p1.mod"
D95_OFFENDERS = FOUNDATION / "bgs_d95_financial_root_source_model_geometry_audit_2026_06_26/run/d95_offender_source_model_map.tsv"
D96_BOUNDARY = FOUNDATION / "bgs_d96_exact_author_transform_parity_and_boundary_geometry_audit_2026_06_26/run/d96_boundary_geometry_summary.tsv"

RESULT_JSON = RUN / "d97_source_model_measurement_contract_financial_qe_ridge_result.json"
ANCHOR_TSV = RUN / "d97_contract_anchor_matrix.tsv"
DELTA_TSV = RUN / "d97_yaml_dynare_bridge_delta.tsv"
REPAIR_TSV = RUN / "d97_repair_hypothesis_nodes.tsv"
OBS_TSV = RUN / "d97_observable_contract.tsv"
NODE_CARD = NODE_CARDS / "d97_node_001_source_model_measurement_contract_financial_qe_ridge.md"

REQUIRED_TERMS = {
    "GZSpread": ["GZSpread", "mean_spread", "excessreturnkb", "rho_lk", "sig_lk", "lamb_k"],
    "CB_Bonds_10Y": ["CB_Bonds_10Y", "b10", "rootb1", "rootb2", "rho_qe_b1", "rho_qe_b2", "eps_qe_b"],
    "CBL": ["CBL", "cbl", "rho_cbl", "NU_CBL", "lamb_cbl", "RCBL"],
    "LEV": ["LEV", "N_Y", "D_Y", "lev", "KB_Y", "BB_Y"],
    "fiscal_qe": ["kap_tau", "b(-1)", "B_Y", "G_Y", "QB"],
}

OBSERVABLES = ["GDP", "Cons", "Inv", "Lab", "Infl", "Wage", "FFR", "CB_Bonds_10Y", "CBL", "CB_Loans", "GZSpread"]


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def lines(path: Path) -> list[tuple[int, str]]:
    return [(idx, line.rstrip("\n")) for idx, line in enumerate(path.read_text(encoding="utf-8", errors="ignore").splitlines(), start=1)]


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def find_anchors(named_lines: list[tuple[int, str]], terms: list[str]) -> list[dict[str, Any]]:
    anchors: list[dict[str, Any]] = []
    for line_no, line in named_lines:
        for term in terms:
            if re.search(rf"(?<![A-Za-z0-9_]){re.escape(term)}(?![A-Za-z0-9_])", line):
                text = line.strip()
                kind = "other"
                if text.startswith("~"):
                    kind = "yaml_equation"
                elif "[name=" in text:
                    kind = "dynare_named_equation"
                elif "=" in text and ";" in text:
                    kind = "dynare_equation_or_calibration"
                elif ":" in text:
                    kind = "yaml_mapping_or_prior"
                if "stderr" in text or "var " in text:
                    kind = "measurement_variance"
                anchors.append({"line": line_no, "term": term, "kind": kind, "text": text[:260]})
                break
    return anchors


def observable_contract(yaml_lines: list[tuple[int, str]], mod_lines: list[tuple[int, str]]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    yaml_text = "\n".join(line for _, line in yaml_lines)
    mod_text = "\n".join(line for _, line in mod_lines)
    for obs in OBSERVABLES:
        yaml_hits = find_anchors(yaml_lines, [obs])
        mod_hits = find_anchors(mod_lines, [obs])
        rows.append({
            "observable": obs,
            "source_yaml_count": len(yaml_hits),
            "dynare_bridge_count": len(mod_hits),
            "source_yaml_first": yaml_hits[0]["text"] if yaml_hits else "",
            "dynare_bridge_first": mod_hits[0]["text"] if mod_hits else "",
            "present_in_source_yaml": obs in yaml_text,
            "present_in_dynare_bridge": obs in mod_text,
        })
    return rows


def main() -> None:
    started = time.time()
    NODE_CARDS.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D97",
        "goal": "D97_SOURCE_MODEL_MEASUREMENT_CONTRACT_FINANCIAL_QE_RIDGE",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "non_claims": [
            "no_sampler_runtime",
            "no_source_yaml_edit",
            "no_model_file_edit",
            "no_posterior_convergence",
            "no_final_bgs_truth",
        ],
    }
    required = [SOURCE_YAML, D94_YAML, D90_MOD, D95_OFFENDERS, D96_BOUNDARY]
    missing = [rel(path) for path in required if not path.exists()]
    if missing:
        result["verdict"] = "D97_FINANCIAL_QE_MEASUREMENT_CONTRACT_AUDIT_BLOCKED_WITH_EXACT_REASON"
        result["missing_inputs"] = missing
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return

    source_lines = lines(SOURCE_YAML)
    local_lines = lines(D94_YAML)
    mod_lines = lines(D90_MOD)
    offenders = read_tsv(D95_OFFENDERS)
    boundary = read_tsv(D96_BOUNDARY)

    anchor_rows: list[dict[str, Any]] = []
    delta_rows: list[dict[str, Any]] = []
    for block, terms in REQUIRED_TERMS.items():
        source_anchors = find_anchors(source_lines, terms)
        local_anchors = find_anchors(local_lines, terms)
        mod_anchors = find_anchors(mod_lines, terms)
        for source_name, anchors in [("source_yaml", source_anchors), ("d94_local_yaml", local_anchors), ("d90_dynare_bridge", mod_anchors)]:
            for anchor in anchors[:30]:
                anchor_rows.append({"block": block, "source": source_name, **anchor})
        delta_rows.append({
            "block": block,
            "terms": ",".join(terms),
            "source_yaml_anchor_count": len(source_anchors),
            "d94_local_yaml_anchor_count": len(local_anchors),
            "d90_dynare_bridge_anchor_count": len(mod_anchors),
            "source_to_local_count_match": len(source_anchors) == len(local_anchors),
            "source_to_dynare_bridge_has_anchors": len(mod_anchors) > 0,
            "first_source_anchor": source_anchors[0]["text"] if source_anchors else "",
            "first_dynare_anchor": mod_anchors[0]["text"] if mod_anchors else "",
        })

    obs_rows = observable_contract(source_lines, mod_lines)

    offender_by_param = {row["parameter"]: row for row in offenders}
    boundary_by_param = {row["parameter"]: row for row in boundary}
    repair_rows = [
        {
            "hypothesis_id": "D97-HYP-01",
            "name": "loan_quality_spread_measurement_ridge",
            "source_evidence": "GZSpread maps to mean_spread + excessreturnkb; lamb_k process uses rho_lk and 10*e_lk; rho_lk near upper boundary in D96",
            "offender_evidence": f"rho_lk Rhat={offender_by_param.get('rho_lk', {}).get('smoke_split_rhat','')}; sig_lk Rhat={offender_by_param.get('sig_lk', {}).get('smoke_split_rhat','')}; rho_lk frac>0.98={boundary_by_param.get('rho_lk', {}).get('fraction_above_0p98','')}",
            "next_test": "source-backed measurement/scale audit for GZSpread, excessreturnkb, lamb_k shock scaling 10*e_lk, mean_spread fixing, and Dynare bridge measurement variance",
            "status": "nominated",
        },
        {
            "hypothesis_id": "D97-HYP-02",
            "name": "qe_bond_root_measurement_ridge",
            "source_evidence": "QE bond AR roots rootb1/rootb2 map to rho_qe_b1/root_qe_b2 and CB_Bonds_10Y observable",
            "offender_evidence": f"rootb1 Rhat={offender_by_param.get('rootb1', {}).get('smoke_split_rhat','')}; rootb1 frac>0.98={boundary_by_param.get('rootb1', {}).get('fraction_above_0p98','')}",
            "next_test": "audit QE root parameterization, root ordering, stationarity/boundary handling, and CB_Bonds_10Y measurement contract",
            "status": "nominated",
        },
        {
            "hypothesis_id": "D97-HYP-03",
            "name": "cbl_state_observation_contract_boundary",
            "source_evidence": "CBL observable remains active and NU_CBL depends on rho_cbl/lamb_cbl/OM even when lamb_cbl fixed in D75-D",
            "offender_evidence": f"LEV Rhat={offender_by_param.get('LEV', {}).get('smoke_split_rhat','')}; D89 already warned CBL state/process remains active in paper-zero branches",
            "next_test": "audit CBL observable/state contract jointly with LEV and bank incentive/liquidity rows before active lamb_cbl or posterior claims",
            "status": "nominated",
        },
    ]

    missing_observables = [row["observable"] for row in obs_rows if not (row["present_in_source_yaml"] and row["present_in_dynare_bridge"])]
    zero_anchor_blocks = [row["block"] for row in delta_rows if int(row["d90_dynare_bridge_anchor_count"]) == 0]
    if missing_observables or zero_anchor_blocks:
        verdict = "D97_FINANCIAL_QE_MEASUREMENT_CONTRACT_REPAIR_NODE_NOMINATED"
        recommendation = "Repair/audit required because some observable or bridge anchors are missing."
    else:
        verdict = "D97_FINANCIAL_QE_MEASUREMENT_CONTRACT_REPAIR_NODE_NOMINATED"
        recommendation = "Anchors exist, but D95-D96 offender geometry nominates scale/root/measurement-contract repair nodes before more MCMC."

    write_tsv(ANCHOR_TSV, anchor_rows, ["block", "source", "line", "term", "kind", "text"])
    write_tsv(DELTA_TSV, delta_rows, ["block", "terms", "source_yaml_anchor_count", "d94_local_yaml_anchor_count", "d90_dynare_bridge_anchor_count", "source_to_local_count_match", "source_to_dynare_bridge_has_anchors", "first_source_anchor", "first_dynare_anchor"])
    write_tsv(OBS_TSV, obs_rows, ["observable", "source_yaml_count", "dynare_bridge_count", "source_yaml_first", "dynare_bridge_first", "present_in_source_yaml", "present_in_dynare_bridge"])
    write_tsv(REPAIR_TSV, repair_rows, ["hypothesis_id", "name", "source_evidence", "offender_evidence", "next_test", "status"])

    result.update({
        "missing_observables": missing_observables,
        "zero_anchor_blocks": zero_anchor_blocks,
        "repair_hypotheses": repair_rows,
        "recommendation": recommendation,
        "verdict": verdict,
        "anchor_matrix_rows": len(anchor_rows),
    })
    NODE_CARD.write_text(
        "# D97 Node 001: Source-Model Measurement Contract Financial/QE Ridge\n\n"
        f"Verdict: `{verdict}`.\n\n{recommendation}\n",
        encoding="utf-8",
    )
    result["wall_seconds"] = round(time.time() - started, 6)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

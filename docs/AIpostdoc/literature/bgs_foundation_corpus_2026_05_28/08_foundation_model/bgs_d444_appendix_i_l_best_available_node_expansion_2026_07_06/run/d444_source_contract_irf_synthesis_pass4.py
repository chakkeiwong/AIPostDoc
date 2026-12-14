#!/usr/bin/env python3
"""D444 pass 4: source contracts, IRF summaries, and live-node synthesis.

This pass is deliberately not an exact replication claim. It turns the D444
candidate artifacts into auditable scientific nodes:

- inspect official appendix text anchors;
- inspect YAML shock/observable contracts for I/J/K/L;
- summarize deterministic IRF smoke arrays into comparable diagnostics;
- identify which nodes are candidate outputs, live repair nodes, or concrete
  no-go nodes under current evidence.
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
import os
import platform
import re
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
NODE_DIR = PKG / "node_cards"
FIGDIR = PKG / "generated_figures"
HEARTBEAT = PKG / "d444_heartbeat_ledger.md"

APPENDIX_TEXT = BASE / "bgs_d441_appendix_i_l_reopened_route_and_certificate_closure_2026_07_05/run/res_appendix_boehl24_pdftotext_d441.txt"

YAMLS = {
    "I": BASE / "bgs_d305_appendix_i_endogenous_qe_source_seed_preflight_2026_07_02/local_inputs/bgs_rnk_exo_appendix_i_endogenous_qe_d305_source_seed.yaml",
    "J_2008Q2": BASE / "bgs_d308_appendix_j_strict_prior_scope_repair_2026_07_02/local_inputs/bgs_rnk_exo_appendix_j_strict_1983q1_2008q2_d308.yaml",
    "J_2008Q3": BASE / "bgs_d308_appendix_j_strict_prior_scope_repair_2026_07_02/local_inputs/bgs_rnk_exo_appendix_j_strict_1983q1_2008q3_d308.yaml",
    "K": BASE / "bgs_d306_appendix_j_k_sample_variant_seed_preflight_2026_07_02/local_inputs/bgs_rnk_exo_appendix_k_extended_1983q1_2019q4_d306.yaml",
    "L_scale_0050": BASE / "bgs_d419_appendix_l_contract_sensitivity_followup_2026_07_04/local_inputs/d419_scale_0050.yaml",
    "L_scale_0150": BASE / "bgs_d419_appendix_l_contract_sensitivity_followup_2026_07_04/local_inputs/d419_scale_0150.yaml",
    "L_scale0050_stab_t05_g05": BASE / "bgs_d419_appendix_l_contract_sensitivity_followup_2026_07_04/local_inputs/d419_scale0050_stab_t05_g05.yaml",
}

D434_PROFILE = BASE / "bgs_d434_appendix_i_sigqek_source_boundary_2026_07_05/run/d434_sigqek_profile.tsv"
D444_J_TABLE = RUN / "d444_appendix_j_corrected_table_proxy.tsv"
D444_K_STABILITY = RUN / "d444_appendix_k_ridge_functional_stability.tsv"
D444_L_RANKING = RUN / "d444_appendix_l_contract_variant_ranking.tsv"
D444_IRF_IJK = RUN / "d444_irf_model_load_smoke.tsv"
D444_IRF_L = RUN / "d444_appendix_l_irf_smoke.tsv"

SOURCE_CONTRACT_TSV = RUN / "d444_pass4_source_contracts.tsv"
IRF_SUMMARY_TSV = RUN / "d444_pass4_irf_array_summary.tsv"
NODE_STATUS_TSV = RUN / "d444_pass4_node_status.tsv"
SYNTHESIS_MD = PKG / "d444_pass4_scientific_synthesis.md"
RESULT_JSON = RUN / "d444_pass4_result.json"
MANIFEST_TSV = RUN / "d444_pass4_artifact_manifest.tsv"

SHOCK_NAMES = ["e_qe_k", "e_qe_b", "e_cbl", "e_r", "e_lk"]
QE_PROCESS_NAMES = ["eps_qe_k_GDP", "eps_qe_b_GDP", "cbl", "qe_all"]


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
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return proc.stdout.strip() or "UNKNOWN"


def read_tsv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def json_default(obj: Any) -> Any:
    if isinstance(obj, np.integer):
        return int(obj)
    if isinstance(obj, np.floating):
        return float(obj)
    if isinstance(obj, np.bool_):
        return bool(obj)
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    if isinstance(obj, Path):
        return rel(obj)
    return str(obj)


def appendix_text_snippets() -> dict[str, dict[str, str]]:
    text = APPENDIX_TEXT.read_text(encoding="utf-8", errors="replace")
    snippets = {
        "I": (1844, 2518),
        "J": (2519, 3070),
        "K": (3071, 3684),
        "L": (3685, 4660),
    }
    lines = text.splitlines()
    out: dict[str, dict[str, str]] = {}
    for lane, (start, end) in snippets.items():
        # pdftotext line numbers in previous artifacts are 1-based enough for
        # evidence localization; keep a short machine-readable extract.
        window = "\n".join(lines[max(0, start - 1) : min(len(lines), end)])
        claims = []
        for pattern in [
            r"Tables? [A-Z]\.\d+(?:--[A-Z]\.\d+)?[^\n]*",
            r"Figures? [A-Z]\.\d+(?:--[A-Z]\.\d+)?[^\n]*",
            r"remove the three shock processes[^\n]*",
            r"we re-estimate our model[^\n]*",
            r"full sample from 1983:I until 2019:IV[^\n]*",
            r"borrowing households[^\n]*",
            r"private security and treasury purchases[^\n]*",
        ]:
            claims.extend(match.group(0).strip() for match in re.finditer(pattern, window, re.I))
        out[lane] = {
            "official_text_window": f"{start}-{end}",
            "claims": " | ".join(dict.fromkeys(claims))[:3000],
        }
    return out


def section_after(text: str, header: str) -> str:
    if header not in text:
        return ""
    return text.split(header, 1)[1]


def indented_block_after(text: str, header: str) -> str:
    rest = section_after(text, header)
    if not rest:
        return ""
    lines = rest.splitlines()
    block: list[str] = []
    started = False
    for line in lines:
        if line.strip() and not line.startswith(" ") and started:
            break
        if line.startswith(" ") or line.strip() == "":
            started = True
            block.append(line)
    return "\n".join(block)


def yaml_contract_rows(snippets: dict[str, dict[str, str]]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for key, path in YAMLS.items():
        lane = key.split("_", 1)[0]
        text = path.read_text(encoding="utf-8", errors="replace") if path.exists() else ""
        cov_block = indented_block_after(text, "covariances:")
        obs_block = indented_block_after(text, "observables:")
        prior_block = indented_block_after(text, "prior:")
        shock_status = {}
        for shock in SHOCK_NAMES:
            shock_status[f"{shock}_in_covariances"] = bool(re.search(rf"^\s*{re.escape(shock)}\s*:", cov_block, re.M))
            shock_status[f"{shock}_in_model_text"] = shock in text
        process_status = {}
        for name in QE_PROCESS_NAMES:
            # Capture the last assignment-like line as the effective witness.
            assignments = re.findall(rf"^\s*~\s*{re.escape(name)}\s*=.*$", text, flags=re.M)
            process_status[f"{name}_assignments"] = " || ".join(assignments[-3:])
        observables = [m.group(1) for m in re.finditer(r"^\s*([A-Za-z0-9_]+)\s*:", obs_block, re.M)]
        priors = [m.group(1) for m in re.finditer(r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s*:\s*\[", prior_block, re.M)]
        if lane == "J":
            contract_class = "strict_precrisis_estimation_object_no_qe_shocks"
            if shock_status["e_qe_k_in_covariances"] or shock_status["e_qe_b_in_covariances"]:
                contract_class = "unexpected_j_qe_shock_present"
        elif lane == "I":
            contract_class = "endogenous_qe_estimation_object_with_qe_shocks"
        elif lane == "K":
            contract_class = "extended_sample_estimation_object_with_qe_shocks"
        else:
            contract_class = "appendix_l_conjectural_borrower_variant_with_qe_shocks"
        rows.append(
            {
                "object": key,
                "lane": lane,
                "yaml": rel(path),
                "yaml_exists": path.exists(),
                "official_text_window": snippets.get(lane, {}).get("official_text_window", ""),
                "official_claim_extract": snippets.get(lane, {}).get("claims", ""),
                "contract_class": contract_class,
                "observables": ",".join(observables),
                "prior_count": len(priors),
                **shock_status,
                **process_status,
                "nonclaim": "static source/YAML contract only; not posterior or figure replication",
            }
        )
    return rows


def summarize_npz(path: Path, lane: str, object_name: str, shock: str, source_tsv: str) -> dict[str, Any]:
    data = np.load(path, allow_pickle=True)
    arr = np.asarray(data["irf"], dtype=float)
    columns = [str(x) for x in data.get("columns", np.asarray([], dtype=object))]
    if arr.ndim != 2:
        arr2 = arr.reshape(arr.shape[0], -1)
    else:
        arr2 = arr
    max_abs = float(np.nanmax(np.abs(arr2))) if arr2.size else math.nan
    finite = bool(np.isfinite(arr2).all())
    col_stats: list[str] = []
    for idx, name in enumerate(columns[:12]):
        if idx >= arr2.shape[1]:
            break
        series = arr2[:, idx]
        peak_idx = int(np.nanargmax(np.abs(series))) if series.size else -1
        peak_val = float(series[peak_idx]) if peak_idx >= 0 else math.nan
        final_val = float(series[-1]) if series.size else math.nan
        col_stats.append(f"{name}:peak_t{peak_idx}={peak_val:.6g},final={final_val:.6g}")
    return {
        "lane": lane,
        "object": object_name,
        "shock": shock,
        "array_path": rel(path),
        "source_tsv": source_tsv,
        "finite": finite,
        "shape": "x".join(str(x) for x in arr2.shape),
        "columns": ",".join(columns),
        "max_abs": max_abs,
        "column_peak_summary": " | ".join(col_stats),
        "candidate_use": "figure_style_irf_mechanics_candidate",
        "nonclaim": "deterministic small-shock IRF smoke only; not posterior-band or published-figure replication",
    }


def irf_summary_rows() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for row in read_tsv(D444_IRF_IJK):
        if "generated" not in row.get("status", ""):
            continue
        path = ROOT / row["details"].split("array=", 1)[1]
        rows.append(summarize_npz(path, row["lane"], row["seed"], row["shock"], rel(D444_IRF_IJK)))
    for row in read_tsv(D444_IRF_L):
        if "generated" not in row.get("status", ""):
            continue
        path = ROOT / row["array_path"]
        rows.append(summarize_npz(path, "L", row["variant"], row["shock"], rel(D444_IRF_L)))
    return rows


def i_sigqek_decision() -> tuple[dict[str, Any], str]:
    rows = read_tsv(D434_PROFILE)
    inside = [row for row in rows if row.get("source_region") == "inside_source_interval"]
    outside = [row for row in rows if row.get("source_region") == "outside_source_interval_probe"]
    def lprob(row: dict[str, str]) -> float:
        try:
            return float(row["lprob"])
        except Exception:
            return -math.inf

    best_inside = max(inside, key=lprob) if inside else {}
    best_outside = max(outside, key=lprob) if outside else {}
    gap = lprob(best_outside) - lprob(best_inside) if best_inside and best_outside else math.nan
    status = "still_live_transform_scale_or_missing_posterior_node"
    if math.isfinite(gap) and gap > 2.0:
        next_action = (
            "Profile improves materially outside printed Table I.3 interval; inspect transformed-coordinate, "
            "shock-unit, posterior-draw, and table-reporting possibilities before treating as source inconsistency."
        )
    else:
        next_action = "Printed interval is not materially dominated by outside probes; candidate can be bounded by source interval."
    return (
        {
            "node": "I1_sig_qe_k_transform_constraint",
            "lane": "I",
            "status": status,
            "evidence": rel(D434_PROFILE),
            "best_inside": json.dumps(best_inside, sort_keys=True),
            "best_outside": json.dumps(best_outside, sort_keys=True),
            "outside_minus_inside_lprob_gap": gap,
            "next_action": next_action,
            "nonclaim": "no paper-error claim and no posterior-replication claim",
        },
        next_action,
    )


def node_status_rows(contracts: list[dict[str, Any]], irfs: list[dict[str, Any]]) -> list[dict[str, Any]]:
    i_node, _ = i_sigqek_decision()
    j_contracts = [row for row in contracts if row["lane"] == "J"]
    j_has_qe = any(row["e_qe_k_in_covariances"] or row["e_qe_b_in_covariances"] for row in j_contracts)
    j_rate_irfs = [row for row in irfs if row["lane"] == "J" and row["shock"] == "e_r"]
    i_irfs = [row for row in irfs if row["lane"] == "I"]
    k_irfs = [row for row in irfs if row["lane"] == "K"]
    l_irfs = [row for row in irfs if row["lane"] == "L"]
    k_rows = read_tsv(D444_K_STABILITY)
    k_stable = sum(1 for row in k_rows if row.get("status") == "stable_mechanics_functional")
    k_mod = sum(1 for row in k_rows if row.get("status") == "moderately_stable_mechanics_functional")
    k_unstable = sum(1 for row in k_rows if row.get("status") == "unstable_or_ridge_sensitive_functional")
    l_rows = read_tsv(D444_L_RANKING)
    l_finite = sum(1 for row in l_rows if row.get("rank_status") == "finite_conjectural_surface")
    l_nogo = sum(1 for row in l_rows if "no_go" in row.get("rank_status", ""))
    j_table_rows = read_tsv(D444_J_TABLE)
    rows = [
        i_node,
        {
            "node": "I2_endogenous_qe_candidate_table",
            "lane": "I",
            "status": "candidate_output_but_not_posterior_table",
            "evidence": f"{rel(D434_PROFILE)}; {rel(RUN / 'd444_candidate_table_style_summary.tsv')}",
            "next_action": "Use D434/D444 table proxy as best source-root-projected candidate; keep sigma_qe_k tension visible.",
            "nonclaim": "not Tables I.2-I.3 replication",
        },
        {
            "node": "I3_author_template_irf_counterfactual_adaptation",
            "lane": "I",
            "status": "candidate_irf_output",
            "evidence": rel(IRF_SUMMARY_TSV),
            "next_action": f"{len(i_irfs)} deterministic I IRF arrays exist; next node is scale-to-published-figure protocol or counterfactual extraction.",
            "nonclaim": "not Figures I.9-I.10 replication",
        },
        {
            "node": "J1_endpoint_dual_table_comparison",
            "lane": "J",
            "status": "candidate_output_corrected",
            "evidence": rel(D444_J_TABLE),
            "next_action": f"{len(j_table_rows)} corrected endpoint proxy rows; 2008Q3 is covariance-frontier nominee, 2008Q2 remains table-label endpoint.",
            "nonclaim": "not Tables J.4-J.5 posterior table replication",
        },
        {
            "node": "J2_endpoint_irf_template_adaptation",
            "lane": "J",
            "status": "partial_candidate_and_new_live_node",
            "evidence": f"{rel(SOURCE_CONTRACT_TSV)}; {rel(IRF_SUMMARY_TSV)}",
            "next_action": (
                f"{len(j_rate_irfs)} strict-J rate-shock IRF arrays exist, but strict J has no QE purchase shocks. "
                "Open J5: construct/test source-backed pre-crisis IRF object with fixed-root reintroduced QE purchase shocks."
            ),
            "nonclaim": "strict J e_r smoke is not Figures J.11-J.12; QE figure route remains live",
        },
        {
            "node": "J5_precrisis_reintroduced_qe_irf_object",
            "lane": "J",
            "status": "open_new_reasonable_node",
            "evidence": rel(SOURCE_CONTRACT_TSV),
            "next_action": (
                "Paper says pre-crisis estimation removes Fed balance-sheet shock processes and observables, "
                "but Figures J.11-J.12 are QE purchase-shock IRFs with fixed roots. Test a package-local "
                "IRF-only object: strict J estimated parameters plus baseline purchase-shock equations/covariances "
                "with root1=0.95/root2=0.85 and no QE observables in likelihood."
            ),
            "nonclaim": "this would be a conjectural figure-route reconstruction, not same-object posterior replication",
        },
        {
            "node": "J3_endpoint_authority_delta",
            "lane": "J",
            "status": "partial_candidate_output",
            "evidence": rel(SOURCE_CONTRACT_TSV),
            "next_action": "Official text says 1983:I to 2008:III, while table caption says 1983:I to 2008:II; keep both endpoints live until figure-route test distinguishes them.",
            "nonclaim": "no official endpoint authority recovered",
        },
        {
            "node": "K1_K2_ridge_aware_functionals",
            "lane": "K",
            "status": "candidate_output_ranked",
            "evidence": rel(D444_K_STABILITY),
            "next_action": f"K mechanics screen: {k_stable} stable, {k_mod} moderately stable, {k_unstable} unstable/ridge-sensitive; map stable/moderate subset to Table K.6-K.7 language.",
            "nonclaim": "not posterior convergence or Tables K.6-K.7 replication",
        },
        {
            "node": "K3_ridge_irf_counterfactual_protocol",
            "lane": "K",
            "status": "candidate_irf_output_and_counterfactual_still_live",
            "evidence": rel(IRF_SUMMARY_TSV),
            "next_action": f"{len(k_irfs)} deterministic K purchase/liquidity IRFs exist; next node is ridge-aware counterfactual/no-QE extraction protocol for Figure K.13.",
            "nonclaim": "not Figures K.13-K.15 posterior bands",
        },
        {
            "node": "L1_L2_contract_grid_and_table_candidate",
            "lane": "L",
            "status": "candidate_output_ranked",
            "evidence": rel(D444_L_RANKING),
            "next_action": f"{l_finite} finite conjectural L surfaces and {l_nogo} setup no-go variants; use scale_0050 as best finite candidate unless further contract evidence overturns it.",
            "nonclaim": "not Table L.8 posterior table replication",
        },
        {
            "node": "L3_borrower_counterfactual_template_adaptation",
            "lane": "L",
            "status": "candidate_irf_output_and_counterfactual_still_live",
            "evidence": rel(IRF_SUMMARY_TSV),
            "next_action": f"{len(l_irfs)} deterministic L IRF arrays exist; next node is no-QE/counterfactual extraction from best finite contract.",
            "nonclaim": "not Figures L.16-L.17 replication",
        },
    ]
    # Make the absence itself explicit, not hidden in prose.
    if not j_has_qe:
        rows.append(
            {
                "node": "J4_no_go_if_irf_requires_missing_sampler",
                "lane": "J",
                "status": "concrete_no_go_for_strict_j_same_object_qe_shock_irf",
                "evidence": rel(SOURCE_CONTRACT_TSV),
                "next_action": "Do not try to shock e_qe_k/e_qe_b inside strict-J estimation YAML; pursue J5 reintroduced-QE IRF-only object instead.",
                "nonclaim": "no claim that Appendix J figures are wrong; only strict-J YAML cannot be the QE-shock figure object",
            }
        )
    return rows


def write_synthesis(contracts: list[dict[str, Any]], irfs: list[dict[str, Any]], statuses: list[dict[str, Any]]) -> None:
    i_node, i_next = i_sigqek_decision()
    j_contract = [row for row in contracts if row["lane"] == "J"][0]
    k_rows = read_tsv(D444_K_STABILITY)
    l_rows = read_tsv(D444_L_RANKING)
    text = f"""# D444 Pass 4 Scientific Synthesis

Date: 2026-07-06 HKT

Verdict: `D444_PASS4_EXPANDS_I_L_NODES_GOAL_STILL_ACTIVE`

D443 blocked exact same-object public posterior/output routes. D444 pass 4
keeps the scientific reconstruction frontier open. The new result is that
several lanes now have candidate table-style or figure-style mechanics
outputs, while a smaller number of source-backed nodes remain live and should
be pursued next.

## Appendix I

The official appendix defines the endogenous-QE robustness model in equations
I.1--I.2, reports Tables I.2--I.3, and states that the benchmark model is nested
when the QE feedback coefficients are zero. The package-local Appendix I YAML
contains the QE shock covariances `e_qe_b`, `e_qe_k`, and `e_cbl`, the QE
observables, and the feedback-rule parameters.

The live tension is not that Appendix I is impossible. It is that the
package-local likelihood profile for `sig_qe_k` improves beyond the printed
Table I.3 95 percent endpoint. Current decision: `{i_node['status']}`.
The immediate scientific interpretation is:

{i_next}

Pass 4 also confirms that D444 has deterministic small-shock IRF arrays for
the Appendix I candidate. These are useful mechanics figures, not posterior
bands and not Figures I.9--I.10.

## Appendix J

The official appendix says that the pre-crisis robustness exercise re-estimates
the model from 1983:I to 2008:III, removes the three Fed balance-sheet shock
processes and their observables from estimation, fixes the QE roots at values
close to the main-sample estimates, and then reports Figures J.11--J.12 as
purchase-shock impulse responses.

The strict package-local J YAMLs match the estimation-removal part: they set
`cbl = 0`, `qe_all = 0`, force the purchase processes to zero, and do not define
`e_qe_b` or `e_qe_k` in the covariance block. Therefore the strict J estimation
YAML is a defensible table-object reconstruction, but it cannot by itself be
the QE-shock IRF object. This is a concrete no-go for shocking `e_qe_k` or
`e_qe_b` inside strict J.

The live and scientifically reasonable new node is `J5`: construct/test a
package-local IRF-only object that uses the strict-J estimated parameters and
sample-window table object, but reintroduces the fixed-root QE purchase shock
processes only for the IRF experiment. That is an almost-replication conjecture,
not a same-object posterior claim.

## Appendix K

The official appendix describes the extended sample, 1983:I--2019:IV, reports
Tables K.6--K.7, and displays QE counterfactual and purchase-shock IRFs in
Figures K.13--K.15. D444 has a mechanics-functional screen from D370 and
deterministic K IRF arrays. Stable/moderate/unstable functional counts from the
screen are:

- stable: {sum(1 for row in k_rows if row.get('status') == 'stable_mechanics_functional')}
- moderately stable: {sum(1 for row in k_rows if row.get('status') == 'moderately_stable_mechanics_functional')}
- unstable or ridge-sensitive: {sum(1 for row in k_rows if row.get('status') == 'unstable_or_ridge_sensitive_functional')}

The right next move is not to claim posterior convergence. It is to build a
ridge-aware Appendix K candidate table that separates stable functionals from
ridge-sensitive functionals, and then test a no-QE counterfactual extraction
for Figure K.13.

## Appendix L

The official appendix adds borrowing households and private-loan bank assets,
reports Table L.8, and repeats the QE counterfactuals in Figures L.16--L.17.
D444 now ranks the finite contract variants and has 12 deterministic Appendix L
IRF smokes. Contract ranking counts:

- finite conjectural surfaces: {sum(1 for row in l_rows if row.get('rank_status') == 'finite_conjectural_surface')}
- setup no-go variants: {sum(1 for row in l_rows if 'no_go' in row.get('rank_status', ''))}

The best current L surface is conjectural rather than author-equivalent. The
next live node is a no-QE/counterfactual extraction from the best finite
contract, with the remaining model-contract differences stated explicitly.

## Node Status Table

| node | lane | status | next action |
| --- | --- | --- | --- |
"""
    for row in statuses:
        text += f"| `{row['node']}` | {row['lane']} | `{row['status']}` | {row['next_action']} |\n"
    text += f"""

## Artifacts

- Source/YAML contracts: `{rel(SOURCE_CONTRACT_TSV)}`
- IRF array summaries: `{rel(IRF_SUMMARY_TSV)}`
- Node statuses: `{rel(NODE_STATUS_TSV)}`

## Nonclaims

- No exact same-object Appendix I--L replication is claimed.
- No posterior convergence is claimed for I--L.
- No published-paper error is claimed from these conjectural nodes.
- Deterministic IRF smokes are mechanics evidence, not posterior-band figures.
- The D444 goal remains active because J5, I1, K counterfactual extraction, and
  L counterfactual extraction remain scientifically reasonable live nodes.
"""
    SYNTHESIS_MD.write_text(text, encoding="utf-8")


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    FIGDIR.mkdir(parents=True, exist_ok=True)
    snippets = appendix_text_snippets()
    contracts = yaml_contract_rows(snippets)
    irfs = irf_summary_rows()
    statuses = node_status_rows(contracts, irfs)
    write_tsv(
        SOURCE_CONTRACT_TSV,
        contracts,
        [
            "object",
            "lane",
            "yaml",
            "yaml_exists",
            "official_text_window",
            "official_claim_extract",
            "contract_class",
            "observables",
            "prior_count",
            *[f"{shock}_in_covariances" for shock in SHOCK_NAMES],
            *[f"{shock}_in_model_text" for shock in SHOCK_NAMES],
            *[f"{name}_assignments" for name in QE_PROCESS_NAMES],
            "nonclaim",
        ],
    )
    write_tsv(
        IRF_SUMMARY_TSV,
        irfs,
        [
            "lane",
            "object",
            "shock",
            "array_path",
            "source_tsv",
            "finite",
            "shape",
            "columns",
            "max_abs",
            "column_peak_summary",
            "candidate_use",
            "nonclaim",
        ],
    )
    write_tsv(
        NODE_STATUS_TSV,
        statuses,
        ["node", "lane", "status", "evidence", "best_inside", "best_outside", "outside_minus_inside_lprob_gap", "next_action", "nonclaim"],
    )
    write_synthesis(contracts, irfs, statuses)
    manifest_rows = []
    for path in [SOURCE_CONTRACT_TSV, IRF_SUMMARY_TSV, NODE_STATUS_TSV, SYNTHESIS_MD, RESULT_JSON]:
        if path.exists():
            manifest_rows.append({"artifact": rel(path), "sha256": sha256(path), "bytes": path.stat().st_size})
    write_tsv(MANIFEST_TSV, manifest_rows, ["artifact", "sha256", "bytes"])
    result = {
        "verdict": "D444_PASS4_EXPANDS_I_L_NODES_GOAL_STILL_ACTIVE",
        "git_commit": git_commit(),
        "python": sys.executable,
        "platform": platform.platform(),
        "elapsed_seconds": round(time.time() - started, 6),
        "source_contract_rows": len(contracts),
        "irf_summary_rows": len(irfs),
        "node_status_rows": len(statuses),
        "open_or_live_nodes": [row for row in statuses if "open" in row["status"] or "still_live" in row["status"] or "counterfactual_still_live" in row["status"] or "new_live" in row["status"]],
        "artifacts": {row["artifact"]: row["sha256"] for row in manifest_rows},
        "nonclaims": [
            "not_exact_appendix_i_l_replication",
            "not_posterior_convergence",
            "not_paper_error",
            "not_goal_complete",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    with HEARTBEAT.open("a", encoding="utf-8") as handle:
        handle.write(
            f"""

## 2026-07-06 Pass 4

- Inspected official Appendix I--L text anchors and YAML shock contracts.
- Confirmed strict Appendix J estimation objects remove QE shocks and therefore cannot be directly shocked by `e_qe_k`/`e_qe_b`.
- Opened J5: source-backed pre-crisis IRF-only object with fixed-root reintroduced QE purchase shocks.
- Summarized {len(irfs)} deterministic IRF arrays across I/J/K/L.
- Wrote synthesis: `{rel(SYNTHESIS_MD)}`.
- Goal status: still active; this is not scientific exhaustion.
"""
        )
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

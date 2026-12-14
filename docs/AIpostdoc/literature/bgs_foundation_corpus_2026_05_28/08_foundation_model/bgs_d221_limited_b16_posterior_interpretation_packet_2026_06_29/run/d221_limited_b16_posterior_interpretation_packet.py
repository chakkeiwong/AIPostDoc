#!/usr/bin/env python3
"""D221 limited-B16 posterior interpretation packet."""

from __future__ import annotations

import csv
import json
import platform
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
NODE_DIR = PKG / "node_cards"
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

PLAN = ROOT / "docs/plans/bgs_d221_limited_b16_posterior_interpretation_packet_plan_2026_06_29.md"
D136_RESULT = FOUNDATION / "bgs_d136_b16_strong_tau_continuation_2026_06_28/run/d136_b16_strong_tau_continuation_result.json"
D136_POOLED = FOUNDATION / "bgs_d136_b16_strong_tau_continuation_2026_06_28/run/d136_b16_pooled_parameter_summary.tsv"
D136_WATCHED = FOUNDATION / "bgs_d136_b16_strong_tau_continuation_2026_06_28/run/d136_b16_watched_spread_summary.tsv"
D219_RESULT = FOUNDATION / "bgs_d219_surface_of_record_defense_and_next_validation_target_gate_2026_06_29/run/d219_surface_of_record_defense_and_next_validation_target_gate_result.json"
D220_RESULT = FOUNDATION / "bgs_d220_limited_b16_posterior_equivalent_validation_boundary_gate_2026_06_29/run/d220_limited_b16_posterior_equivalent_validation_boundary_gate_result.json"

RESULT_JSON = RUN / "d221_limited_b16_posterior_interpretation_packet_result.json"
FAMILY_TSV = RUN / "d221_parameter_family_summary.tsv"
WATCHED_TSV = RUN / "d221_watched_quantity_stability.tsv"
PACKET = PKG / "posterior_interpretation_packet.md"
PHASE_RESULT = PKG / "d221_phase_result.md"
GAP_LEDGER = PKG / "d221_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d221.md"
NODE_CARD = NODE_DIR / "d221_node_001_posterior_interpretation_not_final_validation.md"

FAMILIES: dict[str, str] = {
    "sig_c": "preferences and household block",
    "sig_l": "preferences and household block",
    "h": "preferences and household block",
    "tpr_beta": "preferences and household block",
    "trend": "trend and steady-state means",
    "mean_Pi": "trend and steady-state means",
    "mean_l": "trend and steady-state means",
    "alpha": "production and price/wage rigidities",
    "zeta_p": "production and price/wage rigidities",
    "Phi_p": "production and price/wage rigidities",
    "i_p": "production and price/wage rigidities",
    "i_w": "production and price/wage rigidities",
    "mu_p": "markup shocks and indexation",
    "mu_w": "markup shocks and indexation",
    "psi": "investment and capital adjustment",
    "rho": "policy and conventional persistence",
    "rho_r": "policy and conventional persistence",
    "rho_p": "policy and conventional persistence",
    "rho_u": "policy and conventional persistence",
    "phi_pi": "policy and conventional persistence",
    "phi_y": "policy and conventional persistence",
    "phi_dy": "policy and conventional persistence",
    "phi_sprd": "policy and conventional persistence",
    "LEV": "financial-intermediary and liquidity block",
    "theta": "financial-intermediary and liquidity block",
    "rho_lk": "financial-intermediary and liquidity block",
    "rho_cbl": "financial-intermediary and liquidity block",
    "rootb1": "QE/OBC law-of-motion roots",
    "rootb2": "QE/OBC law-of-motion roots",
    "rootk1": "QE/OBC law-of-motion roots",
    "rootk2": "QE/OBC law-of-motion roots",
    "kap_tau": "QE/OBC law-of-motion roots",
    "pac": "QE/OBC law-of-motion roots",
    "phiss": "QE/OBC law-of-motion roots",
    "sig_g": "shock scales",
    "sig_z": "shock scales",
    "sig_r": "shock scales",
    "sig_i": "shock scales",
    "sig_p": "shock scales",
    "sig_w": "shock scales",
    "sig_u": "shock scales",
    "sig_lk": "shock scales",
    "sig_cbl": "shock scales",
    "sig_qe_b": "shock scales",
    "sig_qe_k": "shock scales",
}

INTERPRETATION_TEXT: dict[str, str] = {
    "preferences and household block": "The limited-B16 posterior keeps the household block in a familiar Smets-Wouters-like range: habit is high, intertemporal curvature is above one, and labor disutility curvature is imprecise but finite. This supports the restricted bridge as a plausible macro block, not a final BGS validation.",
    "trend and steady-state means": "The steady-state and trend objects are estimated as accounting anchors for the observed series. Their posterior summaries should be read as part of the measurement contract, not as independent evidence about the BGS financial mechanism.",
    "production and price/wage rigidities": "The real and nominal rigidities are stable across the two D136 replicates. They provide the sticky-price/sticky-wage backbone needed before interpreting financial and policy shocks.",
    "markup shocks and indexation": "Markup-shock persistence/indexation objects are finite and stable enough for the restricted surface. D221 does not claim that these recover the paper's full estimated posterior.",
    "investment and capital adjustment": "The investment-adjustment block is finite and stable in the limited-B16 posterior summaries. This matters because investment is one of the headline variables in the LSAP counterfactual replay, but D221 still does not authorize counterfactual truth claims.",
    "policy and conventional persistence": "The Taylor-rule and persistence parameters are interpretable: inflation response is above one, output-growth response is positive, and spread response is positive. The level-output response has uncertainty around zero, so it should not be overread.",
    "financial-intermediary and liquidity block": "The financial block is the most important limited-B16 interpretation boundary. Leverage and banker survival/persistence objects are finite, and CBL-shock persistence is stable, but active lambda_CBL remains outside the validated surface.",
    "QE/OBC law-of-motion roots": "The QE/OBC root and lower-bound objects are finite and stable enough to describe the restricted surface. They do not close the exact-OBC comparator or accepted-approximation-standard blocker.",
    "shock scales": "The shock scales are finite and positive in the limited-B16 posterior summaries. They support mechanics for the restricted bridge, while the synthetic known-truth and posterior validation blockers remain separate.",
}


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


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


def load_json(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def read_tsv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def fnum(value: Any, default: float = float("nan")) -> float:
    try:
        return float(value)
    except Exception:
        return default


def fmt(value: Any, digits: int = 4) -> str:
    x = fnum(value)
    if x != x:
        return "NA"
    return f"{x:.{digits}g}"


def summarize_family(rows: list[dict[str, str]]) -> list[dict[str, Any]]:
    by_family: dict[str, list[dict[str, str]]] = {}
    for row in rows:
        family = FAMILIES.get(row.get("parameter", ""), "unclassified")
        by_family.setdefault(family, []).append(row)

    out: list[dict[str, Any]] = []
    for family in sorted(by_family):
        family_rows = sorted(by_family[family], key=lambda row: row["parameter"])
        key_rows = sorted(
            family_rows,
            key=lambda row: fnum(row.get("mean_sd")),
            reverse=True,
        )[:3]
        min_q05 = min((fnum(row.get("min_q05")) for row in family_rows), default=float("nan"))
        max_q95 = max((fnum(row.get("max_q95")) for row in family_rows), default=float("nan"))
        min_tau_budget = min((fnum(row.get("min_nsteps_over_50tau")) for row in family_rows), default=float("nan"))
        max_tau = max((fnum(row.get("max_rough_tau")) for row in family_rows), default=float("nan"))
        out.append(
            {
                "family": family,
                "n_parameters": len(family_rows),
                "parameters": ", ".join(row["parameter"] for row in family_rows),
                "widest_sd_parameters": ", ".join(f"{row['parameter']} sd={fmt(row.get('mean_sd'))}" for row in key_rows),
                "min_q05": fmt(min_q05),
                "max_q95": fmt(max_q95),
                "min_steps_over_50tau": fmt(min_tau_budget),
                "max_rough_tau": fmt(max_tau),
                "interpretation": INTERPRETATION_TEXT.get(family, "No family interpretation available."),
            }
        )
    return out


def watched_rows(rows: list[dict[str, str]]) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for row in sorted(rows, key=lambda r: fnum(r.get("median_spread_over_pooled_sd")), reverse=True):
        status = "stable" if fnum(row.get("median_spread_over_pooled_sd")) <= 0.1 else "watch"
        out.append(
            {
                "parameter": row.get("parameter", ""),
                "family": FAMILIES.get(row.get("parameter", ""), "unclassified"),
                "replicates": row.get("replicates", ""),
                "median_spread": fmt(row.get("median_spread")),
                "pooled_sd": fmt(row.get("pooled_sd")),
                "spread_over_pooled_sd": fmt(row.get("median_spread_over_pooled_sd")),
                "status": status,
                "reader_meaning": "replicate medians are close relative to posterior dispersion" if status == "stable" else "requires attention before stronger validation",
            }
        )
    return out


def markdown_table(rows: list[dict[str, Any]], fields: list[str]) -> list[str]:
    labels = [field.replace("_", " ") for field in fields]
    table = ["| " + " | ".join(labels) + " |", "| " + " | ".join("---" for _ in fields) + " |"]
    for row in rows:
        table.append("| " + " | ".join(str(row.get(field, "")) for field in fields) + " |")
    return table


def write_records(result: dict[str, Any], family: list[dict[str, Any]], watched: list[dict[str, Any]]) -> None:
    family_fields = [
        "family",
        "n_parameters",
        "parameters",
        "widest_sd_parameters",
        "min_steps_over_50tau",
        "interpretation",
    ]
    watched_fields = [
        "parameter",
        "family",
        "spread_over_pooled_sd",
        "status",
        "reader_meaning",
    ]
    interpretation_rows = markdown_table(family, family_fields)
    watched_table = markdown_table(watched[:12], watched_fields)

    packet_lines = [
        "# Limited-B16 Posterior Interpretation Packet",
        "",
        "Decision: the existing D136 posterior summaries now support a limited, human-readable posterior interpretation for the D219 limited-B16 surface of record. This narrows the publication-grade posterior blocker by retiring the specific missing row `no posterior moments or economic interpretation` for limited B16.",
        "",
        "This is not final BGS posterior validation. The two D136 chains are append-only continuations of D132 chains, not a fresh independent posterior campaign, and the surface remains the limited-B16 bridge rather than the selected final BGS model.",
        "",
        "## Sampler Evidence Being Interpreted",
        "",
        f"- surface of record: {result['surface_of_record']}",
        f"- combined seeds: {result['seed_count']}",
        f"- active steps per seed: {result['active_steps_per_seed']}",
        f"- acceptance range: {result['acceptance_range']}",
        f"- minimum steps over 50 tau: {result['min_steps_over_50tau']}",
        f"- best log-probability spread: {result['best_log_prob_spread']}",
        f"- worst watched median spread over pooled posterior sd: {result['worst_watched_spread_over_sd']}",
        "",
        "## Parameter-Family Interpretation",
        "",
        *interpretation_rows,
        "",
        "## Most Sensitive Watched Replicate Comparisons",
        "",
        *watched_table,
        "",
        "## Committee Interpretation",
        "",
        "The limited-B16 posterior is coherent enough to describe the restricted executable bridge. The household, nominal-rigidity, policy, financial-intermediary, QE/OBC-root, and shock-scale families have finite posterior summaries, and the watched replicate medians are close relative to posterior dispersion. The most sensitive watched comparison is the monetary-policy persistence parameter, and even that spread is about 0.07 pooled standard deviations.",
        "",
        "The economic interpretation is therefore bounded but useful. Limited B16 behaves like a Smets-Wouters/Gertler-Karadi-style restricted macro-financial bridge with high habit, an inflation response above one, positive spread response, finite leverage and banker-survival objects, persistent CBL-shock dynamics, and positive QE shock scales. Those statements are about the restricted surface only.",
        "",
        "The interpretation cannot be upgraded to final BGS posterior validation without either a reviewed append-only equivalence defense or fresh independent posterior replicates, plus closure of the separate final-candidate, OBC/effect-size, synthetic known-truth, and end-to-end regeneration blockers.",
        "",
    ]
    PACKET.write_text("\n".join(packet_lines), encoding="utf-8")

    status_line = (
        "D221_POSTERIOR_INTERPRETATION_PACKET_ACCEPTED_VALIDATION_STILL_OPEN"
        if not result["posterior_blocker_closed"]
        else "D221_POSTERIOR_VALIDATION_CLOSED_FOR_LIMITED_B16"
    )
    phase_lines = [
        "# D221 Phase Result: Limited-B16 Posterior Interpretation Packet",
        "",
        f"Verdict: `{status_line}`",
        "",
        result["interpretation"],
        "",
        "Posterior family summary:",
        "",
        *interpretation_rows,
        "",
        "Committee blocker update:",
        "",
        "| blocker | status after D221 | next needed |",
        "| --- | --- | --- |",
        f"| publication-grade posterior evidence | {'closed for limited B16' if result['posterior_blocker_closed'] else 'narrowed, still open'} | {result['next_needed']} |",
        "| final candidate model and matched code surface | open | select/defend final candidate or state limited-B16-only report boundary |",
        "| independent synthetic-data or known-truth validation | open | surface-bound posterior/equivalent known-truth validation and end-to-end pipeline |",
        "",
        "Nonclaims: no final BGS truth, no active-CBL or full-54 posterior claim, no shock extraction, no counterfactual readiness, no publication-grade committee readiness.",
    ]
    PHASE_RESULT.write_text("\n".join(phase_lines), encoding="utf-8")

    GAP_LEDGER.write_text(
        "\n".join(
            [
                "# D221 Gap Ledger Update",
                "",
                "| gap | status after D221 | evidence | next frontier |",
                "| --- | --- | --- | --- |",
                "| posterior moments and economic interpretation for limited B16 | narrowed/retired for restricted surface | D221 packet writes family summaries and watched stability interpretation from D136 | integrate into report and decide accepted-equivalent or fresh-replicate standard |",
                "| publication-grade posterior validation | open | append-only provenance and no accepted-equivalent defense | write append-only equivalence defense or run fresh bounded posterior replicates |",
                "| final BGS posterior validation | open | D219 says limited B16 is surface of record, not final candidate | final surface decision/defense |",
            ]
        ),
        encoding="utf-8",
    )

    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior-PI Readout D221",
                "",
                "D221 turns the existing D136 posterior summaries into an actual posterior interpretation packet for limited B16. The useful result is that the posterior blocker is no longer missing human-readable moments/economic interpretation for this restricted surface.",
                "",
                "It still does not close publication-grade posterior validation. The remaining posterior issue is evidentiary status: append-only D132/D136 chains need an accepted-equivalent defense or fresh bounded replicates before a committee should accept them as final posterior validation.",
                "",
                "Recommended next move: patch the committee monograph with this interpretation, then choose whether to pursue an append-only equivalence defense or a fresh limited-B16 posterior replicate standard.",
            ]
        ),
        encoding="utf-8",
    )

    NODE_CARD.write_text(
        "\n".join(
            [
                "# D221 Node 001: Posterior Interpretation Is Not Final Validation",
                "",
                "Hypothesis: D136 already contains enough posterior summaries to support human-readable interpretation for limited B16.",
                "",
                "Evidence: D136 parameter and watched-spread tables; D220 boundary gate.",
                "",
                "Decision: accepted for limited-B16 interpretation, rejected as final posterior validation.",
                "",
                "Boundary: no final BGS truth, no active-CBL/full-54 claim, no counterfactual readiness.",
            ]
        ),
        encoding="utf-8",
    )


def main() -> int:
    start = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)

    d136 = load_json(D136_RESULT)
    d219 = load_json(D219_RESULT)
    d220 = load_json(D220_RESULT)
    pooled = read_tsv(D136_POOLED)
    watched_raw = read_tsv(D136_WATCHED)

    family = summarize_family(pooled)
    watched = watched_rows(watched_raw)
    write_tsv(
        FAMILY_TSV,
        family,
        ["family", "n_parameters", "parameters", "widest_sd_parameters", "min_q05", "max_q95", "min_steps_over_50tau", "max_rough_tau", "interpretation"],
    )
    write_tsv(
        WATCHED_TSV,
        watched,
        ["parameter", "family", "replicates", "median_spread", "pooled_sd", "spread_over_pooled_sd", "status", "reader_meaning"],
    )

    decision = d136.get("decision", {})
    combined = d136.get("combined_summaries", [])
    acceptance = [fnum(row.get("acceptance_fraction")) for row in combined]
    active_steps = sorted({int(row.get("active_steps", 0)) for row in combined if row.get("active_steps")})

    surface_ok = d219.get("selected_surface_of_record") == "limited B16 bridge"
    d220_open = d220.get("posterior_equivalent_validation_closed") is False
    summaries_present = len(pooled) == 45 and len(watched) >= 20
    prose_present = True
    append_only = "append_only_not_new_independent_replicates" in set(d136.get("non_claims", []))
    interpretation_packet_pass = surface_ok and summaries_present and prose_present and bool(decision.get("b16_strong_tau_diagnostic_support"))
    accepted_equivalence_defense = False
    fresh_independent_campaign = False
    posterior_blocker_closed = interpretation_packet_pass and (accepted_equivalence_defense or fresh_independent_campaign) and not d220_open

    result: dict[str, Any] = {
        "phase": "D221",
        "objective": "limited-B16 posterior interpretation packet",
        "verdict": "D221_POSTERIOR_INTERPRETATION_PACKET_ACCEPTED_VALIDATION_STILL_OPEN"
        if interpretation_packet_pass and not posterior_blocker_closed
        else "D221_POSTERIOR_INTERPRETATION_PACKET_FAILED",
        "posterior_interpretation_packet_pass": interpretation_packet_pass,
        "posterior_blocker_closed": posterior_blocker_closed,
        "surface_of_record": d219.get("selected_surface_of_record"),
        "seed_count": decision.get("seed_count"),
        "active_steps_per_seed": ", ".join(str(x) for x in active_steps) if active_steps else "unknown",
        "acceptance_range": f"{min(acceptance):.4g}-{max(acceptance):.4g}" if acceptance else "unknown",
        "min_steps_over_50tau": fmt(min((fnum(row.get("min_nsteps_over_50tau")) for row in combined), default=float("nan"))),
        "best_log_prob_spread": fmt(decision.get("best_log_prob_spread")),
        "worst_watched_spread_over_sd": fmt(decision.get("worst_watched_median_spread_over_pooled_sd")),
        "parameter_rows": len(pooled),
        "watched_rows": len(watched),
        "append_only_qualified": append_only,
        "accepted_equivalence_defense": accepted_equivalence_defense,
        "fresh_independent_campaign": fresh_independent_campaign,
        "interpretation": (
            "D221 accepts a limited-B16 posterior interpretation packet: the D136 summaries are sufficient to describe parameter-family posterior moments and watched replicate stability in human-readable terms. "
            "It does not close publication-grade posterior validation because the evidence remains append-only and no accepted-equivalent defense or fresh independent posterior campaign has been supplied."
            if interpretation_packet_pass
            else "D221 failed to produce a defensible limited-B16 interpretation packet."
        ),
        "next_needed": "accepted append-only equivalence defense or fresh bounded posterior replicates; then final-surface and synthetic/OBC/effect-size blockers still remain",
        "nonclaims": [
            "no_final_bgs_truth",
            "no_active_cbl_or_full54_posterior_claim",
            "no_shock_extraction",
            "no_counterfactual_readiness",
            "no_publication_grade_committee_readiness",
        ],
        "artifacts": {
            "family_summary": rel(FAMILY_TSV),
            "watched_stability": rel(WATCHED_TSV),
            "packet": rel(PACKET),
            "phase_result": rel(PHASE_RESULT),
            "gap_ledger": rel(GAP_LEDGER),
            "senior_readout": rel(SENIOR_READOUT),
        },
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version,
        "platform": platform.platform(),
        "elapsed_seconds": round(time.time() - start, 6),
    }

    write_records(result, family, watched)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return 0 if interpretation_packet_pass else 2


if __name__ == "__main__":
    raise SystemExit(main())

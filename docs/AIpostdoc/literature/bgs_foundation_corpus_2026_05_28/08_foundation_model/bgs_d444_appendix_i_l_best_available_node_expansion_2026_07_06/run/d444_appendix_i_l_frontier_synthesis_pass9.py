#!/usr/bin/env python3
"""D444 pass 9: frontier synthesis for Appendix I--L.

This pass converts D444 node evidence into a ranked scientific frontier:
which candidate outputs are now available, which exact claims remain blocked,
and which nodes remain genuinely live. It does not create a final committee
report; it prepares the evidence for a report patch.
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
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
FRONTIER = PKG / "d444_node_frontier.md"
HEARTBEAT = PKG / "d444_heartbeat_ledger.md"

J_TABLE = RUN / "d444_appendix_j_corrected_table_proxy.tsv"
J5_SUMMARY = RUN / "d444_pass5_appendix_j_reintroduced_qe_summary.tsv"
J5_IRF = RUN / "d444_pass5_appendix_j_reintroduced_qe_irf.tsv"
I_PROFILE = RUN / "d444_pass6_appendix_i_sigqek_summary.tsv"
I_SCALE = RUN / "d444_pass7_appendix_i_scale_probe.tsv"
K_STABILITY = RUN / "d444_appendix_k_ridge_functional_stability.tsv"
L_RANKING = RUN / "d444_appendix_l_contract_variant_ranking.tsv"
KL_EFFECTS = RUN / "d444_pass8_k_l_linear_counterfactual_effects.tsv"
KL_BOUNDARY = RUN / "d444_pass8_k_l_nonlinear_boundary.tsv"

SYNTHESIS_MD = PKG / "d444_pass9_appendix_i_l_frontier_synthesis.md"
FRONTIER_TSV = RUN / "d444_pass9_frontier_decisions.tsv"
NODE_STATUS_TSV = RUN / "d444_pass9_node_status.tsv"
RESULT_JSON = RUN / "d444_pass9_frontier_synthesis_result.json"
MANIFEST_TSV = RUN / "d444_pass9_artifact_manifest.tsv"
NODE_CARD = NODE_DIR / "d444_node_pass9_frontier_synthesis.md"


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
    if isinstance(obj, Path):
        return rel(obj)
    return str(obj)


def git_commit() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    return proc.stdout.strip() or "UNKNOWN"


def fnum(value: str, default: float = math.nan) -> float:
    try:
        return float(value)
    except Exception:
        return default


def appendix_i_decisions() -> list[dict[str, Any]]:
    profile = read_tsv(I_PROFILE)
    scale = read_tsv(I_SCALE)
    row = profile[0] if profile else {}
    raw = [r for r in scale if r.get("scale_tag") == "raw_sigma_shock" and r.get("shock") == "e_qe_k"]
    peak = [r for r in scale if r.get("scale_tag") == "author_peak_scaled_shock" and r.get("shock") == "e_qe_k"]
    source_raw = next((r for r in raw if r.get("parameter_tag") == "source_interval_edge"), {})
    outside_raw = next((r for r in raw if r.get("parameter_tag") == "pass6_best_outside"), {})
    source_peak = next((r for r in peak if r.get("parameter_tag") == "source_interval_edge"), {})
    outside_peak = next((r for r in peak if r.get("parameter_tag") == "pass6_best_outside"), {})
    return [
        {
            "lane": "I",
            "node": "I1/I5",
            "frontier_status": "candidate_output_with_live_exact_posterior_gap",
            "best_available_claim": (
                "Appendix I has a likelihood-driven `sig_qe_k` source-interval tension: the one-dimensional profile "
                f"improves by {row.get('outside_minus_inside_lprob', '')} log-posterior points outside the printed interval, "
                f"with best outside value {row.get('best_outside_sig_qe_k', '')}. For Figure-style IRFs, however, the author "
                "uses empirical-peak scaling, so raw shock-standard-deviation tension does not directly identify figure amplitude."
            ),
            "candidate_output": f"{rel(I_PROFILE)}; {rel(I_SCALE)}",
            "remaining_exact_blocker": "No same-object Appendix I posterior draw/table object; no exact Figure I.9-I.10 posterior/counterfactual route.",
            "next_overturning_evidence": "Recover author Appendix I posterior/output object or show table reports transformed/empirical-peak-scaled shock units.",
            "nonclaim": "not a paper-error accusation and not exact Appendix I replication",
        }
    ]


def appendix_j_decisions() -> list[dict[str, Any]]:
    table = read_tsv(J_TABLE)
    j5 = read_tsv(J5_SUMMARY)
    q2 = [r for r in table if r.get("endpoint", "").endswith("2008q2") and r.get("object") == "D439 official-interval repair"]
    q3 = [r for r in table if r.get("endpoint", "").endswith("2008q3") and r.get("object") == "D439 official-interval repair"]
    q2_lprob = fnum(q2[0].get("lprob", "")) if q2 else math.nan
    q3_lprob = fnum(q3[0].get("lprob", "")) if q3 else math.nan
    table_nominee = "2008Q2" if math.isfinite(q2_lprob) and math.isfinite(q3_lprob) and q2_lprob > q3_lprob else "2008Q3"
    return [
        {
            "lane": "J",
            "node": "J3",
            "frontier_status": "ranked_dual_endpoint_conjecture",
            "best_available_claim": (
                "Appendix J contains a source mismatch: the prose states 1983:I--2008:III and describes the end as the last "
                "quarter before the ZLB was binding, while Tables J.4--J.5 are captioned 1983:I--2008:II. The table-style "
                f"interval-repair proxy favors {table_nominee} (`lprob` Q2={q2_lprob}, Q3={q3_lprob}), while the text authority favors 2008Q3. "
                "J5 IRF-only reconstruction reintroduces fixed-root QE purchase shocks for both endpoints, but the generated IRFs are identical "
                "under the printed-mode vector and therefore cannot settle endpoint authority."
            ),
            "candidate_output": f"{rel(J_TABLE)}; {rel(J5_SUMMARY)}; {rel(J5_IRF)}",
            "remaining_exact_blocker": "No same-endpoint posterior/output route for Tables J.4--J.5 or Figures J.11--J.12.",
            "next_overturning_evidence": "Recover author Appendix J posterior/object or source code that explicitly selects 2008Q2 or 2008Q3 for both tables and IRFs.",
            "nonclaim": "not exact Appendix J replication; not choosing a fake single endpoint across all targets",
        }
    ]


def appendix_k_decisions() -> list[dict[str, Any]]:
    stability = read_tsv(K_STABILITY)
    effects = [r for r in read_tsv(KL_EFFECTS) if r.get("lane") == "K"]
    boundary = next((r for r in read_tsv(KL_BOUNDARY) if r.get("lane") == "K"), {})
    stable = sum(1 for r in stability if r.get("status") == "stable_mechanics_functional")
    moderate = sum(1 for r in stability if r.get("status") == "moderately_stable_mechanics_functional")
    unstable = sum(1 for r in stability if r.get("status") == "unstable_or_ridge_sensitive_functional")
    masks = sorted({r.get("counterfactual_mask") for r in effects})
    return [
        {
            "lane": "K",
            "node": "K4",
            "frontier_status": "ranked_candidate_output_with_true_posterior_and_nonlinear_boundary",
            "best_available_claim": (
                f"Appendix K now has a ridge-aware mechanics screen ({stable} stable, {moderate} moderate, {unstable} unstable/ridge-sensitive "
                f"functionals) plus linear official-mask counterfactual proxy effects for masks {', '.join(masks)}. The best-available figure-style "
                "output is therefore a linear candidate proxy, not a posterior-band or nonlinear/OBC same-object replication."
            ),
            "candidate_output": f"{rel(K_STABILITY)}; {rel(KL_EFFECTS)}",
            "remaining_exact_blocker": (
                "D370 draws remain sampler mechanics rather than publication-grade posterior convergence; pass-7 nonlinear/OBC simulation boundary starts at "
                f"{boundary.get('first_started_without_done', '')}."
            ),
            "next_overturning_evidence": "A stable Appendix K posterior/output object plus nonlinear/OBC counterfactual replay with no nonfinite/crash boundary.",
            "nonclaim": "not Table K.6-K.7 exact replication and not Figure K.13-K.15 published replication",
        }
    ]


def appendix_l_decisions() -> list[dict[str, Any]]:
    ranking = read_tsv(L_RANKING)
    effects = [r for r in read_tsv(KL_EFFECTS) if r.get("lane") == "L"]
    boundary = next((r for r in read_tsv(KL_BOUNDARY) if r.get("lane") == "L"), {})
    finite = [r for r in ranking if r.get("rank_status") == "finite_conjectural_surface"]
    setup_no_go = [r for r in ranking if r.get("rank_status") == "setup_no_go"]
    best = min(finite, key=lambda r: fnum(r.get("center_lprob", ""), math.inf)) if finite else {}
    # center_lprob is a log posterior; larger is better, so redo with max.
    best = max(finite, key=lambda r: fnum(r.get("center_lprob", ""), -math.inf)) if finite else {}
    masks = sorted({r.get("counterfactual_mask") for r in effects})
    return [
        {
            "lane": "L",
            "node": "L4",
            "frontier_status": "ranked_finite_contract_conjecture_with_true_exact_blockers",
            "best_available_claim": (
                f"Appendix L's best finite conjectural contract remains `{best.get('variant', '')}` with center log posterior {best.get('center_lprob', '')}. "
                f"There are {len(finite)} finite conjectural surfaces and {len(setup_no_go)} setup no-go variants. Pass 8 supplies linear official-mask "
                f"counterfactual proxy effects for masks {', '.join(masks)}. This is the strongest current almost-replication path for L."
            ),
            "candidate_output": f"{rel(L_RANKING)}; {rel(KL_EFFECTS)}",
            "remaining_exact_blocker": (
                "No author same-object posterior/counterfactual route; nonlinear simulations are nonfinite and then hit the pass-7 boundary at "
                f"{boundary.get('first_started_without_done', '')}; contract equations remain conjectural rather than source-certified."
            ),
            "next_overturning_evidence": "Author Appendix L code/posterior object, or a source-certified borrower-household contract whose nonlinear counterfactuals run through all masks.",
            "nonclaim": "not Table L.8 or Figures L.16-L.17 exact replication",
        }
    ]


def main() -> int:
    started = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    rows: list[dict[str, Any]] = []
    rows.extend(appendix_i_decisions())
    rows.extend(appendix_j_decisions())
    rows.extend(appendix_k_decisions())
    rows.extend(appendix_l_decisions())
    write_tsv(
        FRONTIER_TSV,
        rows,
        [
            "lane",
            "node",
            "frontier_status",
            "best_available_claim",
            "candidate_output",
            "remaining_exact_blocker",
            "next_overturning_evidence",
            "nonclaim",
        ],
    )
    status_rows = [
        {"node": "J3_endpoint_authority_delta", "lane": "J", "status": "ranked_dual_endpoint_conjecture", "evidence": rel(FRONTIER_TSV), "next_action": "Use target-specific endpoint ranking in report; no fake single endpoint.", "nonclaim": "not exact Appendix J replication"},
        {"node": "K4_no_go_if_functionals_unstable", "lane": "K", "status": "ranked_candidate_output_with_true_blockers", "evidence": rel(FRONTIER_TSV), "next_action": "Use K linear proxy and ridge-aware table screen; keep posterior/nonlinear exact blockers.", "nonclaim": "not exact Appendix K replication"},
        {"node": "L4_contract_no_go_or_ranked_conjecture", "lane": "L", "status": "ranked_finite_contract_conjecture", "evidence": rel(FRONTIER_TSV), "next_action": "Use scale_0050 as best finite contract conjecture; keep source-contract/posterior/nonlinear exact blockers.", "nonclaim": "not exact Appendix L replication"},
    ]
    write_tsv(NODE_STATUS_TSV, status_rows, ["node", "lane", "status", "evidence", "next_action", "nonclaim"])
    lines = [
        "# D444 Pass 9 Appendix I--L Frontier Synthesis",
        "",
        "Status: `BEST_AVAILABLE_FRONTIER_SYNTHESIS_NOT_FINAL_REPORT`",
        "",
        "This synthesis converts D444 node evidence into ranked Appendix I--L scientific positions. It does not claim exact same-object replication.",
        "",
    ]
    for row in rows:
        lines.extend(
            [
                f"## Appendix {row['lane']}: {row['frontier_status']}",
                "",
                row["best_available_claim"],
                "",
                f"Candidate outputs: `{row['candidate_output']}`.",
                "",
                f"Remaining exact blocker: {row['remaining_exact_blocker']}",
                "",
                f"Overturning evidence: {row['next_overturning_evidence']}",
                "",
                f"Nonclaim: {row['nonclaim']}.",
                "",
            ]
        )
    SYNTHESIS_MD.write_text("\n".join(lines), encoding="utf-8")
    NODE_CARD.write_text(SYNTHESIS_MD.read_text(encoding="utf-8"), encoding="utf-8")
    result = {
        "verdict": "D444_PASS9_FRONTIER_SYNTHESIS_WRITTEN",
        "git_commit": git_commit(),
        "python": sys.executable,
        "platform": platform.platform(),
        "elapsed_seconds": round(time.time() - started, 6),
        "frontier_rows": len(rows),
        "node_status": status_rows,
        "nonclaims": ["not_final_committee_report", "not_exact_appendix_i_l_replication", "not_goal_complete"],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    write_tsv(
        MANIFEST_TSV,
        [
            {"artifact": rel(path), "sha256": sha256(path), "bytes": path.stat().st_size}
            for path in [Path(__file__), FRONTIER_TSV, SYNTHESIS_MD, NODE_STATUS_TSV, RESULT_JSON, NODE_CARD]
            if path.exists()
        ],
        ["artifact", "sha256", "bytes"],
    )
    with HEARTBEAT.open("a", encoding="utf-8") as handle:
        handle.write(
            f"""

## 2026-07-06 Pass 9

- Wrote Appendix I--L frontier synthesis: `{rel(SYNTHESIS_MD)}`.
- Closed J3 as target-specific dual-endpoint conjecture, K4 as ranked candidate-output with posterior/nonlinear blockers, and L4 as ranked finite-contract conjecture with exact blockers.
- Goal status: still active until frontier audit/report patch confirms no live D444 nodes remain.
"""
        )
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

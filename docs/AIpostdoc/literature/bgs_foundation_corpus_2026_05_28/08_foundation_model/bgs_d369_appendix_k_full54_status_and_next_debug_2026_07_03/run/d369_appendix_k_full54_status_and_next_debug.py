#!/usr/bin/env python3
"""D369 Appendix K full-54 status and next-debug packet."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_outputs"
NODE_DIR = PKG / "node_cards"

PLAN = ROOT / "docs/plans/bgs_d369_appendix_k_full54_status_and_next_debug_plan_2026_07_03.md"
D361_RESULT = BASE / "bgs_d361_appendix_k_late_stage_boundary_closure_2026_07_03/run/d361_appendix_k_late_stage_boundary_closure_result.json"
D362_RESULT = BASE / "bgs_d362_appendix_k_mode_covariance_preflight_2026_07_03/run/d362_appendix_k_mode_covariance_preflight_result.json"
D363_RESULT = BASE / "bgs_d363_appendix_k_regularized_sampler_smoke_2026_07_03/run/d363_appendix_k_regularized_sampler_smoke_result.json"
D364_RESULT = BASE / "bgs_d364_appendix_k_selected_subspace_convergence_dossier_2026_07_03/run/d364_appendix_k_selected_subspace_convergence_dossier_result.json"
D365_RESULT = BASE / "bgs_d365_appendix_k_full54_guarded_proposal_feasibility_2026_07_03/run/d365_appendix_k_full54_guarded_proposal_feasibility_result.json"
D366_RESULT = BASE / "bgs_d366_appendix_k_root_block_full54_proposal_repair_2026_07_03/run/d366_appendix_k_root_block_full54_proposal_repair_result.json"
D367_RESULT = BASE / "bgs_d367_appendix_k_full54_sampler_smoke_2026_07_03/run/d367_appendix_k_full54_sampler_smoke_result.json"
D368_RESULT = BASE / "bgs_d368_appendix_k_full54_posterior_mechanics_dossier_2026_07_03/run/d368_appendix_k_full54_posterior_mechanics_dossier_result.json"
D368_RHAT = BASE / "bgs_d368_appendix_k_full54_posterior_mechanics_dossier_2026_07_03/run/d368_full54_rhat_proxy.tsv"
D368_SPREAD = BASE / "bgs_d368_appendix_k_full54_posterior_mechanics_dossier_2026_07_03/run/d368_watched_cross_chain_spread.tsv"
D368_ROOT = BASE / "bgs_d368_appendix_k_full54_posterior_mechanics_dossier_2026_07_03/run/d368_root_gap_ranges.tsv"

RESULT_JSON = RUN / "d369_appendix_k_full54_status_and_next_debug_result.json"
FAMILY_TSV = RUN / "d369_rhat_failure_family_classification.tsv"
STATUS_MD = PKG / "appendix_k_full54_status_after_d361_d368.md"
REPORT_INSERT_MD = PKG / "appendix_k_committee_report_insert_d361_d368.md"
NEXT_DEBUG_MD = PKG / "appendix_k_next_debug_recommendation_d369.md"
ROUTE_TSV = RUN / "d369_route_matrix.tsv"
MANIFEST_TSV = RUN / "d369_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d369_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d369.md"
NODE_CARD = NODE_DIR / "d369_node_appendix_k_status_and_next_debug.md"


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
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
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, check=False, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return proc.stdout.strip() or "UNKNOWN"


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def family(name: str) -> str:
    if name.startswith("sig_"):
        return "shock_scale"
    if name.startswith("rho_") or name == "rho":
        return "persistence"
    if name.startswith("root"):
        return "qe_root_pair"
    if name in {"phi_pi", "phi_y", "phi_dy", "phi_sprd"}:
        return "policy_or_spread_rule"
    if name in {"i_p", "i_w", "zeta_p", "zeta_w", "Phi_p", "psi", "alpha", "h", "phiss"}:
        return "nominal_real_rigidity"
    if name in {"LEV", "theta", "lamb_cbl", "pac"}:
        return "financial_cbl_boundary"
    if name.startswith("mean_") or name in {"trend", "tpr_beta"}:
        return "measurement_or_steady_state"
    return "other"


def classify_rhat(rows: list[dict[str, str]]) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for row in rows:
        rhat = float(row["rhat_proxy"])
        passed = row["pass_rhat_proxy"] == "True"
        fam = family(row["parameter"])
        severity = "pass" if passed else ("severe" if rhat >= 2.0 else "moderate")
        out.append(
            {
                "parameter": row["parameter"],
                "family": fam,
                "rhat_proxy": rhat,
                "pass_rhat_proxy": passed,
                "severity": severity,
                "q05": row["q05"],
                "q50": row["q50"],
                "q95": row["q95"],
            }
        )
    out.sort(key=lambda r: float(r["rhat_proxy"]), reverse=True)
    return out


def counts_by_family(rows: list[dict[str, Any]]) -> dict[str, dict[str, int]]:
    counts: dict[str, dict[str, int]] = {}
    for row in rows:
        fam = row["family"]
        counts.setdefault(fam, {"total": 0, "fail": 0, "severe": 0})
        counts[fam]["total"] += 1
        if not row["pass_rhat_proxy"]:
            counts[fam]["fail"] += 1
        if row["severity"] == "severe":
            counts[fam]["severe"] += 1
    return counts


def main() -> int:
    started = time.time()
    for path in (RUN, LOCAL, NODE_DIR):
        path.mkdir(parents=True, exist_ok=True)
    required = [PLAN, D361_RESULT, D362_RESULT, D363_RESULT, D364_RESULT, D365_RESULT, D366_RESULT, D367_RESULT, D368_RESULT, D368_RHAT, D368_SPREAD, D368_ROOT]
    missing = [rel(p) for p in required if not p.exists()]
    result: dict[str, Any] = {
        "phase": "D369",
        "objective": "Appendix K full-54 status and next debug",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "nonclaims": ["no_appendix_k_replication", "no_full54_convergence", "no_final_bgs_truth"],
    }
    if missing:
        result.update({"verdict": "D369_BLOCKED_MISSING_ARTIFACTS", "missing": missing})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True))
        return 2

    d361 = read_json(D361_RESULT)
    d362 = read_json(D362_RESULT)
    d363 = read_json(D363_RESULT)
    d364 = read_json(D364_RESULT)
    d365 = read_json(D365_RESULT)
    d366 = read_json(D366_RESULT)
    d367 = read_json(D367_RESULT)
    d368 = read_json(D368_RESULT)
    rhat_rows = classify_rhat(read_tsv(D368_RHAT))
    spread_rows = read_tsv(D368_SPREAD)
    root_rows = read_tsv(D368_ROOT)
    family_counts = counts_by_family(rhat_rows)
    pass_count = sum(1 for r in rhat_rows if r["pass_rhat_proxy"])
    total = len(rhat_rows)
    severe = [r for r in rhat_rows if r["severity"] == "severe"]
    moderate = [r for r in rhat_rows if r["severity"] == "moderate"]
    watched_bad = [r for r in spread_rows if float(r["spread_over_pooled_sd"]) > 2.0]
    root_min = min(float(r["min"]) for r in root_rows)

    family_lines = [
        f"- {fam}: {counts['fail']}/{counts['total']} fail, {counts['severe']} severe"
        for fam, counts in sorted(family_counts.items())
    ]
    top_lines = [f"- `{r['parameter']}` ({r['family']}): R-hat proxy `{r['rhat_proxy']:.3f}`" for r in severe[:15]]
    watched_lines = [
        f"- `{r['parameter']}` median spread / pooled sd `{float(r['spread_over_pooled_sd']):.3f}`"
        for r in watched_bad
    ]

    status_text = (
        "# Appendix K Status After D361-D368\n\n"
        "## What is now solved\n\n"
        "- A finite, source-root-guarded Appendix K candidate exists at the D361 point.\n"
        "- The candidate has lprob `-598.7725069859783` and no source-root violation.\n"
        "- A selected 18-parameter posterior-mechanics dossier passed in D364.\n"
        "- Naive full-54 random movement failed in D365 because root-pair gaps broke source guards.\n"
        "- The root-pair failure was repaired in D366 by a guarded root-block proposal.\n"
        "- Full-54 sequential sampler smoke passed in D367.\n"
        "- D368 confirms full-54 chains are finite, moving, and source-root safe under the repaired proposal.\n\n"
        "## What is not solved\n\n"
        f"- Full-54 split-chain coherence failed: only `{pass_count}/{total}` dimensions passed the D368 R-hat proxy.\n"
        "- Therefore Appendix K does not yet have a publication-grade full-54 posterior convergence certificate.\n"
        "- D368 cannot be used to claim Appendix K posterior replication, table replication, figure replication, Dynare agreement, final BGS truth, or paper-error proof.\n\n"
        "## Main failure families\n\n"
        + "\n".join(family_lines)
        + "\n\n## Worst R-hat proxy rows\n\n"
        + "\n".join(top_lines)
        + "\n\n## Watched cross-chain spread warnings\n\n"
        + ("\n".join(watched_lines) if watched_lines else "- None above threshold.")
        + f"\n\n## Root-gap status\n\n- Minimum stored root gap in D368: `{root_min}`. Root gaps remained above the source guard, so the current blocker is not root-guard collapse.\n"
    )
    STATUS_MD.write_text(status_text, encoding="utf-8")

    report_text = (
        "# Committee Report Insert: Appendix K Posterior-Mechanics Status\n\n"
        "Appendix K is no longer blocked at the level of finite likelihood or sampler mechanics. "
        "A finite source-root-guarded candidate was found, a selected-subspace sampler diagnostic passed, "
        "and a repaired root-block full-54 proposal supports sequential full-54 sampler movement. "
        "However, the current full-54 chains are not coherent enough to support a posterior convergence claim. "
        f"The D368 split-chain proxy passed only `{pass_count}/{total}` parameters. "
        "The failures are broad across persistence, nominal/real rigidity, shock-scale, measurement/steady-state, and root-pair dimensions, "
        "with watched spread warnings for `pac`, `lamb_cbl`, `rho_z`, `rho`, and `LEV` among others. "
        "Thus the defensible claim is: Appendix K is mechanically runnable under a repaired proposal, but the full posterior remains "
        "a mixing/non-identification frontier and is not a replicated posterior result.\n\n"
        "The report should not state that Appendix K posterior estimates, tables, figures, or published numerical results have been replicated. "
        "It should state that the paper's Appendix K route has been reconstructed to a finite candidate and bounded sampler-mechanics level, "
        "with remaining posterior-coherence blockers explicitly documented.\n"
    )
    REPORT_INSERT_MD.write_text(report_text, encoding="utf-8")

    next_text = (
        "# D369 Next Debug Recommendation\n\n"
        "Recommended next technical move: do not simply run longer plain random-walk chains. "
        "D368 shows broad cross-chain incoherence, not a lack of minutes. The next source-backed debugging target is a transformed/block full-54 sampler plan:\n\n"
        "1. keep the D366 root-block transform;\n"
        "2. split parameters into blocks: persistence, nominal/real rigidity, shock scales, financial/CBL boundary, measurement/steady state, and QE roots;\n"
        "3. tune block scales against D368 failing-family diagnostics;\n"
        "4. rerun a bounded block-sampler dossier only after proposal cloud checks pass for each block;\n"
        "5. if broad incoherence persists, report full-54 posterior non-identification/mixing as an Appendix K blocker rather than claiming replication.\n\n"
        "Alternative report-first move: integrate D361-D368 into the committee report now as an honest partial Appendix K reconstruction, with a clear nonclaim boundary.\n"
    )
    NEXT_DEBUG_MD.write_text(next_text, encoding="utf-8")

    route = {
        "phase": "D369",
        "route": "appendix_k_full54_mechanics_viable_but_convergence_blocked",
        "status": "reportable_partial_with_next_debug",
        "evidence": f"D368 finite/moving full54 chains; Rhat pass {pass_count}/{total}; severe failures {len(severe)}; root_min {root_min}",
        "next_action": "block-transformed full54 sampler plan or report integration with nonclaims",
        "nonclaim": "no Appendix K posterior convergence or replication",
    }
    write_tsv(ROUTE_TSV, [route], ["phase", "route", "status", "evidence", "next_action", "nonclaim"])
    write_tsv(FAMILY_TSV, rhat_rows, ["parameter", "family", "rhat_proxy", "pass_rhat_proxy", "severity", "q05", "q50", "q95"])
    PHASE_RESULT.write_text(
        "# D369 Phase Result: Appendix K Full-54 Status And Next Debug\n\n"
        "Date: 2026-07-03 HKT\n\n"
        "Verdict: `D369_APPENDIX_K_FULL54_MECHANICS_VIABLE_BUT_CONVERGENCE_BLOCKED`\n\n"
        f"D368 full-54 chains were finite and source-root safe, but only `{pass_count}/{total}` dimensions passed the split-chain proxy. "
        "The result is reportable as bounded mechanics progress, not as posterior convergence or replication.\n\n"
        f"Status memo: `{rel(STATUS_MD)}`\n\n"
        f"Committee insert: `{rel(REPORT_INSERT_MD)}`\n\n"
        f"Next debug recommendation: `{rel(NEXT_DEBUG_MD)}`\n",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "# Senior-PI Readout D369\n\n"
        "Appendix K is now mechanically runnable but not posterior-converged. "
        f"D368 passed finite/movement/root safety but failed coherence with `{pass_count}/{total}` R-hat proxy passes. "
        "Next: block-transformed full-54 sampler plan, or integrate this honest partial status into the committee report.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D369 Node: Appendix K Status And Next Debug\n\n"
        "Verdict: `full54 mechanics viable, convergence blocked`.\n\n"
        f"Evidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )
    result.update(
        {
            "verdict": "D369_APPENDIX_K_FULL54_MECHANICS_VIABLE_BUT_CONVERGENCE_BLOCKED",
            "elapsed_seconds": time.time() - started,
            "d368_rhat_pass_count": pass_count,
            "d368_rhat_total": total,
            "d368_severe_failures": len(severe),
            "d368_moderate_failures": len(moderate),
            "d368_root_min": root_min,
            "route": route,
            "artifacts": {
                "status": rel(STATUS_MD),
                "committee_insert": rel(REPORT_INSERT_MD),
                "next_debug": rel(NEXT_DEBUG_MD),
                "family_table": rel(FAMILY_TSV),
                "phase_result": rel(PHASE_RESULT),
            },
        }
    )
    manifest_rows = []
    for kind, path in [
        ("plan", PLAN),
        ("script", Path(__file__).resolve()),
        ("family_table", FAMILY_TSV),
        ("status", STATUS_MD),
        ("committee_insert", REPORT_INSERT_MD),
        ("next_debug", NEXT_DEBUG_MD),
        ("route", ROUTE_TSV),
        ("phase_result", PHASE_RESULT),
        ("senior_readout", SENIOR_READOUT),
        ("node_card", NODE_CARD),
        ("result_json", RESULT_JSON),
    ]:
        if path.exists():
            manifest_rows.append({"artifact": kind, "path": rel(path), "sha256": sha256(path)})
    write_tsv(MANIFEST_TSV, manifest_rows, ["artifact", "path", "sha256"])
    result["artifact_manifest"] = rel(MANIFEST_TSV)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

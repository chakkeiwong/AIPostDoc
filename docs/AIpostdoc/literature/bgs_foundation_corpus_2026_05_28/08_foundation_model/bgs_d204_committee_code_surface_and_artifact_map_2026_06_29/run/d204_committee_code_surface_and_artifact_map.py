#!/usr/bin/env python3
"""D204 committee-readable BGS code-surface artifact map."""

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
RUN = Path(__file__).resolve().parent
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D135 = FOUNDATION / "bgs_d135_post_d134_final_code_doc_gate_audit_2026_06_28"
D139A = FOUNDATION / "bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28"
D156 = FOUNDATION / "bgs_d156_committee_submission_gap_synthesis_after_obc_counterfactual_block_2026_06_29"
D202 = FOUNDATION / "bgs_d202_committee_obc_approximation_boundary_decision_2026_06_29"
D203 = FOUNDATION / "bgs_d203_committee_synthetic_validation_boundary_decision_2026_06_29"

PLAN = ROOT / "docs/plans/bgs_d204_committee_code_surface_and_artifact_map_plan_2026_06_29.md"
RESULT_JSON = RUN / "d204_committee_code_surface_and_artifact_map_result.json"
ARTIFACT_TSV = RUN / "d204_code_surface_artifact_map.tsv"
PHASE_RESULT = PKG / "d204_phase_result.md"
GAP_LEDGER = PKG / "d204_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d204.md"
DECISION_MEMO = PKG / "committee_code_surface_and_artifact_map.md"
NODE_CARD = PKG / "node_cards/d204_node_001_code_surface_map.md"

D135_REPORT = D135 / "d135_final_code_doc_gate_audit_report.md"
D139A_RESULT = D139A / "run/d139a_same_surface_replication_gate_result.json"
D156_MAP = D156 / "current_code_and_evidence_map.md"
D202_RESULT = D202 / "run/d202_committee_obc_approximation_boundary_decision_result.json"
D203_RESULT = D203 / "run/d203_committee_synthetic_validation_boundary_decision_result.json"


def rel(path: Path | None) -> str:
    if path is None:
        return "none"
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def git_commit() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), check=False, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return proc.stdout.strip() or "UNKNOWN"


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def json_default(obj: Any) -> Any:
    return str(obj)


def exists_row(role: str, path: Path, supports: str, nonclaim: str) -> dict[str, Any]:
    return {
        "role": role,
        "path": rel(path),
        "exists": path.exists(),
        "supports": supports,
        "nonclaim": nonclaim,
    }


def write_records(result: dict[str, Any], artifact_rows: list[dict[str, Any]]) -> None:
    NODE_CARD.parent.mkdir(parents=True, exist_ok=True)
    memo_lines = [
        "# Committee Code-Surface And Artifact Map",
        "",
        f"Decision: `{result['committee_decision']}`",
        "",
        "The current code endpoint is a limited B16 package-local surface. It is real code evidence, not merely a prose reconstruction. It includes a pydsge YAML/data/mode surface, a package-local Dynare replay, mapping and objective-accounting tables, and a refreshed report.",
        "",
        "The strongest cross-software statement is the D139A same-surface likelihood bridge: pydsge and Dynare agree on the B16 raw/mode likelihood to about 0.0535 log units after prior accounting. This supports internal code consistency on that declared surface.",
        "",
        "The current code endpoint is not the final BGS model. It does not certify active-liquidity repair, full-54/full-section truth, posterior convergence, exact structural counterfactual validation, publication-grade synthetic recovery, or a paper-error claim.",
        "",
        "Artifact map:",
        "",
        "| role | path | exists | supports | nonclaim |",
        "| --- | --- | --- | --- | --- |",
        *(f"| {row['role']} | `{row['path']}` | {row['exists']} | {row['supports']} | {row['nonclaim']} |" for row in artifact_rows),
        "",
        "Committee wording:",
        "",
        "- Say: limited B16 pydsge/Dynare same-surface code bridge exists.",
        "- Say: current code artifacts are package-local and tracked in the evidence corpus.",
        "- Say: final-candidate status remains blocked by active-liquidity/full-54/posterior/counterfactual/synthetic gates.",
        "- Do not say: final BGS code is complete or publication-grade posterior replication is done.",
        "",
    ]
    DECISION_MEMO.write_text("\n".join(memo_lines), encoding="utf-8")
    phase_lines = [
        "# D204 Phase Result: Committee Code-Surface And Artifact Map",
        "",
        f"Verdict: `{result.get('verdict')}`",
        "",
        result.get("interpretation", ""),
        "",
        f"Decision memo: `{rel(DECISION_MEMO)}`.",
        f"Artifact map: `{rel(ARTIFACT_TSV)}`.",
        "",
        "Nonclaims:",
        "- no final BGS model",
        "- no full-54/full-section truth",
        "- no posterior convergence",
        "- no exact structural counterfactual validation",
        "- no publication-grade synthetic validation",
        "- no source YAML/data/model edits",
        "",
        "Next nodes:",
        *(f"- {item}" for item in result.get("next_nodes", [])),
        "",
    ]
    PHASE_RESULT.write_text("\n".join(phase_lines), encoding="utf-8")
    GAP_LEDGER.write_text(
        "\n".join([
            "# D204 Gap Ledger Update",
            "",
            "| committee blocker | D204 status | next action |",
            "| --- | --- | --- |",
            "| final candidate model/code surface | limited B16 code surface mapped; final model still open | decide active-liquidity/full-54/posterior/counterfactual gates before final code claim |",
            "| pydsge-Dynare bridge | same-surface likelihood bridge documented | do not promote to posterior validity |",
            "| committee code reproducibility | artifact paths listed for fresh reader | keep final nonclaims explicit |",
            "",
        ]),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text("\n".join(["# Senior PI Readout: D204", "", result.get("interpretation", ""), ""]), encoding="utf-8")
    NODE_CARD.write_text("\n".join(["# D204 Node 001: Code Surface Map", "", f"Verdict: `{result.get('verdict')}`", "", result.get("interpretation", ""), ""]), encoding="utf-8")


def main() -> int:
    started = time.time()
    result: dict[str, Any] = {
        "phase": "D204",
        "objective": "committee-readable map of current limited B16 pydsge/Dynare code surface and nonfinal boundaries",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "non_claims": [
            "no_final_bgs_model",
            "no_full54_or_full_section_truth",
            "no_posterior_convergence",
            "no_exact_structural_counterfactual_validation",
            "no_publication_grade_synthetic_validation",
            "no_source_yaml_data_model_edits",
        ],
    }
    try:
        inputs = [PLAN, D135_REPORT, D139A_RESULT, D156_MAP, D202_RESULT, D203_RESULT]
        missing_inputs = [rel(path) for path in inputs if not path.exists()]
        if missing_inputs:
            result.update({
                "verdict": "D204_CODE_SURFACE_MAP_BLOCKED_WITH_EXACT_NEXT_NODES",
                "missing_inputs": missing_inputs,
                "next_nodes": ["restore missing D135/D139A/D156/D202/D203 inputs before mapping code surface"],
            })
            RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
            write_records(result, [])
            return 1

        d139a = load_json(D139A_RESULT)
        d202 = load_json(D202_RESULT)
        d203 = load_json(D203_RESULT)
        artifacts = d139a["artifacts"]
        artifact_rows = [
            exists_row("same-surface mapping table", ROOT / artifacts["mapping_table"], "maps pydsge-Dynare surface and local copies", "not source YAML edit"),
            exists_row("pydsge copied YAML", D139A / "local_inputs/bgs_rnk_exo_l68a_d139a_b16_copy.yaml", "package-local B16 pydsge surface", "not final BGS truth"),
            exists_row("B16 data CSV", D139A / "local_inputs/BGS_est_data_d139a_b16.csv", "declared data window for D139A", "not posterior validity"),
            exists_row("Dynare mode MAT", D139A / "local_inputs/d139a_b16_dynare_mode.mat", "mode input for Dynare replay", "not posterior convergence"),
            exists_row("Dynare replay mod", D139A / "local_inputs/d139a_m.mod", "runnable package-local Dynare replay", "not final model"),
            exists_row("objective accounting", ROOT / artifacts["objective_table"], "same-surface likelihood/prior accounting", "not transformed posterior target match"),
            exists_row("D134 report PDF", FOUNDATION / "bgs_d134_refreshed_final_b16_report_and_package_validation_2026_06_28/refreshed_final_b16_report_d134.pdf", "limited B16 report with limits", "not committee-ready final report"),
            exists_row("D202 OBC decision", D202 / "committee_obc_approximation_boundary_decision.md", "counterfactual approximation boundary", "not exact structural effect-size validation"),
            exists_row("D203 synthetic decision", D203 / "committee_synthetic_validation_boundary_decision.md", "synthetic validation boundary", "not publication-grade synthetic recovery"),
        ]
        write_tsv(ARTIFACT_TSV, artifact_rows, ["role", "path", "exists", "supports", "nonclaim"])
        missing_artifacts = [row["path"] for row in artifact_rows if not row["exists"]]
        pass_row = d139a["best_pass_row"]
        residual = float(pass_row["pydsge_llike_minus_dynare_implied_llike"])
        if not missing_artifacts and d139a.get("verdict") == "D139A_SAME_SURFACE_PYDSGE_DYNARE_CONSISTENCY_PASS":
            verdict = "D204_LIMITED_B16_CODE_SURFACE_MAPPED_FOR_COMMITTEE_WITH_NONFINAL_BOUNDARIES"
            committee_decision = "limited_b16_code_surface_real_but_not_final_bgs_model"
            interpretation = (
                "D204 maps the current limited B16 pydsge/Dynare code surface for committee readers. "
                f"The D139A same-surface bridge passes with likelihood residual {residual:.6g} log units after prior accounting, "
                f"D202 keeps counterfactual effect sizes approximation-only, and D203 keeps synthetic validation open. "
                "Therefore the code endpoint is real and reproducible within its declared package-local scope, but it is not the final BGS model."
            )
            next_nodes = [
                "integrate D204 code-surface map into committee monograph",
                "do not claim final BGS code until active-liquidity/full-54/posterior/counterfactual/synthetic gates close",
                "use the D204 artifact map as the fresh-reader code guide",
            ]
            exit_code = 0
        else:
            verdict = "D204_CODE_SURFACE_MAP_BLOCKED_WITH_EXACT_NEXT_NODES"
            committee_decision = "code_surface_map_blocked_missing_artifacts_or_bridge"
            interpretation = "D204 could not certify the limited code-surface map because required artifacts or D139A bridge evidence are missing."
            next_nodes = ["repair missing D204 artifacts or D139A bridge evidence"]
            exit_code = 1

        result.update({
            "verdict": verdict,
            "committee_decision": committee_decision,
            "interpretation": interpretation,
            "missing_artifacts": missing_artifacts,
            "d139a_likelihood_residual": residual,
            "d139a_verdict": d139a.get("verdict"),
            "d202_verdict": d202.get("verdict"),
            "d203_verdict": d203.get("verdict"),
            "artifact_map": rel(ARTIFACT_TSV),
            "decision_memo": rel(DECISION_MEMO),
            "phase_result": rel(PHASE_RESULT),
            "gap_ledger_update": rel(GAP_LEDGER),
            "senior_pi_readout": rel(SENIOR_READOUT),
            "node_card": rel(NODE_CARD),
            "next_nodes": next_nodes,
        })
        write_records(result, artifact_rows)
        return exit_code
    except Exception as exc:  # noqa: BLE001
        result.update({
            "verdict": "D204_CODE_SURFACE_MAP_BLOCKED_WITH_EXACT_NEXT_NODES",
            "error_type": type(exc).__name__,
            "error": str(exc),
            "next_nodes": ["repair D204 script before interpreting code-surface map"],
        })
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_records(result, [])
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())

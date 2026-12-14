#!/usr/bin/env python3
"""D138 final code/doc gate audit for the D136/D137 endpoint."""

from __future__ import annotations

import csv
import json
import subprocess
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D115 = FOUNDATION / "bgs_d115_dual_lane_restricted_posterior_and_full54_repair_2026_06_26"
D125 = FOUNDATION / "bgs_d125_thread_limited_runtime_acceleration_and_contract_decision_2026_06_27"
D127 = FOUNDATION / "bgs_d127_final_restricted_candidate_report_or_strong_posterior_protocol_decision_2026_06_27"
D131 = FOUNDATION / "bgs_d131_active_cbl_full54_continuation_2026_06_27"
D132 = FOUNDATION / "bgs_d132_b16_full_shock_long_replicate_protocol_2026_06_27"
D136 = FOUNDATION / "bgs_d136_b16_strong_tau_continuation_2026_06_28"
D137 = FOUNDATION / "bgs_d137_refreshed_final_strong_tau_report_2026_06_28"

D136_RESULT = D136 / "run/d136_b16_strong_tau_continuation_result.json"
D137_VALIDATION = D137 / "run/d137_refreshed_final_strong_tau_report_validation_result.json"
D137_REPORT_MD = D137 / "refreshed_final_strong_tau_report_d137.md"
D137_REPORT_PDF = D137 / "refreshed_final_strong_tau_report_d137.pdf"
RESULT_JSON = RUN / "d138_final_code_doc_gate_audit_result.json"
ARTIFACT_TSV = RUN / "d138_final_code_doc_required_artifacts.tsv"
REPORT_MD = PKG / "d138_final_code_doc_gate_audit_report.md"
CLOSE_RECORD = PKG / "d138_phase_close_record.md"

REQUIRED_NONCLAIMS = [
    "No active lamb_cbl repair.",
    "No full Section 5 BGS truth.",
    "No full 54-parameter BGS truth.",
    "No publication-grade posterior convergence claim.",
    "No posterior moment or economic interpretation claim.",
    "No shock extraction.",
    "No counterfactual readiness.",
    "No QE/CBL headline replication.",
    "No unique BGS truth.",
    "No source YAML/data/model edit.",
]


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def md_table(rows: list[list[Any]]) -> str:
    if not rows:
        return ""
    widths = [max(len(str(row[i])) for row in rows) for i in range(len(rows[0]))]
    out = [
        "| " + " | ".join(str(rows[0][i]).ljust(widths[i]) for i in range(len(widths))) + " |",
        "| " + " | ".join("-" * widths[i] for i in range(len(widths))) + " |",
    ]
    for row in rows[1:]:
        out.append("| " + " | ".join(str(row[i]).ljust(widths[i]) for i in range(len(widths))) + " |")
    return "\n".join(out)


def required_artifacts() -> list[dict[str, str]]:
    return [
        {"gate": "plan", "role": "D138 plan", "path": "docs/plans/bgs_d138_post_d137_final_code_doc_gate_audit_plan_2026_06_28.md", "claim": "audit plan"},
        {"gate": "runtime", "role": "D136 result JSON", "path": rel(D136_RESULT), "claim": "strong-tau decision"},
        {"gate": "runtime", "role": "D136 backend seed 13221", "path": rel(D136 / "run/output/d136_b16_strong_tau_seed13221_append4096_4p.h5"), "claim": "first strong-tau append backend"},
        {"gate": "runtime", "role": "D136 backend seed 13222", "path": rel(D136 / "run/output/d136_b16_strong_tau_seed13222_append4096_4p.h5"), "claim": "second strong-tau append backend"},
        {"gate": "runtime", "role": "D132 backend seed 13221", "path": rel(D132 / "run/output/d132_b16_tau_ext1_64w12288_4p_seed13221_64w12288_4p.h5"), "claim": "first base B16 backend"},
        {"gate": "runtime", "role": "D132 backend seed 13222", "path": rel(D132 / "run/output/d132_b16_tau_ext2_64w12288_4p_seed13222_64w12288_4p.h5"), "claim": "second base B16 backend"},
        {"gate": "code", "role": "B16 pydsge YAML", "path": rel(D115 / "local_inputs/bgs_rnk_exo_l68a_d75d_d115_b5_sw_prior_center_coupling.yaml"), "claim": "B16 model/input surface"},
        {"gate": "code", "role": "B16 data CSV", "path": rel(D115 / "local_inputs/BGS_est_data_d115_lane_b5.csv"), "claim": "B16 data input"},
        {"gate": "code", "role": "B16 mode MAT", "path": rel(D115 / "local_inputs/d115_lane_b5_d75d_mode.mat"), "claim": "B16 mode/projection input"},
        {"gate": "code", "role": "restricted fallback Dynare report", "path": rel(D127 / "final_restricted_candidate_report_d127_readable.pdf"), "claim": "fallback report"},
        {"gate": "runtime", "role": "D125 restricted comparator JSON", "path": rel(D125 / "run/d125_two_long_replicate_comparison_result.json"), "claim": "fallback runtime comparator"},
        {"gate": "blocker", "role": "D131 CBL node table", "path": rel(D131 / "run/d131_cbl_five_object_node_table.tsv"), "claim": "active CBL blocker evidence"},
        {"gate": "blocker", "role": "D131 full54 row disposition", "path": rel(D131 / "run/d131_full54_removed_row_disposition.tsv"), "claim": "full54 blocker evidence"},
        {"gate": "doc", "role": "D137 report MD", "path": rel(D137_REPORT_MD), "claim": "reader-facing report source"},
        {"gate": "doc", "role": "D137 report TeX", "path": rel(D137 / "refreshed_final_strong_tau_report_d137.tex"), "claim": "compiled report source"},
        {"gate": "doc", "role": "D137 report PDF", "path": rel(D137_REPORT_PDF), "claim": "reader-facing final PDF"},
        {"gate": "doc", "role": "D137 PDF text", "path": rel(D137 / "refreshed_final_strong_tau_report_d137_pdf_text.txt"), "claim": "readability/text extraction"},
        {"gate": "doc", "role": "D137 validation JSON", "path": rel(D137_VALIDATION), "claim": "document validation"},
    ]


def main() -> None:
    RUN.mkdir(parents=True, exist_ok=True)
    rows = []
    missing = []
    for row in required_artifacts():
        path = ROOT / row["path"]
        exists = path.exists()
        rows.append({**row, "exists": str(exists)})
        if not exists:
            missing.append(row["path"])
    with ARTIFACT_TSV.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=["gate", "role", "path", "exists", "claim"])
        writer.writeheader()
        writer.writerows(rows)

    d136 = read_json(D136_RESULT) if D136_RESULT.exists() else {}
    d137 = read_json(D137_VALIDATION) if D137_VALIDATION.exists() else {}
    report_text = D137_REPORT_MD.read_text(encoding="utf-8") if D137_REPORT_MD.exists() else ""
    missing_nonclaims = [phrase for phrase in REQUIRED_NONCLAIMS if phrase not in report_text]

    d136_decision = d136.get("decision") if isinstance(d136.get("decision"), dict) else {}
    strong_tau_gate = (
        d136.get("verdict") == "D136_B16_STRONG_TAU_DIAGNOSTIC_SUPPORT_WITH_LIMITS"
        and bool(d136_decision.get("b16_strong_tau_diagnostic_support"))
        and bool(d136_decision.get("tau_strong"))
    )
    doc_gate = (
        d137.get("verdict") == "D137_REFRESHED_FINAL_STRONG_TAU_REPORT_VALIDATED_WITH_LIMITS"
        and bool(d137.get("pdf_exists"))
        and not d137.get("missing_artifacts")
        and not d137.get("missing_nonclaims")
        and int(d137.get("overfull_hbox_count", 999)) == 0
    )
    code_gate = not missing and strong_tau_gate
    endpoint_pass = code_gate and doc_gate and not missing_nonclaims
    stronger_claim_blockers = [
        "active_lamb_cbl_repair",
        "full_section5_full54_truth",
        "posterior_moments_or_economic_interpretation",
        "shock_extraction",
        "counterfactual_readiness",
        "qe_cbl_headline_replication",
        "unique_bgs_truth",
        "source_yaml_data_model_edits",
    ]
    verdict = (
        "D138_FINAL_CODE_DOC_GATE_PASS_FOR_STRONG_TAU_WITH_LIMITS_ENDPOINT"
        if endpoint_pass
        else "D138_FINAL_CODE_DOC_GATE_BLOCKED_WITH_EXACT_REASON"
    )
    result = {
        "phase": "D138",
        "verdict": verdict,
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "artifact_count": len(rows),
        "missing_artifacts": missing,
        "missing_nonclaims": missing_nonclaims,
        "strong_tau_code_runtime_gate": strong_tau_gate,
        "code_gate": code_gate,
        "doc_gate": doc_gate,
        "endpoint_pass": endpoint_pass,
        "stronger_claim_blockers": stronger_claim_blockers,
        "report_pdf": rel(D137_REPORT_PDF),
        "artifact_tsv": rel(ARTIFACT_TSV),
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    table_rows = [["gate", "status"]]
    table_rows.extend([
        ["strong tau code/runtime gate", strong_tau_gate],
        ["required artifact gate", not missing],
        ["D137 document gate", doc_gate],
        ["required nonclaims in report", not missing_nonclaims],
        ["endpoint pass", endpoint_pass],
    ])
    artifact_table = [["gate", "role", "exists", "claim"]]
    artifact_table.extend([[row["gate"], row["role"], row["exists"], row["claim"]] for row in rows])
    report = f"""# D138 Final Code/Doc Gate Audit Report

Date: 2026-06-28

## Verdict

```text
{verdict}
```

## Endpoint Class

This audit certifies only the strong-tau-with-limits B16 endpoint: B16 is the
lead current code/report candidate with D136 posterior-diagnostic support and
D137 reader-facing documentation.

It does not certify active CBL, full Section 5/full-54 truth, posterior moments,
shock extraction, counterfactuals, QE/CBL headline replication, source edits, or
unique BGS truth.

## Gate Summary

{md_table(table_rows)}

## Required Artifacts

{md_table(artifact_table)}

## Remaining Stronger-Claim Blockers

```text
{chr(10).join(stronger_claim_blockers)}
```

## Required Nonclaims

```text
{chr(10).join(REQUIRED_NONCLAIMS)}
```
"""
    REPORT_MD.write_text(report, encoding="utf-8")
    CLOSE_RECORD.write_text(
        "# D138 Phase Close Record\n\n"
        "Date: 2026-06-28\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Endpoint pass: `{endpoint_pass}`.\n\n"
        f"Report PDF: `{rel(D137_REPORT_PDF)}`.\n\n"
        "This is a final code/doc gate only for the strong-tau-with-limits B16 endpoint. "
        "Stronger BGS claims remain blocked unless separately gated.\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()

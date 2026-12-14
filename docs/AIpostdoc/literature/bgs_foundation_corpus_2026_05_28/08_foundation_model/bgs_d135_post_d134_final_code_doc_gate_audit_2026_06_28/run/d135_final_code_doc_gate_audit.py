#!/usr/bin/env python3
"""Audit post-D134 final code/doc gates for the limited B16 endpoint."""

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

D75 = FOUNDATION / "bgs_d75_remaining_blocker_resolution_2026_06_23"
D76 = FOUNDATION / "bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23"
D115 = FOUNDATION / "bgs_d115_dual_lane_restricted_posterior_and_full54_repair_2026_06_26"
D125 = FOUNDATION / "bgs_d125_thread_limited_runtime_acceleration_and_contract_decision_2026_06_27"
D131 = FOUNDATION / "bgs_d131_active_cbl_full54_continuation_2026_06_27"
D132 = FOUNDATION / "bgs_d132_b16_full_shock_long_replicate_protocol_2026_06_27"
D134 = FOUNDATION / "bgs_d134_refreshed_final_b16_report_and_package_validation_2026_06_28"

D132_RESULT = D132 / "run/d132_b16_thread_limited_long_replicate_result.json"
D134_VALIDATION = D134 / "run/d134_refreshed_final_b16_report_validation_result.json"

RESULT_JSON = RUN / "d135_final_code_doc_gate_audit_result.json"
ARTIFACT_TSV = RUN / "d135_final_code_doc_required_artifacts.tsv"
REPORT = PKG / "d135_final_code_doc_gate_audit_report.md"
CLOSE = PKG / "d135_phase_close_record.md"
README = PKG / "README.md"


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def required_artifacts() -> list[dict[str, str]]:
    return [
        {"gate": "code", "role": "leading restricted Dynare candidate", "path": rel(D75 / "local_inputs/d75d_joint.mod"), "claim": "fallback Dynare model file"},
        {"gate": "code", "role": "restricted pydsge YAML", "path": rel(D76 / "local_inputs/bgs_rnk_exo_l68a_d75d_restricted.yaml"), "claim": "restricted pydsge surface"},
        {"gate": "code", "role": "B16 pydsge YAML", "path": rel(D115 / "local_inputs/bgs_rnk_exo_l68a_d75d_d115_b5_sw_prior_center_coupling.yaml"), "claim": "B16 input surface used by D132"},
        {"gate": "code", "role": "B16 data CSV", "path": rel(D115 / "local_inputs/BGS_est_data_d115_lane_b5.csv"), "claim": "B16 data input"},
        {"gate": "code", "role": "B16 mode MAT", "path": rel(D115 / "local_inputs/d115_lane_b5_d75d_mode.mat"), "claim": "B16 setup mode input"},
        {"gate": "runtime", "role": "D132 result JSON", "path": rel(D132_RESULT), "claim": "B16 two-replicate gate"},
        {"gate": "runtime", "role": "D132 B16 HDF seed 13221", "path": rel(D132 / "run/output/d132_b16_tau_ext1_64w12288_4p_seed13221_64w12288_4p.h5"), "claim": "first long replicate backend"},
        {"gate": "runtime", "role": "D132 B16 HDF seed 13222", "path": rel(D132 / "run/output/d132_b16_tau_ext2_64w12288_4p_seed13222_64w12288_4p.h5"), "claim": "second long replicate backend"},
        {"gate": "runtime", "role": "D125 restricted comparator", "path": rel(D125 / "run/d125_two_long_replicate_comparison_result.json"), "claim": "fallback restricted comparator"},
        {"gate": "blocker", "role": "D131 CBL node table", "path": rel(D131 / "run/d131_cbl_five_object_node_table.tsv"), "claim": "active CBL blocker evidence"},
        {"gate": "blocker", "role": "D131 full54 row disposition", "path": rel(D131 / "run/d131_full54_removed_row_disposition.tsv"), "claim": "full-surface blocker evidence"},
        {"gate": "doc", "role": "D134 Markdown report", "path": rel(D134 / "refreshed_final_b16_report_d134.md"), "claim": "reader-facing final report source"},
        {"gate": "doc", "role": "D134 TeX report", "path": rel(D134 / "refreshed_final_b16_report_d134.tex"), "claim": "compiled report source"},
        {"gate": "doc", "role": "D134 PDF report", "path": rel(D134 / "refreshed_final_b16_report_d134.pdf"), "claim": "reader-facing final PDF"},
        {"gate": "doc", "role": "D134 PDF text", "path": rel(D134 / "refreshed_final_b16_report_d134_pdf_text.txt"), "claim": "readability/text extraction"},
        {"gate": "doc", "role": "D134 validation JSON", "path": rel(D134_VALIDATION), "claim": "document validation"},
    ]


def md_table(rows: list[list[Any]]) -> str:
    widths = [max(len(str(row[i])) for row in rows) for i in range(len(rows[0]))]
    out = [
        "| " + " | ".join(str(rows[0][i]).ljust(widths[i]) for i in range(len(widths))) + " |",
        "| " + " | ".join("-" * widths[i] for i in range(len(widths))) + " |",
    ]
    for row in rows[1:]:
        out.append("| " + " | ".join(str(row[i]).ljust(widths[i]) for i in range(len(widths))) + " |")
    return "\n".join(out)


def main() -> None:
    rows = required_artifacts()
    validation_rows = []
    missing = []
    for row in rows:
        exists = (ROOT / row["path"]).exists()
        validation_rows.append({**row, "exists": str(exists)})
        if not exists:
            missing.append(row["path"])

    d132 = read_json(D132_RESULT) if D132_RESULT.exists() else {}
    d134 = read_json(D134_VALIDATION) if D134_VALIDATION.exists() else {}
    d132_decision = d132.get("decision") or {}

    nonclaim_text = ""
    for path in [D134 / "refreshed_final_b16_report_d134.md", D134 / "d134_phase_close_record.md"]:
        if path.exists():
            nonclaim_text += "\n" + path.read_text(encoding="utf-8", errors="replace")
    required_nonclaims = [
        "No active lamb_cbl repair",
        "No full Section 5 BGS truth",
        "No posterior convergence",
        "No shock extraction",
        "No counterfactual readiness",
        "No QE/CBL headline replication",
        "No unique BGS truth",
        "No source YAML/data/model edit",
    ]
    missing_nonclaims = [phrase for phrase in required_nonclaims if phrase not in nonclaim_text]

    limited_code_gate = not missing and d132.get("verdict") == "D132_B16_LONG_REPLICATES_SUPPORT_REPORT_CANDIDATE_WITH_LIMITS" and bool(d132_decision.get("b16_report_support"))
    limited_doc_gate = bool(d134.get("validation_pass")) and d134.get("verdict") == "D134_REFRESHED_FINAL_B16_REPORT_VALIDATED_WITH_LIMITS" and not missing_nonclaims
    limited_endpoint_pass = limited_code_gate and limited_doc_gate

    stronger_blockers = [
        "active_lamb_cbl_repair",
        "full_section5_full54_truth",
        "posterior_convergence_or_moments",
        "shock_extraction",
        "counterfactual_readiness",
        "qe_cbl_headline_replication",
        "unique_bgs_truth",
    ]

    result = {
        "phase": "D135",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "artifact_count": len(rows),
        "missing_artifacts": missing,
        "missing_nonclaims": missing_nonclaims,
        "d132_verdict": d132.get("verdict", "missing"),
        "d132_b16_report_support": d132_decision.get("b16_report_support"),
        "d134_verdict": d134.get("verdict", "missing"),
        "d134_validation_pass": d134.get("validation_pass"),
        "limited_code_gate": limited_code_gate,
        "limited_doc_gate": limited_doc_gate,
        "limited_endpoint_pass": limited_endpoint_pass,
        "stronger_claim_blockers": stronger_blockers,
    }
    result["verdict"] = "D135_FINAL_CODE_DOC_GATE_PASS_WITH_LIMITED_B16_ENDPOINT" if limited_endpoint_pass else "D135_FINAL_CODE_DOC_GATE_BLOCKED_WITH_EXACT_REMAINING_GAPS"

    with ARTIFACT_TSV.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=["gate", "role", "path", "exists", "claim"])
        writer.writeheader()
        writer.writerows(validation_rows)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    artifact_table = [["gate", "role", "exists", "claim"]]
    for row in validation_rows:
        artifact_table.append([row["gate"], row["role"], row["exists"], row["claim"]])

    report = f"""# D135 Final Code/Doc Gate Audit Report

Date: 2026-06-28

## Verdict

```text
{result['verdict']}
```

## Gate Summary

| gate | status |
| --- | --- |
| limited B16 code/runtime gate | `{limited_code_gate}` |
| limited B16 document gate | `{limited_doc_gate}` |
| limited endpoint pass | `{limited_endpoint_pass}` |
| D132 verdict | `{result['d132_verdict']}` |
| D134 verdict | `{result['d134_verdict']}` |

## Artifact Validation

{md_table(artifact_table)}

## Remaining Stronger-Claim Blockers

The limited endpoint passing does not remove these blockers:

```text
{chr(10).join(stronger_blockers)}
```

## Nonclaims

```text
No active lamb_cbl repair.
No full Section 5 BGS truth.
No full 54-parameter BGS truth.
No posterior convergence.
No posterior moment or economic interpretation claim.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline replication.
No unique BGS truth.
No source YAML/data/model edit.
```
"""
    REPORT.write_text(report, encoding="utf-8")

    close = f"""# D135 Phase Close Record

Date: 2026-06-28

## Verdict

```text
{result['verdict']}
```

D135 passes the final code/doc gate for the limited B16 endpoint if and only if
`limited_endpoint_pass` is true. It does not certify stronger BGS claims.

## Result

| check | value |
| --- | --- |
| limited code gate | `{limited_code_gate}` |
| limited doc gate | `{limited_doc_gate}` |
| limited endpoint pass | `{limited_endpoint_pass}` |
| missing artifacts | `{len(missing)}` |
| missing nonclaims | `{len(missing_nonclaims)}` |

## Next Decision

If the user accepts the limited B16 endpoint, the BGS debugging/reporting
campaign can close with explicit nonclaims. If the user wants stronger claims,
the next branch must be separately gated for active CBL, full Section 5/full
54, posterior convergence, or shock/counterfactual replication.
"""
    CLOSE.write_text(close, encoding="utf-8")
    README.write_text(
        "# BGS D135 Post-D134 Final Code/Doc Gate Audit\n\n"
        "This package audits whether the D134 B16-with-limits endpoint satisfies "
        "final code/doc gates with explicit nonclaims.\n",
        encoding="utf-8",
    )

    print(json.dumps({
        "verdict": result["verdict"],
        "limited_endpoint_pass": limited_endpoint_pass,
        "report": rel(REPORT),
        "validation": rel(RESULT_JSON),
        "close_record": rel(CLOSE),
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

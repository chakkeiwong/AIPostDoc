#!/usr/bin/env python3
"""Write D133 B16 acceptance packet and validation artifacts."""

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

D125 = FOUNDATION / "bgs_d125_thread_limited_runtime_acceleration_and_contract_decision_2026_06_27"
D127 = FOUNDATION / "bgs_d127_final_restricted_candidate_report_or_strong_posterior_protocol_decision_2026_06_27"
D130 = FOUNDATION / "bgs_d130_restricted_endpoint_senior_pi_acceptance_packet_2026_06_27"
D131 = FOUNDATION / "bgs_d131_active_cbl_full54_continuation_2026_06_27"
D132 = FOUNDATION / "bgs_d132_b16_full_shock_long_replicate_protocol_2026_06_27"

PLAN = ROOT / "docs/plans/bgs_d133_final_report_refresh_or_b16_acceptance_packet_plan_2026_06_28.md"
D132_RESULT = D132 / "run/d132_b16_thread_limited_long_replicate_result.json"
D125_RESULT = D125 / "run/d125_two_long_replicate_comparison_result.json"

PACKET = PKG / "senior_pi_b16_acceptance_packet_d133.md"
CLAIM_TABLE = PKG / "final_claim_gate_table_d133.md"
ARTIFACT_TABLE = PKG / "current_code_artifact_table_d133.md"
VALIDATION_JSON = RUN / "d133_acceptance_packet_validation_result.json"
VALIDATION_TSV = RUN / "d133_required_artifact_validation.tsv"
CLOSE_RECORD = PKG / "d133_phase_close_record.md"
README = PKG / "README.md"


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def fmt(value: Any, digits: int = 4) -> str:
    try:
        return f"{float(value):.{digits}f}"
    except Exception:
        return str(value)


def md_table(rows: list[list[Any]]) -> str:
    widths = [max(len(str(row[i])) for row in rows) for i in range(len(rows[0]))]
    out = [
        "| " + " | ".join(str(rows[0][i]).ljust(widths[i]) for i in range(len(widths))) + " |",
        "| " + " | ".join("-" * widths[i] for i in range(len(widths))) + " |",
    ]
    for row in rows[1:]:
        out.append("| " + " | ".join(str(row[i]).ljust(widths[i]) for i in range(len(widths))) + " |")
    return "\n".join(out)


def artifact_rows() -> list[dict[str, str]]:
    rows = [
        {
            "role": "D133 plan",
            "path": rel(PLAN),
            "required": "yes",
            "why": "evidence contract and skeptical audit for final report refresh",
        },
        {
            "role": "D132 B16 result JSON",
            "path": rel(D132_RESULT),
            "required": "yes",
            "why": "authoritative B16 two-replicate gate",
        },
        {
            "role": "D132 B16 close record",
            "path": rel(D132 / "d132_phase_close_record.md"),
            "required": "yes",
            "why": "phase close and nonclaims",
        },
        {
            "role": "D132 B16 senior readout",
            "path": rel(D132 / "senior_pi_readout_d132.md"),
            "required": "yes",
            "why": "plain-language D132 board update",
        },
        {
            "role": "D132 B16 HDF seed 13221",
            "path": rel(D132 / "run/output/d132_b16_tau_ext1_64w12288_4p_seed13221_64w12288_4p.h5"),
            "required": "yes",
            "why": "first B16 long replicate backend",
        },
        {
            "role": "D132 B16 HDF seed 13222",
            "path": rel(D132 / "run/output/d132_b16_tau_ext2_64w12288_4p_seed13222_64w12288_4p.h5"),
            "required": "yes",
            "why": "second B16 long replicate backend",
        },
        {
            "role": "D125 restricted comparator JSON",
            "path": rel(D125_RESULT),
            "required": "yes",
            "why": "validated restricted fallback comparator",
        },
        {
            "role": "D127 earlier final restricted report",
            "path": rel(D127 / "final_restricted_candidate_report_d127.md"),
            "required": "yes",
            "why": "previous final restricted endpoint",
        },
        {
            "role": "D127 earlier readable PDF",
            "path": rel(D127 / "final_restricted_candidate_report_d127_readable.pdf"),
            "required": "yes",
            "why": "previous rendered senior-PI document",
        },
        {
            "role": "D130 restricted acceptance packet",
            "path": rel(D130 / "senior_pi_plain_text_readout_d130.md"),
            "required": "yes",
            "why": "previous senior-PI acceptance surface",
        },
        {
            "role": "D131 CBL five-object table",
            "path": rel(D131 / "run/d131_cbl_five_object_node_table.tsv"),
            "required": "yes",
            "why": "active lamb_cbl blocker evidence",
        },
        {
            "role": "D131 no-CBL robustness result",
            "path": rel(D131 / "run/d131_no_cbl_mode_centered_mechanics_result.json"),
            "required": "yes",
            "why": "robustness-only nonmain branch evidence",
        },
        {
            "role": "D115 B16 source backend",
            "path": rel(FOUNDATION / "bgs_d115_dual_lane_restricted_posterior_and_full54_repair_2026_06_26/run/output/d115_lane_b16_b11_best_recenter_dime_64w256.h5"),
            "required": "yes",
            "why": "B16 center provenance",
        },
        {
            "role": "D117 B16 preflight",
            "path": rel(FOUNDATION / "bgs_d117_ensemble_diagnostic_contract_and_independent_replicate_preflight_2026_06_27/run/d117_b2_b16_independent_replicate_preflight_result.json"),
            "required": "yes",
            "why": "repaired diagnostic contract nominated B16 longer protocol",
        },
    ]
    return rows


def validate(rows: list[dict[str, str]], packet_text: str, claim_text: str, artifact_text: str) -> dict[str, Any]:
    validation_rows = []
    missing = []
    for row in rows:
        path = ROOT / row["path"]
        exists = path.exists()
        validation_rows.append({**row, "exists": str(exists)})
        if row["required"] == "yes" and not exists:
            missing.append(row["path"])

    required_phrases = [
        "No active lamb_cbl repair",
        "No posterior convergence",
        "No shock extraction",
        "No counterfactual readiness",
        "No QE/CBL headline replication",
        "No unique BGS truth",
        "No source YAML/data/model edit",
    ]
    text = "\n".join([packet_text, claim_text, artifact_text])
    missing_phrases = [phrase for phrase in required_phrases if phrase not in text]
    result = {
        "phase": "D133",
        "git_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False).stdout.strip(),
        "artifact_count": len(rows),
        "missing_required_artifacts": missing,
        "missing_required_nonclaim_phrases": missing_phrases,
        "d132_result_verdict": read_json(D132_RESULT).get("verdict") if D132_RESULT.exists() else "missing",
        "d125_result_verdict": read_json(D125_RESULT).get("verdict") if D125_RESULT.exists() else "missing",
    }
    result["validation_pass"] = not missing and not missing_phrases and result["d132_result_verdict"] == "D132_B16_LONG_REPLICATES_SUPPORT_REPORT_CANDIDATE_WITH_LIMITS"
    result["verdict"] = "D133_ACCEPTANCE_PACKET_VALIDATED" if result["validation_pass"] else "D133_ACCEPTANCE_PACKET_VALIDATION_BLOCKED"

    with VALIDATION_TSV.open("w", encoding="utf-8", newline="") as handle:
        fields = ["role", "path", "required", "exists", "why"]
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(validation_rows)
    VALIDATION_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return result


def main() -> None:
    PKG.mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    d132 = read_json(D132_RESULT)
    d125 = read_json(D125_RESULT)
    d132_decision = d132["decision"]
    d125_decision = d125["decision"]
    reps = d132["replicate_summaries"]

    claim_rows = [
        ["claim/question", "D133 status", "evidence", "nonclaim boundary"],
        [
            "Current strongest report candidate",
            "B16-with-limits nominated",
            "D132 two long replicates pass finite/moving, acceptance, tau-reportable, log-prob spread, watched spread",
            "Not unique BGS truth",
        ],
        [
            "Restricted fallback",
            "D125/D127 remains validated fallback",
            "D125 restricted report gate passed; D127/D130 packet exists",
            "Fallback does not repair full/active CBL",
        ],
        [
            "Active lamb_cbl",
            "blocked",
            "D118/D120/D131 five-object active CBL contract unresolved",
            "No active lamb_cbl repair",
        ],
        [
            "Full Section 5/full 54",
            "not claimed",
            "D131 row disposition remains unresolved for full surface",
            "No full Section 5 BGS truth",
        ],
        [
            "Posterior convergence",
            "not claimed",
            "D132 tau-reportable passed, tau-strong failed",
            "No posterior convergence or posterior moments",
        ],
        [
            "Shock/counterfactuals",
            "not authorized",
            "No shock/counterfactual gate has run after D132",
            "No shock extraction or counterfactual readiness",
        ],
        [
            "QE/CBL headline replication",
            "blocked",
            "Active CBL and shock/counterfactual gates remain missing",
            "No QE/CBL headline replication",
        ],
    ]
    claim_text = f"""# D133 Final Claim Gate Table

Date: 2026-06-28

{md_table(claim_rows)}

## Required Nonclaims

```text
No active lamb_cbl repair.
No full Section 5 BGS truth.
No posterior convergence.
No posterior moment or economic interpretation claim.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline replication.
No unique BGS truth.
No source YAML/data/model edit.
```
"""
    CLAIM_TABLE.write_text(claim_text, encoding="utf-8")

    rows = artifact_rows()
    artifact_table = [["role", "path", "status", "why"]]
    for row in rows:
        path = ROOT / row["path"]
        artifact_table.append([row["role"], row["path"], "exists" if path.exists() else "MISSING", row["why"]])
    artifact_text = f"""# D133 Current Code And Artifact Table

Date: 2026-06-28

{md_table(artifact_table)}
"""
    ARTIFACT_TABLE.write_text(artifact_text, encoding="utf-8")

    rep_table = [["seed", "steps", "acceptance", "min steps/(50 tau)", "best log prob"]]
    for row in reps:
        rep_table.append([
            row["seed"],
            row["active_steps"],
            fmt(row["acceptance_fraction"], 4),
            fmt(row["min_nsteps_over_50tau"], 4),
            fmt(row["log_prob_max"], 4),
        ])

    packet_text = f"""# Senior PI B16 Acceptance Packet D133

Date: 2026-06-28

## One-Sentence Verdict

Refresh the current BGS final report around B16 as the strongest current
report candidate, with explicit limits. Keep D125/D127 as the validated
restricted fallback.

## Why This Changes The Previous Endpoint

D127/D130 was an honest restricted endpoint. D132 adds stronger evidence: B16,
the D115/D117-nominated full/shock candidate, now has two independent long
replicates that pass the report-candidate diagnostic gate.

## B16 Evidence

{md_table(rep_table)}

| gate | value |
| --- | --- |
| D132 verdict | `{d132.get('verdict')}` |
| B16 report support | `{d132_decision.get('b16_report_support')}` |
| best log-prob spread | `{fmt(d132_decision.get('best_log_prob_spread'), 4)}` |
| worst watched spread/sd | `{fmt(d132_decision.get('worst_watched_median_spread_over_pooled_sd'), 4)}` |
| tau reportable | `{d132_decision.get('tau_reportable')}` |
| tau strong/convergence | `{d132_decision.get('tau_strong')}` |

## Restricted Fallback

| item | status |
| --- | --- |
| D125 verdict | `{d125.get('verdict')}` |
| restricted report candidate | `{d125_decision.get('restricted_report_gate_candidate')}` |
| restricted tau reportable | `{d125_decision.get('tau_reportable_both')}` |
| D127/D130 report | validated earlier, retained as fallback |

## Recommendation

Use D132/B16 as the current strongest report candidate with limits. The final
reader-facing document should say that the project has moved beyond the earlier
restricted-only endpoint, but it should also keep the restricted endpoint as the
fallback and preserve all active-CBL/full-truth nonclaims.

## Remaining Blockers

| blocker | status |
| --- | --- |
| active `lamb_cbl` | blocked by the five-object CBL contract |
| full Section 5/full 54 | not claimed |
| posterior convergence | not established; D132 tau-strong failed |
| shock extraction | not authorized |
| counterfactual readiness | not authorized |
| QE/CBL headline replication | blocked |
| unique BGS truth | not claimed |

## Required Nonclaims

```text
No active lamb_cbl repair.
No full Section 5 BGS truth.
No posterior convergence.
No posterior moment or economic interpretation claim.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline replication.
No unique BGS truth.
No source YAML/data/model edit.
```

## Next Action

Write or refresh the final senior-PI-readable report/PDF so its lead candidate
is B16-with-limits, and then validate every referenced path and nonclaim before
any overall completion claim.
"""
    PACKET.write_text(packet_text, encoding="utf-8")

    validation = validate(rows, packet_text, claim_text, artifact_text)

    close_text = f"""# D133 Phase Close Record

Date: 2026-06-28

## Verdict

```text
{'D133_B16_ACCEPTANCE_PACKET_READY_FINAL_REPORT_REFRESH_REQUIRED' if validation['validation_pass'] else 'D133_BLOCKED_PENDING_VALIDATION_REPAIR'}
```

## Decision

D133 accepts the B16-with-limits direction for the next final report refresh.
It does not by itself complete the overall BGS project because the refreshed
reader-facing final report/PDF still needs to be written or updated and
validated.

## Validation

| check | status |
| --- | --- |
| validation result | `{validation['verdict']}` |
| missing artifacts | `{len(validation['missing_required_artifacts'])}` |
| missing nonclaim phrases | `{len(validation['missing_required_nonclaim_phrases'])}` |
| D132 verdict | `{validation['d132_result_verdict']}` |

## Next Frontier

```text
D134_WRITE_REFRESHED_FINAL_B16_REPORT_AND_VALIDATE_PACKAGE
```

No active lamb_cbl repair.
No posterior convergence.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline replication.
No unique BGS truth.
No source YAML/data/model edit.
"""
    CLOSE_RECORD.write_text(close_text, encoding="utf-8")

    README.write_text(
        "# BGS D133 Final Report Refresh Or B16 Acceptance Packet\n\n"
        "D133 decides how D132 changes the prior restricted endpoint. It accepts "
        "B16-with-limits as the next report direction and preserves D125/D127 as "
        "the validated fallback. D133 is not an overall project completion claim.\n",
        encoding="utf-8",
    )

    print(json.dumps({
        "packet": rel(PACKET),
        "claim_table": rel(CLAIM_TABLE),
        "artifact_table": rel(ARTIFACT_TABLE),
        "validation": rel(VALIDATION_JSON),
        "close_record": rel(CLOSE_RECORD),
        "validation_pass": validation["validation_pass"],
        "next_frontier": "D134_WRITE_REFRESHED_FINAL_B16_REPORT_AND_VALIDATE_PACKAGE",
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

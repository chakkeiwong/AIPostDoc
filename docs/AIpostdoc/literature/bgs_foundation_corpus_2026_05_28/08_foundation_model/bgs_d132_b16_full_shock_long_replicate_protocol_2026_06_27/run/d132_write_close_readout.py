#!/usr/bin/env python3
"""Write D132 close/readout artifacts after the B16 long-replicate gate.

This script is intentionally read-only with respect to source model inputs. It
only reads D132/D125/D131 evidence and writes package-local report artifacts.
It must not be used to claim overall BGS completion; it closes the D132 phase.
"""

from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D132_RESULT = RUN / "d132_b16_thread_limited_long_replicate_result.json"
D132_REPLICATE_TSV = RUN / "d132_b16_thread_limited_replicate_summary.tsv"
D132_WATCHED_TSV = RUN / "d132_b16_thread_limited_watched_spread_summary.tsv"
D132_PARAM_TSV = RUN / "d132_b16_thread_limited_parameter_summary.tsv"

D125 = FOUNDATION / "bgs_d125_thread_limited_runtime_acceleration_and_contract_decision_2026_06_27"
D125_RESULT = D125 / "run/d125_two_long_replicate_comparison_result.json"
D125_REPLICATE_TSV = D125 / "run/d125_two_long_replicate_summary.tsv"

D131 = FOUNDATION / "bgs_d131_active_cbl_full54_continuation_2026_06_27"
D131_NODE_TABLE = D131 / "run/d131_cbl_five_object_node_table.tsv"
D131_ROW_DISPOSITION = D131 / "run/d131_full54_removed_row_disposition.tsv"

CLOSE_RECORD = PKG / "d132_phase_close_record.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d132.md"
GAP_LEDGER = PKG / "d132_gap_ledger.md"
COMPARISON = PKG / "d132_b16_vs_d125_restricted_comparison.md"


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def read_tsv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def fmt_bool(value: Any) -> str:
    return "pass" if bool(value) else "fail"


def fmt_float(value: Any, digits: int = 4) -> str:
    try:
        return f"{float(value):.{digits}f}"
    except Exception:
        return "NA"


def md_table(rows: list[list[Any]]) -> str:
    if not rows:
        return ""
    widths = [max(len(str(row[i])) for row in rows) for i in range(len(rows[0]))]
    out: list[str] = []
    header = "| " + " | ".join(str(rows[0][i]).ljust(widths[i]) for i in range(len(widths))) + " |"
    sep = "| " + " | ".join("-" * widths[i] for i in range(len(widths))) + " |"
    out.extend([header, sep])
    for row in rows[1:]:
        out.append("| " + " | ".join(str(row[i]).ljust(widths[i]) for i in range(len(widths))) + " |")
    return "\n".join(out)


def replicate_table(rows: list[dict[str, Any]]) -> str:
    table = [[
        "label",
        "seed",
        "steps",
        "walkers",
        "finite",
        "acceptance",
        "max tau",
        "min steps/(50 tau)",
        "best log prob",
    ]]
    for row in rows:
        table.append([
            row.get("label", "NA"),
            row.get("seed", "NA"),
            row.get("active_steps", row.get("steps_requested", "NA")),
            row.get("walkers", "NA"),
            row.get("log_prob_all_finite", "NA"),
            fmt_float(row.get("acceptance_fraction"), 4),
            fmt_float(row.get("rough_tau_max"), 4),
            fmt_float(row.get("min_nsteps_over_50tau"), 4),
            fmt_float(row.get("log_prob_max"), 4),
        ])
    return md_table(table)


def failed_gate_list(decision: dict[str, Any]) -> list[str]:
    checks = {
        "replicate_count_at_least_2": int(decision.get("replicate_count", 0)) >= 2,
        "finite_moving": decision.get("finite_moving"),
        "acceptance_ok": decision.get("acceptance_ok"),
        "tau_reportable": decision.get("tau_reportable"),
        "watched_spread_ok": decision.get("watched_spread_ok"),
        "logprob_neighborhood_ok": decision.get("logprob_neighborhood_ok"),
    }
    return [name for name, ok in checks.items() if not bool(ok)]


def main() -> None:
    if not D132_RESULT.exists():
        raise SystemExit(f"missing D132 result: {D132_RESULT}")
    result = read_json(D132_RESULT)
    d125 = read_json(D125_RESULT) if D125_RESULT.exists() else {}
    replicate_rows = result.get("replicate_summaries") or []
    if not isinstance(replicate_rows, list):
        replicate_rows = []
    decision = result.get("decision") or {}
    if not isinstance(decision, dict):
        decision = {}
    pass_gate = bool(decision.get("b16_report_support"))
    replicate_count = int(decision.get("replicate_count", 0))
    second_required = bool(decision.get("second_independent_replicate_required_for_report_gate"))
    failed = failed_gate_list(decision)

    if pass_gate:
        phase_verdict = "D132_B16_FULL_SHOCK_REPORT_CANDIDATE_WITH_LIMITS"
        recommendation = (
            "D132 nominates B16 as the strongest current report candidate, with explicit limits. "
            "It still does not repair active lamb_cbl, full Section 5 BGS truth, posterior "
            "convergence, shock extraction, counterfactuals, or QE/CBL headline replication."
        )
        next_frontier = "D133_FINAL_REPORT_REFRESH_OR_B16_ACCEPTANCE_PACKET"
        close_status = "phase_close"
    elif replicate_count < 2 and second_required:
        phase_verdict = "D132_IN_PROGRESS_SECOND_REPLICATE_RUNNING_OR_REQUIRED"
        recommendation = (
            "D132 has one tau-reportable B16 extension replicate. This is not a final "
            "blocked or passing D132 close; the predeclared second independent replicate "
            "must finish and be merged before the phase verdict is authoritative."
        )
        next_frontier = "D132_WAIT_FOR_SECOND_INDEPENDENT_12288_STEP_REPLICATE"
        close_status = "interim_not_phase_close"
    else:
        phase_verdict = "D132_B16_BLOCKED_KEEP_D125_RESTRICTED_ENDPOINT"
        recommendation = (
            "D132 does not pass the two-replicate B16 report gate. Keep the D125/D127 "
            "restricted endpoint as the current honest report endpoint while preserving the "
            "exact D132 blocker for any later source-backed node."
        )
        next_frontier = "D132_LOCALIZE_FAILED_GATE_OR_RETURN_TO_RESTRICTED_ENDPOINT"
        close_status = "phase_close"

    gate_rows = [
        ["gate", "status", "evidence"],
        ["replicate count >= 2", fmt_bool(int(decision.get("replicate_count", 0)) >= 2), decision.get("replicate_count", "NA")],
        ["finite and moving", fmt_bool(decision.get("finite_moving")), decision.get("finite_moving", "NA")],
        ["acceptance above floor", fmt_bool(decision.get("acceptance_ok")), decision.get("acceptance_ok", "NA")],
        ["tau reportable", fmt_bool(decision.get("tau_reportable")), decision.get("tau_reportable", "NA")],
        ["best log-prob spread", fmt_bool(decision.get("logprob_neighborhood_ok")), fmt_float(decision.get("best_log_prob_spread"), 4)],
        ["watched-parameter spread", fmt_bool(decision.get("watched_spread_ok")), fmt_float(decision.get("worst_watched_median_spread_over_pooled_sd"), 4)],
        ["tau strong/convergence", fmt_bool(decision.get("tau_strong")), "explanatory only; not a convergence claim"],
    ]

    d125_rows = read_tsv(D125_REPLICATE_TSV)
    d132_rows = read_tsv(D132_REPLICATE_TSV)
    watched_rows = read_tsv(D132_WATCHED_TSV)
    worst_watched = watched_rows[0] if watched_rows else {}

    comparison = f"""# D132 B16 Versus D125 Restricted Comparison

Date: 2026-06-28

## D132 Gate Verdict

```text
{phase_verdict}
```

## D132 B16 Replicates

{replicate_table(replicate_rows)}

## D132 Gate Table

{md_table(gate_rows)}

## D125 Restricted Comparator

D125 verdict: `{d125.get('verdict', 'NA')}`.

D125 decision:

{md_table([
    ['check', 'status'],
    ['finite both', fmt_bool((d125.get('decision') or {}).get('finite_both'))],
    ['acceptance both', fmt_bool((d125.get('decision') or {}).get('acceptance_both'))],
    ['tau reportable both', fmt_bool((d125.get('decision') or {}).get('tau_reportable_both'))],
    ['parameter spread ok', fmt_bool((d125.get('decision') or {}).get('parameter_spread_ok'))],
    ['restricted report gate candidate', fmt_bool((d125.get('decision') or {}).get('restricted_report_gate_candidate'))],
])}

## Comparator Interpretation

{recommendation}

The comparison is deliberately narrow: it compares B16 reportability to the
validated restricted report endpoint. It does not compare economic
counterfactuals, posterior moments, QE/CBL headlines, or active-CBL truth.

## Artifact Manifest

| artifact | path |
| --- | --- |
| D132 result JSON | `{rel(D132_RESULT)}` |
| D132 replicate TSV | `{rel(D132_REPLICATE_TSV)}` |
| D132 parameter TSV | `{rel(D132_PARAM_TSV)}` |
| D132 watched spread TSV | `{rel(D132_WATCHED_TSV) if D132_WATCHED_TSV.exists() else 'none'}` |
| D125 comparator JSON | `{rel(D125_RESULT)}` |
| D125 replicate TSV | `{rel(D125_REPLICATE_TSV)}` |

## Failed Gates

```text
{', '.join(failed) if failed else 'none'}
```

## Worst Watched Spread

```text
{json.dumps(worst_watched, indent=2, sort_keys=True) if worst_watched else 'not available or not needed'}
```
"""

    close = f"""# D132 Phase Close Record

Date: 2026-06-28

Close status: `{close_status}`.

## Verdict

```text
{phase_verdict}
```

## Objective

Test the D115-B16 full/shock candidate under the repaired D117 diagnostic
contract and D125-style long-replicate evidence.

## Evidence Contract Result

{md_table(gate_rows)}

## Interpretation

{recommendation}

## Nonclaims

```text
No active lamb_cbl repair.
No full 54-parameter or full Section 5 BGS truth claim.
No posterior convergence or posterior-moment economic interpretation claim.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline replication.
No source YAML/data/model edit.
No overall BGS project completion claim.
```

## Next Frontier

```text
{next_frontier}
```

If `close_status` is `interim_not_phase_close`, this file is a staging readout,
not a D132 close. If D132 passes, the next step is a final-report refresh or
acceptance packet that decides how B16-with-limits changes the D127 restricted
report. If D132 blocks, the next step is to localize the failed gate or keep
D125/D127 as the current resolved-or-blocked endpoint.
"""

    readout = f"""# Senior PI Readout: D132 B16 Full/Shock Long-Replicate Gate

Date: 2026-06-28

## One-Sentence Verdict

{recommendation}

## What Was Tested

D132 tested B16, the strongest surviving source/comparator-backed full/shock
candidate, against the same class of long-replicate evidence that made the
D125 restricted endpoint reportable.

## D132 Diagnostics

{replicate_table(replicate_rows)}

## Gate Result

{md_table(gate_rows)}

## How This Changes The Board

| issue | status after D132 |
| --- | --- |
| B16 full/shock report candidate | `{phase_verdict}` |
| D125/D127 restricted endpoint | remains the validated fallback and current honest endpoint unless B16 is accepted in a refreshed report |
| active `lamb_cbl` | still blocked as a separate model-design issue |
| no-CBL Appendix-J branch | robustness-only, not main BGS completion |
| posterior convergence | not claimed |
| shock/counterfactual/QE headline replication | not authorized |

## Decision Needed Later

The next senior-PI decision is not whether D132 proves unique BGS truth. It is
whether the final report should remain the D127 restricted endpoint or be
refreshed to name B16 as the strongest current report candidate with the same
explicit nonclaims.
"""

    gap = f"""# D132 Gap Ledger

Date: 2026-06-28

| gap | D132 status | next justified action |
| --- | --- | --- |
| B16 full/shock long-replicate gate | `{phase_verdict}` | `{next_frontier}` |
| active `lamb_cbl` | blocked by D118/D120/D131 five-object source/design contract | no ordinary active restoration; only new source-backed model-design node |
| full 54-row surface | unresolved; D131 row disposition remains active evidence | do not claim full-54 unless a later source-backed surface passes |
| D125 restricted endpoint | validated fallback | keep as current honest endpoint if D132 blocks |
| posterior convergence | not established | separate strong posterior protocol would be required for posterior moment/economic claims |
| shock/counterfactuals | not authorized | only after final report candidate and explicit shock/counterfactual gate |
| final code/doc | not complete from D132 alone | write final refresh/acceptance packet before any overall completion claim |

## Source Evidence Pointers

| evidence | path |
| --- | --- |
| D131 CBL five-object node table | `{rel(D131_NODE_TABLE)}` |
| D131 full54 row disposition | `{rel(D131_ROW_DISPOSITION)}` |
| D132 comparison | `{rel(COMPARISON)}` |
| D132 senior readout | `{rel(SENIOR_READOUT)}` |
"""

    COMPARISON.write_text(comparison, encoding="utf-8")
    CLOSE_RECORD.write_text(close, encoding="utf-8")
    SENIOR_READOUT.write_text(readout, encoding="utf-8")
    GAP_LEDGER.write_text(gap, encoding="utf-8")

    print(json.dumps({
        "phase_verdict": phase_verdict,
        "close_status": close_status,
        "pass_gate": pass_gate,
        "failed_gates": failed,
        "artifacts": {
            "comparison": rel(COMPARISON),
            "close_record": rel(CLOSE_RECORD),
            "senior_readout": rel(SENIOR_READOUT),
            "gap_ledger": rel(GAP_LEDGER),
        },
        "next_frontier": next_frontier,
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

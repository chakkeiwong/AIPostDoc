#!/usr/bin/env python3
"""Write D136 close/readout artifacts after the B16 strong-tau continuation."""

from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
FOUNDATION = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

D136_RESULT = RUN / "d136_b16_strong_tau_continuation_result.json"
D136_COMBINED_TSV = RUN / "d136_b16_combined_replicate_summary.tsv"
D136_WATCHED_TSV = RUN / "d136_b16_watched_spread_summary.tsv"
D136_PARAM_TSV = RUN / "d136_b16_combined_parameter_summary.tsv"

D132 = FOUNDATION / "bgs_d132_b16_full_shock_long_replicate_protocol_2026_06_27"
D132_RESULT = D132 / "run/d132_b16_thread_limited_long_replicate_result.json"
D134 = FOUNDATION / "bgs_d134_refreshed_final_b16_report_and_package_validation_2026_06_28"
D135 = FOUNDATION / "bgs_d135_post_d134_final_code_doc_gate_audit_2026_06_28"

CLOSE_RECORD = PKG / "d136_phase_close_record.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d136.md"
GAP_LEDGER = PKG / "d136_gap_ledger.md"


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
    out = [
        "| " + " | ".join(str(rows[0][i]).ljust(widths[i]) for i in range(len(widths))) + " |",
        "| " + " | ".join("-" * widths[i] for i in range(len(widths))) + " |",
    ]
    for row in rows[1:]:
        out.append("| " + " | ".join(str(row[i]).ljust(widths[i]) for i in range(len(widths))) + " |")
    return "\n".join(out)


def combined_table(rows: list[dict[str, Any]]) -> str:
    table = [[
        "seed",
        "old steps",
        "new steps",
        "combined steps",
        "finite",
        "acceptance",
        "max tau",
        "min steps/(50 tau)",
        "best log prob",
    ]]
    for row in rows:
        table.append([
            row.get("seed", "NA"),
            row.get("old_steps", "NA"),
            row.get("new_steps", "NA"),
            row.get("active_steps", "NA"),
            row.get("log_prob_all_finite", "NA"),
            fmt_float(row.get("acceptance_fraction"), 4),
            fmt_float(row.get("rough_tau_max"), 4),
            fmt_float(row.get("min_nsteps_over_50tau"), 4),
            fmt_float(row.get("log_prob_max"), 4),
        ])
    return md_table(table)


def failed_gate_list(decision: dict[str, Any]) -> list[str]:
    checks = {
        "seed_count_at_least_2": int(decision.get("seed_count", 0)) >= 2,
        "finite_moving": decision.get("finite_moving"),
        "acceptance_ok": decision.get("acceptance_ok"),
        "tau_strong": decision.get("tau_strong"),
        "watched_spread_ok": decision.get("watched_spread_ok"),
        "logprob_neighborhood_ok": decision.get("logprob_neighborhood_ok"),
    }
    return [name for name, ok in checks.items() if not bool(ok)]


def main() -> None:
    if not D136_RESULT.exists():
        raise SystemExit(f"missing D136 result: {D136_RESULT}")
    result = read_json(D136_RESULT)
    decision = result.get("decision") or {}
    if not isinstance(decision, dict):
        decision = {}
    combined_rows = result.get("combined_summaries") or []
    if not isinstance(combined_rows, list):
        combined_rows = []
    append_rows = result.get("append_summaries") or []
    if not isinstance(append_rows, list):
        append_rows = []

    verdict = result.get("verdict", "UNKNOWN")
    if verdict == "D136_SMOKE_OR_PARTIAL_APPEND_INTERIM_NOT_PHASE_CLOSE":
        close_status = "interim_not_phase_close"
    else:
        close_status = "phase_close"

    if bool(decision.get("b16_strong_tau_diagnostic_support")):
        one_sentence = (
            "D136 upgrades B16 from a report candidate with limits to a stronger "
            "posterior-diagnostic candidate with limits: both D132 seeds pass the "
            "predeclared strong tau gate after append-only continuation."
        )
        next_frontier = (
            "Refresh the final report around the D136 stronger diagnostic, or decide "
            "whether a separate shock/counterfactual or active-CBL branch is desired."
        )
    elif close_status == "interim_not_phase_close":
        one_sentence = (
            "D136 has only a smoke or partial append result; it is not a phase close "
            "and cannot change the B16 claim class."
        )
        next_frontier = "Run both D136 seed continuations and recompute the combined gate."
    else:
        one_sentence = (
            "D136 preserves B16 as a report candidate with limits, but the stronger "
            "tau diagnostic gate remains blocked under the tested budget."
        )
        next_frontier = (
            "Either extend both seeds again under a patched budget addendum or keep "
            "D134/D135 as the limited endpoint."
        )

    gate_rows = [
        ["gate", "status", "evidence"],
        ["seed count >= 2", fmt_bool(int(decision.get("seed_count", 0)) >= 2), decision.get("seed_count", "NA")],
        ["finite and moving", fmt_bool(decision.get("finite_moving")), decision.get("finite_moving", "NA")],
        ["acceptance above floor", fmt_bool(decision.get("acceptance_ok")), decision.get("acceptance_ok", "NA")],
        ["tau strong", fmt_bool(decision.get("tau_strong")), "requires min steps/(50 tau) >= 1.0 for every combined seed"],
        ["best log-prob spread", fmt_bool(decision.get("logprob_neighborhood_ok")), fmt_float(decision.get("best_log_prob_spread"), 4)],
        ["watched-parameter spread", fmt_bool(decision.get("watched_spread_ok")), fmt_float(decision.get("worst_watched_median_spread_over_pooled_sd"), 4)],
    ]
    failed = failed_gate_list(decision)
    watched_rows = read_tsv(D136_WATCHED_TSV)
    worst_watched = watched_rows[0] if watched_rows else {}

    senior = f"""# Senior PI Readout: D136 B16 Strong-Tau Continuation

Date: 2026-06-28

## One-Sentence Verdict

{one_sentence}

## What Was Tested

D136 extended the two D132 B16 chains in a package-local append-only protocol.
The old D132 HDF files were read-only inputs; D136 wrote new HDF files and then
combined old plus new samples by seed for diagnostics.

## Combined Diagnostics

{combined_table(combined_rows)}

## Gate Result

{md_table(gate_rows)}

## Interpretation

The D136 diagnostic can strengthen or fail to strengthen the B16 posterior
diagnostic gate. It does not repair active `lamb_cbl`, does not establish full
Section 5/full-54 BGS truth, and does not authorize shock extraction or
counterfactuals.

## Next Frontier

{next_frontier}

## Required Nonclaims

```text
No active lamb_cbl repair.
No full Section 5 BGS truth.
No full 54-parameter BGS truth.
No publication-grade posterior convergence claim.
No posterior moment or economic interpretation claim.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline replication.
No unique BGS truth.
No source YAML/data/model edit.
```
"""

    gap = f"""# D136 Gap Ledger

Date: 2026-06-28

| gap | D136 status | next justified action |
| --- | --- | --- |
| B16 strong tau diagnostic | `{verdict}` | {next_frontier} |
| D134/D135 limited endpoint | still valid | keep as limited code/doc endpoint unless refreshed after D136 |
| active `lamb_cbl` | still blocked by D118/D120/D131 five-object source/design contract | no ordinary active restoration; only new source-backed model-design node |
| full Section 5/full 54 | still not claimed | requires separate source-backed full-surface gate |
| posterior moments/economic interpretation | still not claimed | requires separately declared posterior inference gate |
| shock/counterfactuals | not authorized | requires explicit target-figure and runtime gate |
| QE/CBL headline replication | still blocked | requires active-CBL and shock/counterfactual gates |

## Failed Gates

```text
{', '.join(failed) if failed else 'none'}
```

## Artifacts

| artifact | path |
| --- | --- |
| D136 result JSON | `{rel(D136_RESULT)}` |
| D136 combined TSV | `{rel(D136_COMBINED_TSV)}` |
| D136 parameter TSV | `{rel(D136_PARAM_TSV)}` |
| D136 watched spread TSV | `{rel(D136_WATCHED_TSV) if D136_WATCHED_TSV.exists() else 'none'}` |
| D132 prior result JSON | `{rel(D132_RESULT)}` |
| D134 PDF | `{rel(D134 / 'refreshed_final_b16_report_d134.pdf')}` |
| D135 gate audit | `{rel(D135 / 'd135_final_code_doc_gate_audit_report.md')}` |

## Worst Watched Spread

```text
{json.dumps(worst_watched, indent=2, sort_keys=True) if worst_watched else 'not available'}
```
"""

    close = f"""# D136 Phase Close Record

Date: 2026-06-28

Close status: `{close_status}`.

## Verdict

```text
{verdict}
```

## Objective

Test whether append-only continuation of the two D132 B16 chains clears the
predeclared strong tau diagnostic gate.

## Evidence Contract Result

{md_table(gate_rows)}

## Interpretation

{one_sentence}

## Nonclaims

```text
No active lamb_cbl repair.
No full 54-parameter or full Section 5 BGS truth claim.
No publication-grade posterior convergence claim.
No posterior moment or economic interpretation claim.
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
"""

    SENIOR_READOUT.write_text(senior, encoding="utf-8")
    GAP_LEDGER.write_text(gap, encoding="utf-8")
    CLOSE_RECORD.write_text(close, encoding="utf-8")


if __name__ == "__main__":
    main()

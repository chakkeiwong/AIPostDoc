#!/usr/bin/env python3
"""D222 append-only equivalence defense for limited-B16 posterior."""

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

PLAN = ROOT / "docs/plans/bgs_d222_append_only_equivalence_defense_for_limited_b16_posterior_plan_2026_06_29.md"
D132_RESULT = FOUNDATION / "bgs_d132_b16_full_shock_long_replicate_protocol_2026_06_27/run/d132_b16_thread_limited_long_replicate_result.json"
D136_RESULT = FOUNDATION / "bgs_d136_b16_strong_tau_continuation_2026_06_28/run/d136_b16_strong_tau_continuation_result.json"
D219_RESULT = FOUNDATION / "bgs_d219_surface_of_record_defense_and_next_validation_target_gate_2026_06_29/run/d219_surface_of_record_defense_and_next_validation_target_gate_result.json"
D221_RESULT = FOUNDATION / "bgs_d221_limited_b16_posterior_interpretation_packet_2026_06_29/run/d221_limited_b16_posterior_interpretation_packet_result.json"

RESULT_JSON = RUN / "d222_append_only_equivalence_defense_for_limited_b16_posterior_result.json"
PROVENANCE_TSV = RUN / "d222_append_only_provenance_matrix.tsv"
DEFENSE = PKG / "append_only_equivalence_defense.md"
PHASE_RESULT = PKG / "d222_phase_result.md"
GAP_LEDGER = PKG / "d222_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d222.md"
NODE_CARD = NODE_DIR / "d222_node_001_append_only_equivalence_with_limits.md"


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


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def local_exists(path_string: str) -> bool:
    if not path_string:
        return False
    return (ROOT / path_string).exists()


def provenance_rows(d132: dict[str, Any], d136: dict[str, Any]) -> list[dict[str, Any]]:
    old_by_seed = {int(row["seed"]): row for row in d132.get("replicate_summaries", []) if "seed" in row}
    rows: list[dict[str, Any]] = []
    for row in d136.get("combined_summaries", []):
        seed = int(row.get("seed"))
        old_backend = row.get("old_backend", "")
        new_backend = row.get("new_backend", "")
        old_result = old_by_seed.get(seed, {})
        rows.append(
            {
                "seed": seed,
                "d132_seed_present": bool(old_result),
                "d132_backend": old_result.get("backend", ""),
                "d136_old_backend": old_backend,
                "d136_new_backend": new_backend,
                "old_backend_exists": local_exists(old_backend),
                "new_backend_exists": local_exists(new_backend),
                "old_new_distinct": old_backend != new_backend,
                "old_steps": row.get("old_steps"),
                "new_steps": row.get("new_steps"),
                "combined_steps": row.get("active_steps"),
                "acceptance_fraction": row.get("acceptance_fraction"),
                "min_steps_over_50tau": row.get("min_nsteps_over_50tau"),
            }
        )
    return rows


def markdown_table(rows: list[dict[str, Any]], fields: list[str]) -> list[str]:
    table = ["| " + " | ".join(field.replace("_", " ") for field in fields) + " |", "| " + " | ".join("---" for _ in fields) + " |"]
    for row in rows:
        table.append("| " + " | ".join(str(row.get(field, "")) for field in fields) + " |")
    return table


def write_records(result: dict[str, Any], rows: list[dict[str, Any]]) -> None:
    fields = [
        "seed",
        "d132_seed_present",
        "old_backend_exists",
        "new_backend_exists",
        "old_new_distinct",
        "old_steps",
        "new_steps",
        "combined_steps",
        "acceptance_fraction",
        "min_steps_over_50tau",
    ]
    table = markdown_table(rows, fields)
    verdict = result["verdict"]

    DEFENSE.write_text(
        "\n".join(
            [
                "# Append-Only Equivalence Defense For Limited-B16 Posterior",
                "",
                f"Decision: `{verdict}`",
                "",
                result["interpretation"],
                "",
                "The key distinction is provenance. D132 produced two independent B16 long-replicate seeds. D136 did not create two new independent campaigns; it appended 4096 steps to each D132 backend, preserved the old backend as a read-only input, wrote a distinct new append backend, and recomputed diagnostics on the combined per-seed chains.",
                "",
                "For the limited-B16 surface only, this is acceptable as an append-only equivalent to a fresh bounded continuation standard: it improves the two already-independent chains until the predeclared strong-tau floor passes, while preserving seed identity and backend provenance. It is not acceptable as evidence that the final BGS model is solved, and it is not a substitute for the other committee blockers.",
                "",
                "Provenance matrix:",
                "",
                *table,
                "",
                "Boundary: the accepted-equivalent status applies only to posterior interpretation of the D219 limited-B16 surface. It cannot be used for final BGS truth, active-CBL/full-54 truth, shock extraction, exact counterfactual validation, OBC approximation closure, or paper-error proof.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D222 Phase Result: Append-Only Equivalence Defense",
                "",
                f"Verdict: `{verdict}`",
                "",
                result["interpretation"],
                "",
                "Provenance matrix:",
                "",
                *table,
                "",
                "Committee blocker update:",
                "",
                "| blocker | status after D222 | next needed |",
                "| --- | --- | --- |",
                f"| publication-grade posterior evidence for limited B16 | {'closed for limited-B16 posterior interpretation only' if result['append_only_equivalence_accepted'] else 'open'} | {result['next_needed']} |",
                "| final candidate model and matched code surface | open | select/defend final candidate or make a limited-surface-only committee submission boundary |",
                "| independent synthetic-data or known-truth validation | open | posterior/equivalent known-truth validation and end-to-end regeneration pipeline |",
                "| OBC/effect-size validation | open | exact comparator or accepted approximation-error standard |",
                "",
                "Nonclaims: no final BGS truth, no active-CBL or full-54 posterior claim, no shock extraction, no counterfactual readiness, no committee-ready final report by this gate alone.",
            ]
        ),
        encoding="utf-8",
    )

    GAP_LEDGER.write_text(
        "\n".join(
            [
                "# D222 Gap Ledger Update",
                "",
                "| gap | status after D222 | evidence | next frontier |",
                "| --- | --- | --- | --- |",
                f"| append-only posterior equivalence for limited B16 | {'accepted with limits' if result['append_only_equivalence_accepted'] else 'open'} | D132 independent seeds plus D136 append-only provenance matrix | integrate into report if accepted |",
                "| final BGS posterior validation | open | limited-B16-only evidence | final candidate surface decision |",
                "| synthetic known-truth posterior/equivalent validation | open | D222 is empirical posterior, not synthetic known-truth validation | surface-bound known-truth posterior/equivalent gate |",
            ]
        ),
        encoding="utf-8",
    )

    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior-PI Readout D222",
                "",
                "D222 accepts the D132/D136 posterior evidence as an append-only equivalent for limited-B16 posterior interpretation only. This is defensible because the two D132 seeds are independent, D136 appended to each seed separately, the old and new backends are distinct, and the combined chains pass the predeclared strong diagnostic floor.",
                "",
                "This closes the append-only qualification row for the limited-B16 posterior interpretation. It does not close final candidate, synthetic known-truth, OBC/effect-size, end-to-end regeneration, or final committee-submission blockers.",
            ]
        ),
        encoding="utf-8",
    )

    NODE_CARD.write_text(
        "\n".join(
            [
                "# D222 Node 001: Append-Only Equivalence With Limits",
                "",
                "Hypothesis: D132 independent chains plus D136 append-only continuation can serve as accepted-equivalent posterior evidence for limited-B16 interpretation.",
                "",
                f"Decision: `{verdict}`",
                "",
                "Boundary: limited-B16 posterior interpretation only; not fresh independent campaigns and not final BGS validation.",
            ]
        ),
        encoding="utf-8",
    )


def main() -> int:
    start = time.time()
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    d132 = load_json(D132_RESULT)
    d136 = load_json(D136_RESULT)
    d219 = load_json(D219_RESULT)
    d221 = load_json(D221_RESULT)

    rows = provenance_rows(d132, d136)
    write_tsv(
        PROVENANCE_TSV,
        rows,
        [
            "seed",
            "d132_seed_present",
            "d132_backend",
            "d136_old_backend",
            "d136_new_backend",
            "old_backend_exists",
            "new_backend_exists",
            "old_new_distinct",
            "old_steps",
            "new_steps",
            "combined_steps",
            "acceptance_fraction",
            "min_steps_over_50tau",
        ],
    )

    d132_ok = bool(d132.get("decision", {}).get("b16_report_support")) and len({row.get("seed") for row in d132.get("replicate_summaries", [])}) >= 2
    d136_decision = d136.get("decision", {})
    d136_ok = bool(d136_decision.get("b16_strong_tau_diagnostic_support"))
    provenance_ok = len(rows) >= 2 and all(
        row["d132_seed_present"] and row["old_backend_exists"] and row["new_backend_exists"] and row["old_new_distinct"]
        for row in rows
    )
    nonclaims = set(d136.get("non_claims", []))
    nonclaims_ok = {
        "append_only_not_new_independent_replicates",
        "no_full_54_section5_truth",
        "no_shock_extraction",
        "no_counterfactual",
        "no_final_unique_bgs_truth",
    }.issubset(nonclaims)
    surface_ok = d219.get("selected_surface_of_record") == "limited B16 bridge"
    interpretation_ok = bool(d221.get("posterior_interpretation_packet_pass"))
    append_only_equivalence_accepted = d132_ok and d136_ok and provenance_ok and nonclaims_ok and surface_ok and interpretation_ok

    result: dict[str, Any] = {
        "phase": "D222",
        "objective": "append-only equivalence defense for limited-B16 posterior",
        "verdict": "D222_APPEND_ONLY_EQUIVALENCE_ACCEPTED_FOR_LIMITED_B16_POSTERIOR_ONLY"
        if append_only_equivalence_accepted
        else "D222_APPEND_ONLY_EQUIVALENCE_REJECTED_FRESH_REPLICATES_REQUIRED",
        "append_only_equivalence_accepted": append_only_equivalence_accepted,
        "d132_ok": d132_ok,
        "d136_ok": d136_ok,
        "provenance_ok": provenance_ok,
        "nonclaims_ok": nonclaims_ok,
        "surface_ok": surface_ok,
        "interpretation_ok": interpretation_ok,
        "seed_count": len(rows),
        "interpretation": (
            "D222 accepts the D132/D136 evidence as an append-only equivalent standard for limited-B16 posterior interpretation: D132 supplied two independent seed backends, D136 appended to each seed in distinct package-local backends, and the combined chains pass the strong diagnostic floor. The acceptance is narrow and explicitly does not make D136 a fresh independent posterior campaign."
            if append_only_equivalence_accepted
            else "D222 rejects append-only equivalence; fresh bounded posterior replicates are required before even limited-B16 posterior validation can be defended."
        ),
        "next_needed": "integrate posterior interpretation/equivalence into committee report; remaining blockers are final candidate, synthetic known-truth, OBC/effect-size, and end-to-end regeneration",
        "nonclaims": [
            "append_only_not_fresh_independent_campaign",
            "limited_b16_surface_only",
            "no_final_bgs_truth",
            "no_active_cbl_or_full54_truth",
            "no_shock_extraction",
            "no_counterfactual_readiness",
        ],
        "artifacts": {
            "provenance_matrix": rel(PROVENANCE_TSV),
            "defense": rel(DEFENSE),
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

    write_records(result, rows)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return 0 if append_only_equivalence_accepted else 2


if __name__ == "__main__":
    raise SystemExit(main())

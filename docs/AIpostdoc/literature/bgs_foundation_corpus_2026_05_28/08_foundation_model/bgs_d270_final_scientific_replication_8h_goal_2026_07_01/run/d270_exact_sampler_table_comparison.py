#!/usr/bin/env python3
"""Compare D270 exact sampler-backed summary with printed BGS Tables 1--2."""

from __future__ import annotations

import csv
import json
import math
import subprocess
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
TABLEDIR = PKG / "generated_tables"

D266_TABLE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d266_published_results_graph_table_replication_dossier_2026_06_30/generated_tables/table1_table2_stored_draw_comparison.tsv"
D270_SUMMARY = RUN / "d270_mcmc_summary.tsv"

OUT_TSV = TABLEDIR / "table1_table2_exact_mcmc_summary_comparison.tsv"
RESULT_JSON = RUN / "d270_exact_sampler_table_comparison_result.json"


def rel(path: Path) -> str:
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
    return proc.stdout.strip() or f"UNKNOWN:{proc.stderr.strip()}"


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def f(row: dict[str, str], key: str) -> float:
    return float(row[key])


def r3(value: float) -> float:
    return round(float(value) + 0.0, 3)


def close3(a: float, b: float) -> bool:
    return math.isclose(r3(a), r3(b), rel_tol=0.0, abs_tol=0.0)


def main() -> None:
    d266_rows = read_tsv(D266_TABLE)
    summary_rows = read_tsv(D270_SUMMARY)
    summary = {row[""]: row for row in summary_rows}

    out_rows: list[dict[str, Any]] = []
    mismatch_count = 0
    hpd_mean_outside_count = 0
    missing_count = 0

    for row in d266_rows:
        parameter = row["parameter"]
        srow = summary.get(parameter)
        if srow is None:
            missing_count += 1
            out_rows.append(
                {
                    "source_item": row["source_item"],
                    "parameter": parameter,
                    "status": "MISSING_FROM_EXACT_SUMMARY",
                }
            )
            continue

        exact_mean = f(srow, "mean")
        exact_sd = f(srow, "sd")
        exact_hpd5 = f(srow, "hpd_5")
        exact_hpd95 = f(srow, "hpd_95")
        pub_mean = f(row, "published_posterior_mean")
        pub_sd = f(row, "published_posterior_std")
        pub_p05 = f(row, "published_posterior_p05")
        pub_p95 = f(row, "published_posterior_p95")

        mean_match = close3(exact_mean, pub_mean)
        sd_match = close3(exact_sd, pub_sd)
        p05_match = close3(exact_hpd5, pub_p05)
        p95_match = close3(exact_hpd95, pub_p95)
        all_match = mean_match and sd_match and p05_match and p95_match
        if not all_match:
            mismatch_count += 1

        mean_outside_hpd = exact_mean < exact_hpd5 or exact_mean > exact_hpd95
        if mean_outside_hpd:
            hpd_mean_outside_count += 1

        out_rows.append(
            {
                "source_item": row["source_item"],
                "parameter": parameter,
                "display_symbol": row["display_symbol"],
                "description": row["description"],
                "published_mean": pub_mean,
                "published_std": pub_sd,
                "published_hpd_5": pub_p05,
                "published_hpd_95": pub_p95,
                "exact_mcmc_mean": exact_mean,
                "exact_mcmc_sd": exact_sd,
                "exact_mcmc_hpd_5": exact_hpd5,
                "exact_mcmc_hpd_95": exact_hpd95,
                "exact_mcmc_mode": f(srow, "mode"),
                "exact_mcmc_mc_error": f(srow, "mc_error"),
                "mean_matches_printed_3dp": mean_match,
                "sd_matches_printed_3dp": sd_match,
                "hpd5_matches_printed_3dp": p05_match,
                "hpd95_matches_printed_3dp": p95_match,
                "mean_outside_exact_hpd": mean_outside_hpd,
                "status": "MATCHES_PRINTED_TABLE_3DP" if all_match else "MISMATCHES_PRINTED_TABLE_3DP",
            }
        )

    fields = [
        "source_item",
        "parameter",
        "display_symbol",
        "description",
        "published_mean",
        "published_std",
        "published_hpd_5",
        "published_hpd_95",
        "exact_mcmc_mean",
        "exact_mcmc_sd",
        "exact_mcmc_hpd_5",
        "exact_mcmc_hpd_95",
        "exact_mcmc_mode",
        "exact_mcmc_mc_error",
        "mean_matches_printed_3dp",
        "sd_matches_printed_3dp",
        "hpd5_matches_printed_3dp",
        "hpd95_matches_printed_3dp",
        "mean_outside_exact_hpd",
        "status",
    ]
    write_tsv(OUT_TSV, out_rows, fields)

    result = {
        "git_commit": git_commit(),
        "d266_printed_table_witness": rel(D266_TABLE),
        "d270_exact_summary": rel(D270_SUMMARY),
        "output_tsv": rel(OUT_TSV),
        "rows_compared": len(out_rows),
        "missing_count": missing_count,
        "mismatch_count": mismatch_count,
        "hpd_mean_outside_count": hpd_mean_outside_count,
        "status": "PASS_EXACT_SAMPLER_TABLES_MATCH_PRINTED_3DP"
        if missing_count == 0 and mismatch_count == 0
        else "BLOCKED_EXACT_SAMPLER_TABLE_MISMATCH",
        "interpretation_note": "D270 exact route uses pydsge.mcmc_summary HPD columns, not ordinary posterior quantiles.",
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

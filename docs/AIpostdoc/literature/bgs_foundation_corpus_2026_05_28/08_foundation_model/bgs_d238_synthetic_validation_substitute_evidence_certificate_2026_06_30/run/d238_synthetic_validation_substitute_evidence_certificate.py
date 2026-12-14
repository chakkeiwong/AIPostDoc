#!/usr/bin/env python3
"""Assemble the D238 synthetic-validation certificate from existing artifacts."""

from __future__ import annotations

import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[7]
FM = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
OUT = Path(__file__).resolve().parent


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, object]], fields: list[str]) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in fields})


def as_float(row: dict[str, str], key: str) -> float:
    return float(row[key])


def main() -> None:
    d207 = read_tsv(
        FM
        / "bgs_d207_accepted_amplitude_synthetic_validation_closure_gate_2026_06_29/run/d207_synthetic_validation_closure_matrix.tsv"
    )
    d218 = read_tsv(
        FM
        / "bgs_d218_independent_synthetic_known_truth_cross_implementation_gate_2026_06_29/run/d218_synthetic_known_truth_evidence_matrix.tsv"
    )
    d227_summary = read_tsv(
        FM
        / "bgs_d227_limited_b16_medium_generated_data_posterior_diagnostic_2026_06_30/run/d227_sample_continuation_summary.tsv"
    )
    d228_summary = read_tsv(
        FM
        / "bgs_d228_limited_b16_long_generated_data_posterior_diagnostic_2026_06_30/run/d228_sample_continuation_summary.tsv"
    )
    d231_summary = read_tsv(
        FM
        / "bgs_d231_limited_b16_extended_generated_data_validation_continuation_2026_06_30/run/d231_sample_continuation_summary.tsv"
    )
    d231_validation = read_tsv(
        FM
        / "bgs_d231_limited_b16_extended_generated_data_validation_continuation_2026_06_30/run/d231_validation_status.tsv"
    )
    d232_classifier = read_tsv(
        FM
        / "bgs_d232_synthetic_validation_protocol_repair_or_infeasibility_packet_2026_06_30/run/d232_protocol_failure_classifier.tsv"
    )

    summaries = {"D227": d227_summary, "D228": d228_summary, "D231": d231_summary}
    seed_rows: dict[str, dict[str, object]] = {}
    for rung, rows in summaries.items():
        for row in rows:
            seed = row["seed"]
            seed_rows.setdefault(seed, {"seed": seed, "nobs": row["nobs"], "scale": row["scale"]})
            seed_rows[seed][f"{rung.lower()}_best_minus_truth_target"] = row["best_minus_truth_target"]
            seed_rows[seed][f"{rung.lower()}_acceptance_fraction"] = row["acceptance_fraction"]
            seed_rows[seed][f"{rung.lower()}_chain_shape"] = row["chain_shape"]
            seed_rows[seed][f"{rung.lower()}_all_log_prob_finite"] = row["all_log_prob_finite"]

    monotonic_flags = []
    for seed, row in sorted(seed_rows.items()):
        gaps = [
            float(row["d227_best_minus_truth_target"]),
            float(row["d228_best_minus_truth_target"]),
            float(row["d231_best_minus_truth_target"]),
        ]
        row["target_gap_monotone_worsening"] = gaps[0] < gaps[1] < gaps[2]
        monotonic_flags.append(bool(row["target_gap_monotone_worsening"]))

    validation_rows = d231_validation
    truth_failures = [r for r in validation_rows if r["truth_inside_05_95"] != "True"]
    rhat_failures = [r for r in validation_rows if float(r["rhat"]) > 1.1]
    drift_failures = [r for r in validation_rows if abs(float(r["early_late_median_drift_sd_units"])) > 0.5]
    fail_rows = [r for r in validation_rows if r["validation_status"] != "pass_limited_validation_local_checks"]

    closure_rows = [
        {
            "criterion": "accepted amplitude and scale-consistent truth",
            "status": "pass",
            "evidence": "D207/D218 pass the 0.15-scale DGP, scale-consistent truth, and selected-point cross-software replay rows.",
            "committee_decision": "supports limited-surface code-bridge evidence only",
        },
        {
            "criterion": "single end-to-end pydsge/Dynare generated-data validation pipeline",
            "status": "fail",
            "evidence": "D218 records this row as partial; no single accepted command goes from DGP through pydsge and Dynare recovery/posterior validation outputs.",
            "committee_decision": "cannot close validation blocker",
        },
        {
            "criterion": "generated-data posterior/equivalent validation",
            "status": "fail",
            "evidence": "D207/D218/D223 record posterior or accepted-equivalent known-truth validation as fail.",
            "committee_decision": "cannot claim known-truth validation",
        },
        {
            "criterion": "blind length extension as remedy",
            "status": "reject",
            "evidence": f"{sum(monotonic_flags)}/{len(monotonic_flags)} seeds have monotone worsening best-minus-truth target gaps from D227 to D228 to D231.",
            "committee_decision": "new protocol required; more of the same runtime is not evidence",
        },
        {
            "criterion": "D231 watched truth coverage and local diagnostics",
            "status": "fail",
            "evidence": f"{len(truth_failures)} truth-coverage failures, {len(rhat_failures)} R-hat failures, {len(drift_failures)} drift failures, and {len(fail_rows)} watched rows failing at least one local validation check.",
            "committee_decision": "finite chains do not validate recovery",
        },
    ]

    substitute_rows = [
        {
            "claim_class": "allowed",
            "claim": "limited-B16 has a preserved accepted-amplitude synthetic DGP and selected-point pydsge/Dynare likelihood bridge",
            "basis": "D207/D218 selected-point rows pass; worst residual is about 1.1e-4.",
        },
        {
            "claim_class": "allowed",
            "claim": "finite generated-data posterior mechanics exist for three 0.15-scale samples",
            "basis": "D227/D228/D231 chains are finite with finite log probabilities.",
        },
        {
            "claim_class": "forbidden",
            "claim": "limited-B16 has passed publication-grade synthetic known-truth validation",
            "basis": "D231 truth coverage, R-hat/drift warnings, monotone target-gap worsening, and missing end-to-end pipeline veto the claim.",
        },
        {
            "claim_class": "forbidden",
            "claim": "another blind chain extension is the next primary action",
            "basis": "D232 rejects this because all sample target gaps worsen across the continuation ladder.",
        },
        {
            "claim_class": "next_protocol",
            "claim": "write and run a reviewed generated-data posterior/equivalent validation protocol or formally accept a narrower substitute-evidence standard",
            "basis": "D207/D218/D223 identify this as the missing closure row.",
        },
    ]

    write_tsv(
        OUT / "d238_target_gap_progression.tsv",
        list(seed_rows.values()),
        [
            "seed",
            "nobs",
            "scale",
            "d227_best_minus_truth_target",
            "d228_best_minus_truth_target",
            "d231_best_minus_truth_target",
            "target_gap_monotone_worsening",
            "d227_acceptance_fraction",
            "d228_acceptance_fraction",
            "d231_acceptance_fraction",
            "d227_chain_shape",
            "d228_chain_shape",
            "d231_chain_shape",
            "d227_all_log_prob_finite",
            "d228_all_log_prob_finite",
            "d231_all_log_prob_finite",
        ],
    )
    write_tsv(
        OUT / "d238_validation_closure_matrix.tsv",
        closure_rows,
        ["criterion", "status", "evidence", "committee_decision"],
    )
    write_tsv(
        OUT / "d238_substitute_evidence_claims.tsv",
        substitute_rows,
        ["claim_class", "claim", "basis"],
    )

    result = {
        "verdict": "D238_SUBSTITUTE_EVIDENCE_CERTIFICATE_ACCEPTED_BLOCKER_BOUNDARY",
        "seed_count": len(seed_rows),
        "monotone_worsening_seed_count": sum(monotonic_flags),
        "d231_truth_failures": len(truth_failures),
        "d231_rhat_failures": len(rhat_failures),
        "d231_drift_failures": len(drift_failures),
        "d231_failed_rows": len(fail_rows),
        "closure_matrix": str(OUT / "d238_validation_closure_matrix.tsv"),
        "target_gap_progression": str(OUT / "d238_target_gap_progression.tsv"),
        "substitute_claims": str(OUT / "d238_substitute_evidence_claims.tsv"),
        "source_rows": {
            "d207_rows": len(d207),
            "d218_rows": len(d218),
            "d232_classifier_rows": len(d232_classifier),
        },
    }
    (OUT / "d238_synthetic_validation_substitute_evidence_certificate_result.json").write_text(
        json.dumps(result, indent=2) + "\n"
    )


if __name__ == "__main__":
    main()

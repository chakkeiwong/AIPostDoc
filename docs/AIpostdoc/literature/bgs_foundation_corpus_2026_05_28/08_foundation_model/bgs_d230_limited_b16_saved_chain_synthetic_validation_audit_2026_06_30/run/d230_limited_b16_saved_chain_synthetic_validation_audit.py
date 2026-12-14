#!/usr/bin/env python3
"""D230 saved-chain synthetic validation audit for limited B16."""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import math
import os
import platform
import sys
from pathlib import Path
from typing import Any

import h5py
import numpy as np


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
NODE_DIR = PKG / "node_cards"

D228 = BASE / "bgs_d228_limited_b16_long_generated_data_posterior_diagnostic_2026_06_30"
D228_SCRIPT = D228 / "run/d228_limited_b16_long_generated_data_posterior_diagnostic.py"
D228_RESULT = D228 / "run/d228_long_generated_data_posterior_diagnostic_result.json"
D228_SAMPLE_SUMMARY = D228 / "run/d228_sample_continuation_summary.tsv"
D228_WATCHED = D228 / "run/d228_watched_truth_coverage_diagnostics.tsv"

RESULT_JSON = RUN / "d230_saved_chain_synthetic_validation_audit_result.json"
CHAIN_DIAG_TSV = RUN / "d230_chain_quality_diagnostics.tsv"
WATCHED_STATUS_TSV = RUN / "d230_watched_parameter_validation_status.tsv"
MISSING_ROWS_TSV = RUN / "d230_missing_validation_rows.tsv"
COMMITTEE_PACKET = PKG / "committee_synthetic_validation_saved_chain_audit.md"
PHASE_RESULT = PKG / "d230_phase_result.md"
GAP_LEDGER = PKG / "d230_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d230.md"
NODE_CARD = NODE_DIR / "d230_node_001_saved_chain_synthetic_validation_audit.md"

WATCHED_PARAMS = [
    "phi_pi",
    "sig_i",
    "sig_r",
    "sig_z",
    "sig_cbl",
    "rho_cbl",
    "phi_y",
    "LEV",
    "pac",
    "theta",
    "rootb1",
    "rootb2",
    "rootk1",
    "rootk2",
]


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


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def as_float(value: Any) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return float("nan")


def boolish(value: Any) -> bool:
    return str(value).strip().lower() in {"true", "1", "yes", "y"}


def split_rhat(samples: np.ndarray) -> float:
    """Compute a simple split-chain R-hat over walker halves/time halves."""
    arr = np.asarray(samples, dtype=float)
    if arr.ndim != 2:
        return math.nan
    n_steps, n_walkers = arr.shape
    half_steps = n_steps // 2
    half_walkers = n_walkers // 2
    if half_steps < 8 or half_walkers < 2:
        return math.nan
    blocks = [
        arr[:half_steps, :half_walkers].reshape(-1),
        arr[:half_steps, half_walkers:].reshape(-1),
        arr[half_steps:, :half_walkers].reshape(-1),
        arr[half_steps:, half_walkers:].reshape(-1),
    ]
    lengths = [block.size for block in blocks]
    n = min(lengths)
    if n < 8:
        return math.nan
    blocks = [block[:n] for block in blocks]
    means = np.asarray([np.mean(block) for block in blocks], dtype=float)
    variances = np.asarray([np.var(block, ddof=1) for block in blocks], dtype=float)
    within = float(np.mean(variances))
    between = float(n * np.var(means, ddof=1))
    if within <= 0 or not math.isfinite(within):
        return math.nan
    var_hat = ((n - 1) / n) * within + between / n
    return float(math.sqrt(max(var_hat / within, 0.0)))


def read_backend(path: Path) -> tuple[np.ndarray, np.ndarray]:
    with h5py.File(path, "r") as handle:
        chain = np.asarray(handle["mcmc/chain"], dtype=float)
        log_prob = np.asarray(handle["mcmc/log_prob"], dtype=float)
    return chain, log_prob


def main() -> int:
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D230",
        "objective": "saved-chain synthetic validation audit for limited B16",
        "python_executable": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": [
            "no_new_posterior_sample",
            "no_publication_grade_synthetic_validation",
            "no_final_bgs_truth",
            "no_final_candidate_decision",
            "no_committee_submission_readiness",
            "no_source_yaml_data_model_edit",
        ],
    }
    required = [D228_SCRIPT, D228_RESULT, D228_SAMPLE_SUMMARY, D228_WATCHED]
    missing = [path for path in required if not path.exists()]
    if missing:
        result.update(
            {
                "verdict": "D230_INPUT_EVIDENCE_MISSING_OR_INCONSISTENT",
                "missing": [rel(path) for path in missing],
                "verdict_explanation": "Required D228 saved-chain evidence is missing.",
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return 1

    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    d228 = load_json(D228_RESULT)
    d228_module = load_module(D228_SCRIPT, "d230_d228_helpers")
    d139a = load_module(d228_module.D139A_SCRIPT, "d230_d139a")
    d183 = load_module(d228_module.D183_SCRIPT, "d230_d183")
    d110 = load_module(d228_module.D110_RUNNER, "d230_d110")
    d91 = load_module(d139a.D91_RUNNER, "d230_d91_shims")
    d91.COMPAT_ROWS = []
    d91.install_numba_cache_shim()
    d91.install_compat_shims()
    d91.install_pydsge_symbol_shim()
    from emcwrap.tools import get_prior as get_emc_prior

    sample_rows = read_tsv(D228_SAMPLE_SUMMARY)
    watched_rows = read_tsv(D228_WATCHED)
    chain_diag_rows: list[dict[str, Any]] = []
    watched_status_rows: list[dict[str, Any]] = []
    input_ok = d228.get("verdict") == "D228_LONG_GENERATED_DATA_POSTERIOR_DIAGNOSTIC_PASS_VALIDATION_OPEN"
    max_rhat = math.nan
    max_abs_drift_sd = math.nan
    all_backends_ok = True

    watched_by_seed_param = {
        (int(row["seed"]), row["parameter"]): row
        for row in watched_rows
        if row.get("seed") and row.get("parameter")
    }

    d196_samples = {int(row["seed"]): row for row in read_tsv(d228_module.D196_RECOVERY)}
    for sample in sample_rows:
        seed = int(sample["seed"])
        backend_path = ROOT / sample["backend_path"]
        if not backend_path.exists():
            all_backends_ok = False
            chain_diag_rows.append(
                {
                    "seed": seed,
                    "parameter": "backend",
                    "status": "missing_backend",
                    "rhat": math.nan,
                    "early_late_median_drift": math.nan,
                    "early_late_median_drift_sd_units": math.nan,
                    "truth_inside_05_95": "",
                    "target_best_minus_truth": sample.get("best_minus_truth_target", ""),
                    "validation_implication": "input evidence missing",
                }
            )
            continue
        coord_chain, log_prob = read_backend(backend_path)
        expected_shape = json.loads(sample["chain_shape"]) if sample.get("chain_shape", "").startswith("[") else None
        shape_ok = expected_shape is None or list(coord_chain.shape) == expected_shape
        finite_ok = bool(np.isfinite(log_prob).all())
        all_backends_ok = all_backends_ok and shape_ok and finite_ok
        d196_sample = d196_samples.get(seed)
        if d196_sample is None:
            all_backends_ok = False
            continue
        npz_path = ROOT / d196_sample["npz_path"]
        mod, _loaded, names, _raw_full = d183.setup_model_for_sample(d139a, npz_path)
        _frozen, _log_prior, bptrans, _initv, _bounds = get_emc_prior(mod.prior, verbose=False)
        wrapper = d110.DualSortedRootWrapper(mod=mod, bptrans=bptrans, prior_names=names, prior_specs=mod.prior)
        raw_chain, _series = wrapper.raw_chain_from_coord_chain(coord_chain)
        for name in WATCHED_PARAMS:
            if name not in names:
                continue
            idx = names.index(name)
            vals = raw_chain[:, :, idx]
            flat = vals.reshape(-1)
            early = vals[: vals.shape[0] // 2, :].reshape(-1)
            late = vals[vals.shape[0] // 2 :, :].reshape(-1)
            sd = float(np.nanstd(flat))
            drift = float(np.nanmedian(late) - np.nanmedian(early))
            drift_sd = drift / sd if sd > 0 and math.isfinite(sd) else math.nan
            rhat = split_rhat(vals)
            watched = watched_by_seed_param.get((seed, name), {})
            truth_inside = boolish(watched.get("truth_inside_05_95", ""))
            status_bits = []
            if not shape_ok:
                status_bits.append("shape_mismatch")
            if not finite_ok:
                status_bits.append("nonfinite_log_prob")
            if math.isfinite(rhat) and rhat > 1.1:
                status_bits.append("rhat_gt_1p1")
            if math.isfinite(drift_sd) and abs(drift_sd) > 0.5:
                status_bits.append("early_late_drift_gt_0p5sd")
            if watched and not truth_inside:
                status_bits.append("truth_outside_05_95")
            status = "pass_saved_chain_local_checks" if not status_bits else ";".join(status_bits)
            if math.isfinite(rhat):
                max_rhat = rhat if not math.isfinite(max_rhat) else max(max_rhat, rhat)
            if math.isfinite(drift_sd):
                max_abs_drift_sd = abs(drift_sd) if not math.isfinite(max_abs_drift_sd) else max(max_abs_drift_sd, abs(drift_sd))
            implication = "diagnostic only"
            if status_bits:
                implication = "validation blocker remains open"
            chain_diag_rows.append(
                {
                    "seed": seed,
                    "parameter": name,
                    "status": status,
                    "rhat": rhat,
                    "early_late_median_drift": drift,
                    "early_late_median_drift_sd_units": drift_sd,
                    "truth_inside_05_95": truth_inside if watched else "",
                    "target_best_minus_truth": sample.get("best_minus_truth_target", ""),
                    "validation_implication": implication,
                }
            )
        try:
            if hasattr(mod, "pool"):
                mod.pool.close()
        except Exception:
            pass

    uncovered = [row for row in watched_rows if not boolish(row.get("truth_inside_05_95", ""))]
    target_gaps = [as_float(row.get("best_minus_truth_target", "")) for row in sample_rows]
    worst_target_gap = max([gap for gap in target_gaps if math.isfinite(gap)], default=math.nan)
    rhat_fail_rows = [row for row in chain_diag_rows if "rhat_gt_1p1" in str(row.get("status", ""))]
    drift_fail_rows = [row for row in chain_diag_rows if "early_late_drift_gt_0p5sd" in str(row.get("status", ""))]

    for row in watched_rows:
        seed = int(row["seed"])
        param = row["parameter"]
        related = [diag for diag in chain_diag_rows if diag.get("seed") == seed and diag.get("parameter") == param]
        diag = related[0] if related else {}
        fail_reasons = []
        if not boolish(row.get("truth_inside_05_95", "")):
            fail_reasons.append("truth_outside_05_95")
        if "rhat_gt_1p1" in str(diag.get("status", "")):
            fail_reasons.append("rhat_gt_1p1")
        if "early_late_drift_gt_0p5sd" in str(diag.get("status", "")):
            fail_reasons.append("early_late_drift_gt_0p5sd")
        watched_status_rows.append(
            {
                "seed": seed,
                "parameter": param,
                "truth_inside_05_95": row.get("truth_inside_05_95", ""),
                "median_minus_truth_sd_units": row.get("median_minus_truth_sd_units", ""),
                "rhat": diag.get("rhat", ""),
                "early_late_median_drift_sd_units": diag.get("early_late_median_drift_sd_units", ""),
                "validation_status": "pass_saved_chain_local_checks" if not fail_reasons else "fail_" + "_and_".join(fail_reasons),
            }
        )

    missing_rows = [
        {
            "missing_row": "declared_committee_recovery_criterion",
            "why_needed": "truth coverage, target improvement, and posterior concentration need predeclared pass/fail thresholds",
            "current_status": "absent",
        },
        {
            "missing_row": "multi_chain_convergence_protocol",
            "why_needed": "saved D228 chains are bounded diagnostics; split-chain checks show whether longer continuation is even meaningful",
            "current_status": "incomplete",
        },
        {
            "missing_row": "accepted_amplitude_or_full_amplitude_recovery_scope",
            "why_needed": "current samples are accepted-amplitude 0.15-scale paths, not full-amplitude validation",
            "current_status": "open",
        },
        {
            "missing_row": "cross_software_recovery_not_only_selected_point_replay",
            "why_needed": "Dynare agrees at selected likelihood points, but no full generated-data posterior/recovery pipeline exists in Dynare",
            "current_status": "open",
        },
        {
            "missing_row": "final_candidate_surface_scope",
            "why_needed": "limited B16 is the surface of record, not yet the final BGS candidate",
            "current_status": "open",
        },
    ]

    closes_validation = (
        input_ok
        and all_backends_ok
        and not uncovered
        and not rhat_fail_rows
        and not drift_fail_rows
        and math.isfinite(worst_target_gap)
        and worst_target_gap <= 1.0
    )
    if closes_validation:
        verdict = "D230_SAVED_CHAIN_AUDIT_PASS_LIMITED_VALIDATION_CANDIDATE"
        explanation = (
            "Saved D228 chains pass the declared saved-chain convergence and recovery audit. This would only nominate limited-B16 validation; it would not settle final BGS truth."
        )
        exit_code = 0
    elif input_ok and all_backends_ok:
        verdict = "D230_SAVED_CHAIN_AUDIT_PASS_VALIDATION_BLOCKER_OPEN"
        explanation = (
            "Saved D228 chains are readable and internally usable, but they do not close the independent synthetic-data/known-truth blocker. "
            f"{len(uncovered)} watched truth rows remain outside 5--95 percent intervals, "
            f"{len(rhat_fail_rows)} watched split-chain rows exceed R-hat 1.1, "
            f"{len(drift_fail_rows)} watched rows have early/late median drift above 0.5 within-chain standard deviations, "
            f"and the worst best-minus-truth target gap is about {worst_target_gap:.4g}."
        )
        exit_code = 0
    else:
        verdict = "D230_INPUT_EVIDENCE_MISSING_OR_INCONSISTENT"
        explanation = "D228 inputs or saved chains are missing or inconsistent."
        exit_code = 1

    write_tsv(
        CHAIN_DIAG_TSV,
        chain_diag_rows,
        [
            "seed",
            "parameter",
            "status",
            "rhat",
            "early_late_median_drift",
            "early_late_median_drift_sd_units",
            "truth_inside_05_95",
            "target_best_minus_truth",
            "validation_implication",
        ],
    )
    write_tsv(
        WATCHED_STATUS_TSV,
        watched_status_rows,
        [
            "seed",
            "parameter",
            "truth_inside_05_95",
            "median_minus_truth_sd_units",
            "rhat",
            "early_late_median_drift_sd_units",
            "validation_status",
        ],
    )
    write_tsv(MISSING_ROWS_TSV, missing_rows, ["missing_row", "why_needed", "current_status"])

    COMMITTEE_PACKET.write_text(
        "# Committee Synthetic Validation Saved-Chain Audit\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"{explanation}\n\n"
        "The saved generated-data chains are useful because they show the limited-B16 posterior route is mechanically runnable. They are not enough to claim publication-grade known-truth recovery. A committee-ready validation claim would require a predeclared recovery criterion, convergence protocol, accepted-amplitude or full-amplitude scope, and cross-software recovery evidence rather than selected-point likelihood replay only.\n\n"
        "## Headline Diagnostics\n\n"
        f"- D228 input verdict: `{d228.get('verdict')}`.\n"
        f"- Saved backends readable and finite: `{all_backends_ok}`.\n"
        f"- Watched truth rows outside 5--95 percent intervals: `{len(uncovered)}`.\n"
        f"- Watched split-chain rows with R-hat above 1.1: `{len(rhat_fail_rows)}`.\n"
        f"- Watched rows with early/late median drift above 0.5 within-chain standard deviations: `{len(drift_fail_rows)}`.\n"
        f"- Worst best-minus-truth target gap: `{worst_target_gap}`.\n\n"
        "## Missing Rows For Future Acceptance\n\n"
        + "\n".join(f"- `{row['missing_row']}`: {row['why_needed']}." for row in missing_rows)
        + "\n",
        encoding="utf-8",
    )
    PHASE_RESULT.write_text(
        "# D230 Phase Result: Saved-Chain Synthetic Validation Audit\n\n"
        f"Verdict: `{verdict}`\n\n{explanation}\n\n"
        "D230 runs no new MCMC and makes no publication-grade validation, final BGS truth, or committee-readiness claim.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D230 Gap Ledger Update\n\n"
        "Independent synthetic-data/known-truth validation remains open unless a future reviewed protocol closes the recovery, convergence, amplitude, cross-software, and final-surface rows.\n\n"
        f"D230 verdict: `{verdict}`.\n",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "# Senior PI Readout D230\n\n"
        f"D230 verdict: `{verdict}`.\n\n{explanation}\n\n"
        "Next meaningful node: design or execute a reviewed generated-data validation protocol; do not treat saved-chain feasibility as committee validation.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D230 Node 001: Saved-Chain Synthetic Validation Audit\n\n"
        "Hypothesis: saved D228 chains contain enough evidence to close the limited-B16 independent synthetic-data/known-truth blocker.\n\n"
        f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )

    result.update(
        {
            "verdict": verdict,
            "committee_validation_status": "independent_synthetic_known_truth_validation_still_open"
            if verdict != "D230_SAVED_CHAIN_AUDIT_PASS_LIMITED_VALIDATION_CANDIDATE"
            else "limited_b16_validation_candidate_only",
            "verdict_explanation": explanation,
            "input_ok": input_ok,
            "all_backends_ok": all_backends_ok,
            "sample_count": len(sample_rows),
            "watched_row_count": len(watched_rows),
            "uncovered_watched_row_count": len(uncovered),
            "rhat_fail_row_count": len(rhat_fail_rows),
            "drift_fail_row_count": len(drift_fail_rows),
            "max_watched_split_rhat": max_rhat,
            "max_abs_early_late_median_drift_sd_units": max_abs_drift_sd,
            "worst_best_minus_truth_target": worst_target_gap,
            "artifacts": {
                "chain_quality_diagnostics": rel(CHAIN_DIAG_TSV),
                "watched_parameter_validation_status": rel(WATCHED_STATUS_TSV),
                "missing_validation_rows": rel(MISSING_ROWS_TSV),
                "committee_packet": rel(COMMITTEE_PACKET),
                "phase_result": rel(PHASE_RESULT),
                "gap_ledger": rel(GAP_LEDGER),
                "senior_readout": rel(SENIOR_READOUT),
                "node_card": rel(NODE_CARD),
            },
            "hashes": {
                "d228_script_sha256": sha256(D228_SCRIPT),
                "d228_result_sha256": sha256(D228_RESULT),
                "d228_sample_summary_sha256": sha256(D228_SAMPLE_SUMMARY),
                "d228_watched_sha256": sha256(D228_WATCHED),
            },
        }
    )
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())

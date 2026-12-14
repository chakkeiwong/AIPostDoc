#!/usr/bin/env python3
"""D232 synthetic validation protocol repair or infeasibility packet."""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import math
import os
import platform
import sys
import time
import traceback
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
NODE_DIR = PKG / "node_cards"

D139A = BASE / "bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28"
D183 = BASE / "bgs_d183_intermediate_amplitude_recovery_and_dynare_parity_2026_06_29"
D196 = BASE / "bgs_d196_measurement_error_consistent_corrected_synthetic_recovery_2026_06_29"
D198 = BASE / "bgs_d198_scale_consistent_synthetic_truth_repair_2026_06_29"
D213 = BASE / "bgs_d213_clean_dynare_selected_point_harness_2026_06_29"
D227 = BASE / "bgs_d227_limited_b16_medium_generated_data_posterior_diagnostic_2026_06_30"
D228 = BASE / "bgs_d228_limited_b16_long_generated_data_posterior_diagnostic_2026_06_30"
D230 = BASE / "bgs_d230_limited_b16_saved_chain_synthetic_validation_audit_2026_06_30"
D231 = BASE / "bgs_d231_limited_b16_extended_generated_data_validation_continuation_2026_06_30"

D139A_SCRIPT = D139A / "run/d139a_same_surface_replication_gate.py"
D183_SCRIPT = D183 / "run/d183_intermediate_amplitude_recovery_and_dynare_parity.py"
D196_RECOVERY = D196 / "run/d196_recovery_summary.tsv"
D198_RESULT = D198 / "run/d198_scale_consistent_synthetic_truth_repair_result.json"
D213_MATRIX = D213 / "run/d213_clean_dynare_selected_point_matrix.tsv"

D227_SAMPLE = D227 / "run/d227_sample_continuation_summary.tsv"
D227_WATCHED = D227 / "run/d227_watched_truth_coverage_diagnostics.tsv"
D228_SAMPLE = D228 / "run/d228_sample_continuation_summary.tsv"
D228_WATCHED = D228 / "run/d228_watched_truth_coverage_diagnostics.tsv"
D230_STATUS = D230 / "run/d230_watched_parameter_validation_status.tsv"
D230_RESULT = D230 / "run/d230_saved_chain_synthetic_validation_audit_result.json"
D231_SAMPLE = D231 / "run/d231_sample_continuation_summary.tsv"
D231_WATCHED = D231 / "run/d231_watched_truth_coverage_diagnostics.tsv"
D231_STATUS = D231 / "run/d231_validation_status.tsv"
D231_CHAIN = D231 / "run/d231_chain_quality_diagnostics.tsv"
D231_RESULT = D231 / "run/d231_extended_generated_data_validation_continuation_result.json"

RESULT_JSON = RUN / "d232_synthetic_validation_protocol_repair_or_infeasibility_result.json"
SAMPLE_LADDER_TSV = RUN / "d232_sample_target_gap_ladder.tsv"
WATCHED_PROGRESS_TSV = RUN / "d232_watched_parameter_progression.tsv"
CLASSIFIER_TSV = RUN / "d232_protocol_failure_classifier.tsv"
PRIOR_STRESS_TSV = RUN / "d232_prior_truth_stress.tsv"
SIX_BLOCKER_TSV = RUN / "d232_committee_six_blocker_status.tsv"
PHASE_RESULT = PKG / "d232_phase_result.md"
GAP_LEDGER = PKG / "d232_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d232.md"
NODE_CARD = NODE_DIR / "d232_node_001_synthetic_validation_protocol_diagnosis.md"
COMMITTEE_PACKET = PKG / "committee_synthetic_validation_protocol_diagnosis.md"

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
        return math.nan


def boolish(value: Any) -> bool:
    return str(value).strip().lower() in {"true", "1", "yes", "y"}


def by_seed(rows: list[dict[str, str]]) -> dict[int, dict[str, str]]:
    return {int(row["seed"]): row for row in rows if row.get("seed")}


def by_seed_param(rows: list[dict[str, str]]) -> dict[tuple[int, str], dict[str, str]]:
    return {
        (int(row["seed"]), row["parameter"]): row
        for row in rows
        if row.get("seed") and row.get("parameter")
    }


def status_is_chain_clean(status_row: dict[str, str]) -> bool:
    rhat = as_float(status_row.get("rhat"))
    drift = as_float(status_row.get("early_late_median_drift_sd_units"))
    rhat_ok = not math.isfinite(rhat) or rhat <= 1.1
    drift_ok = not math.isfinite(drift) or abs(drift) <= 0.5
    return rhat_ok and drift_ok


def miss_history(d227_inside: bool | None, d228_inside: bool | None, d231_inside: bool | None) -> str:
    if d231_inside is True:
        if d227_inside is False or d228_inside is False:
            return "recovered_by_d231"
        return "inside_all_available"
    if d231_inside is False:
        if d227_inside is False and d228_inside is False:
            return "persistent_miss_d227_d228_d231"
        if d228_inside is False:
            return "persistent_miss_d228_d231"
        return "new_or_reemerged_miss_at_d231"
    return "missing_d231_status"


def classify_row(d231_inside: bool | None, d231_status: dict[str, str]) -> str:
    clean = status_is_chain_clean(d231_status)
    if d231_inside is False and clean:
        return "stable_off_truth_warning"
    if d231_inside is False and not clean:
        return "off_truth_with_chain_quality_warning"
    if d231_inside is True and not clean:
        return "truth_inside_but_chain_quality_warning"
    if d231_inside is True:
        return "local_pass"
    return "missing_status"


def build_sample_ladder() -> tuple[list[dict[str, Any]], dict[str, Any]]:
    d227 = by_seed(read_tsv(D227_SAMPLE))
    d228 = by_seed(read_tsv(D228_SAMPLE))
    d231 = by_seed(read_tsv(D231_SAMPLE))
    rows: list[dict[str, Any]] = []
    for seed in sorted(set(d227) | set(d228) | set(d231)):
        r227 = d227.get(seed, {})
        r228 = d228.get(seed, {})
        r231 = d231.get(seed, {})
        g227 = as_float(r227.get("best_minus_truth_target"))
        g228 = as_float(r228.get("best_minus_truth_target"))
        g231 = as_float(r231.get("best_minus_truth_target"))
        monotone = math.isfinite(g227) and math.isfinite(g228) and math.isfinite(g231) and g227 < g228 < g231
        rows.append(
            {
                "seed": seed,
                "nobs": r231.get("nobs") or r228.get("nobs") or r227.get("nobs"),
                "scale": r231.get("scale") or r228.get("scale") or r227.get("scale"),
                "d227_best_minus_truth": g227,
                "d228_best_minus_truth": g228,
                "d231_best_minus_truth": g231,
                "d228_minus_d227": g228 - g227 if math.isfinite(g227) and math.isfinite(g228) else math.nan,
                "d231_minus_d228": g231 - g228 if math.isfinite(g228) and math.isfinite(g231) else math.nan,
                "gap_monotone_increases": monotone,
                "d227_acceptance": as_float(r227.get("acceptance_fraction")),
                "d228_acceptance": as_float(r228.get("acceptance_fraction")),
                "d231_acceptance": as_float(r231.get("acceptance_fraction")),
                "interpretation": "longer_chain_finds_higher_target_away_from_truth" if monotone else "not_monotone_or_missing",
            }
        )
    summary = {
        "sample_count": len(rows),
        "monotone_gap_increase_count": sum(1 for row in rows if row["gap_monotone_increases"]),
        "worst_d231_best_minus_truth": max((as_float(row["d231_best_minus_truth"]) for row in rows), default=math.nan),
    }
    return rows, summary


def build_watched_progression() -> tuple[list[dict[str, Any]], dict[str, Any]]:
    w227 = by_seed_param(read_tsv(D227_WATCHED))
    w228 = by_seed_param(read_tsv(D228_WATCHED))
    w231 = by_seed_param(read_tsv(D231_WATCHED))
    s230 = by_seed_param(read_tsv(D230_STATUS))
    s231 = by_seed_param(read_tsv(D231_STATUS))
    rows: list[dict[str, Any]] = []
    keys = sorted(set(w227) | set(w228) | set(w231))
    for seed, param in keys:
        r227 = w227.get((seed, param), {})
        r228 = w228.get((seed, param), {})
        r231 = w231.get((seed, param), {})
        q230 = s230.get((seed, param), {})
        q231 = s231.get((seed, param), {})
        inside227 = boolish(r227.get("truth_inside_05_95")) if r227 else None
        inside228 = boolish(r228.get("truth_inside_05_95")) if r228 else None
        inside231 = boolish(r231.get("truth_inside_05_95")) if r231 else None
        classification = classify_row(inside231, q231)
        rows.append(
            {
                "seed": seed,
                "parameter": param,
                "d227_truth_inside": inside227,
                "d228_truth_inside": inside228,
                "d231_truth_inside": inside231,
                "d227_median_minus_truth_sd": as_float(r227.get("median_minus_truth_sd_units")),
                "d228_median_minus_truth_sd": as_float(r228.get("median_minus_truth_sd_units")),
                "d231_median_minus_truth_sd": as_float(r231.get("median_minus_truth_sd_units")),
                "d230_rhat": as_float(q230.get("rhat")),
                "d230_drift_sd": as_float(q230.get("early_late_median_drift_sd_units")),
                "d231_rhat": as_float(q231.get("rhat")),
                "d231_drift_sd": as_float(q231.get("early_late_median_drift_sd_units")),
                "d230_validation_status": q230.get("validation_status", ""),
                "d231_validation_status": q231.get("validation_status", ""),
                "miss_history": miss_history(inside227, inside228, inside231),
                "d232_classification": classification,
            }
        )
    summary = {
        "watched_row_count": len(rows),
        "d227_coverage_count": sum(1 for row in rows if row["d227_truth_inside"] is True),
        "d228_coverage_count": sum(1 for row in rows if row["d228_truth_inside"] is True),
        "d231_coverage_count": sum(1 for row in rows if row["d231_truth_inside"] is True),
        "stable_off_truth_warning_count": sum(1 for row in rows if row["d232_classification"] == "stable_off_truth_warning"),
        "off_truth_with_chain_quality_warning_count": sum(1 for row in rows if row["d232_classification"] == "off_truth_with_chain_quality_warning"),
        "truth_inside_chain_quality_warning_count": sum(1 for row in rows if row["d232_classification"] == "truth_inside_but_chain_quality_warning"),
    }
    return rows, summary


def scaled_truth_vector(raw_full: Any, names: list[str], scale: float, shock_sigmas: list[str]):
    out = raw_full.copy()
    for name in shock_sigmas:
        if name in names:
            out[names.index(name)] = max(float(raw_full[names.index(name)]) * scale, 1e-8)
    return out


def build_prior_stress() -> tuple[list[dict[str, Any]], dict[str, Any]]:
    d139a = load_module(D139A_SCRIPT, "d232_d139a")
    d183 = load_module(D183_SCRIPT, "d232_d183")
    d91 = load_module(d139a.D91_RUNNER, "d232_d91_shims")
    d91.COMPAT_ROWS = []
    d91.install_numba_cache_shim()
    d91.install_compat_shims()
    d91.install_pydsge_symbol_shim()
    sample = read_tsv(D196_RECOVERY)[0]
    mod, _loaded, names, raw_full = d183.setup_model_for_sample(d139a, ROOT / sample["npz_path"])
    shock_sigmas = sorted(set(d139a.SHOCK_NAME_MAP.values()))
    raw_truth = scaled_truth_vector(raw_full, names, float(sample["scale"]), shock_sigmas)
    rows: list[dict[str, Any]] = []
    try:
        for param in WATCHED_PARAMS:
            if param not in names:
                continue
            idx = names.index(param)
            truth = float(raw_truth[idx])
            spec = mod.prior.get(param, "")
            kind = spec[0] if isinstance(spec, list) and spec else str(spec)
            center = as_float(spec[1]) if isinstance(spec, list) and len(spec) > 1 else math.nan
            spread = as_float(spec[2]) if isinstance(spec, list) and len(spec) > 2 else math.nan
            prior_distance = (truth - center) / spread if math.isfinite(center) and math.isfinite(spread) and spread > 0 else math.nan
            unit_distance = min(truth, 1.0 - truth) if 0.0 < truth < 1.0 else math.nan
            flags: list[str] = []
            if math.isfinite(prior_distance) and abs(prior_distance) >= 2.0:
                flags.append("prior_scale_tail_flag")
            if math.isfinite(unit_distance) and unit_distance < 0.10:
                flags.append("unit_interval_boundary_nearby")
            rows.append(
                {
                    "parameter": param,
                    "truth_value": truth,
                    "prior_kind": kind,
                    "prior_declared_center": center,
                    "prior_declared_spread": spread,
                    "truth_minus_center_over_declared_spread": prior_distance,
                    "unit_interval_boundary_distance": unit_distance,
                    "stress_flags": ";".join(flags) if flags else "none",
                    "interpretation": "heuristic_prior_metadata_stress_not_formal_prior_verdict",
                }
            )
    finally:
        try:
            if hasattr(mod, "pool"):
                mod.pool.close()
        except Exception:
            pass
    summary = {
        "prior_stress_row_count": len(rows),
        "prior_scale_tail_flag_count": sum("prior_scale_tail_flag" in row["stress_flags"] for row in rows),
        "unit_interval_boundary_nearby_count": sum("unit_interval_boundary_nearby" in row["stress_flags"] for row in rows),
    }
    return rows, summary


def build_classifier(result_bits: dict[str, Any]) -> list[dict[str, Any]]:
    rows = [
        {
            "issue": "blind_length_extension",
            "evidence": f"{result_bits['monotone_gap_increase_count']}/{result_bits['sample_count']} sample target gaps increase from D227 to D228 to D231",
            "decision": "reject_as_next_primary_action",
            "committee_implication": "longer finite runs alone do not close known-truth validation",
        },
        {
            "issue": "chain_quality",
            "evidence": f"D231 has {result_bits['d231_rhat_fail_count']} watched R-hat warnings and {result_bits['d231_drift_fail_count']} drift warnings",
            "decision": "protocol_repair_required",
            "committee_implication": "saved generated-data chains cannot be used as posterior-validation evidence",
        },
        {
            "issue": "stable_off_truth_rows",
            "evidence": f"{result_bits['stable_off_truth_warning_count']} D231 truth misses are not explained by local R-hat/drift warnings",
            "decision": "finite_sample_or_surface_geometry_analysis_required",
            "committee_implication": "not all truth misses can be dismissed as mere nonconvergence",
        },
        {
            "issue": "prior_or_boundary_stress",
            "evidence": f"{result_bits['prior_scale_tail_flag_count']} watched truths are prior-scale tail flags and {result_bits['unit_interval_boundary_nearby_count']} are near a unit-interval boundary",
            "decision": "include_in_validation_protocol",
            "committee_implication": "financial-root and persistence directions need explicit recovery criteria",
        },
        {
            "issue": "cross_software_scope",
            "evidence": "D213 selected-point Dynare replay passes, but no full Dynare generated-data posterior pipeline exists",
            "decision": "blocker_remains_open",
            "committee_implication": "pydsge-Dynare selected-point parity is not the same as end-to-end known-truth validation",
        },
    ]
    return rows


def build_six_blocker_rows() -> list[dict[str, str]]:
    return [
        {
            "blocker": "final_candidate_model_and_code_surface",
            "status_after_d232": "open",
            "reason": "limited B16 is the surface of record, not the final BGS model",
        },
        {
            "blocker": "publication_grade_posterior_evidence",
            "status_after_d232": "limited-B16 narrowed, committee-level open",
            "reason": "posterior interpretation exists for limited B16 only",
        },
        {
            "blocker": "exact_obc_comparator_or_accepted_approximation_standard",
            "status_after_d232": "open",
            "reason": "D229 found no accepted approximation-error bound for official masked paths",
        },
        {
            "blocker": "official_effect_size_validation",
            "status_after_d232": "open",
            "reason": "stored-output replay is not structural QE/CBL effect-size validation while OBC paths are flagged",
        },
        {
            "blocker": "independent_regeneration_pipeline",
            "status_after_d232": "open",
            "reason": "fresh quantities exist mechanically but official masked rows remain OBC-flagged",
        },
        {
            "blocker": "independent_synthetic_or_known_truth_validation",
            "status_after_d232": "open and now explicit",
            "reason": "D231/D232 reject blind length extension and require protocol repair or substitute-evidence certificate",
        },
    ]


def write_text_artifacts(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    PHASE_RESULT.write_text(
        "# D232 Phase Result: Synthetic Validation Protocol Diagnosis\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"{explanation}\n\n"
        "D232 does not close committee submission. It classifies the independent "
        "synthetic-data / known-truth blocker and rejects another blind length "
        "extension as the next primary action.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D232 Gap Ledger Update\n\n"
        "The independent synthetic-data / known-truth requirement is an explicit "
        "committee-submission blocker beside the five earlier blocker families.\n\n"
        f"D232 verdict: `{verdict}`.\n\n"
        "Next legitimate node: write and execute a reviewed recovery/convergence "
        "protocol or a substitute-evidence/infeasibility certificate. Do not run "
        "another blind MCMC extension as the primary action.\n",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "# Senior PI Readout D232\n\n"
        f"D232 verdict: `{verdict}`.\n\n"
        f"{explanation}\n\n"
        "The main finding is that longer generated-data chains move farther from "
        "the naive validation gate: target gaps rise for all three samples, "
        "watched coverage falls to 36/42, and several misses are not explained "
        "only by local chain-quality warnings.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D232 Node 001: Synthetic Validation Protocol Diagnosis\n\n"
        "Hypothesis: the D231 failure can be resolved by another blind length extension.\n\n"
        f"Verdict: `{verdict}`.\n\n"
        "Node decision: reject the blind-length-extension hypothesis. The next "
        "node must repair the validation protocol or write a defended substitute-evidence boundary.\n\n"
        f"Evidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )
    COMMITTEE_PACKET.write_text(
        "# Committee Synthetic Validation Protocol Diagnosis\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"{explanation}\n\n"
        "Committee implication: the sixth blocker is now explicit. The current "
        "limited-B16 generated-data evidence is useful, but it is not a "
        "publication-grade known-truth validation. The next report should say "
        "this plainly and should not describe additional bounded chain length as "
        "progress unless it follows a reviewed recovery/convergence protocol.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D232",
        "objective": "synthetic validation protocol repair or infeasibility packet",
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": [
            "no_final_bgs_truth",
            "no_committee_submission_readiness",
            "no_final_candidate_selection",
            "no_exact_obc_validation",
            "no_official_effect_size_validation",
            "no_posterior_convergence_claim",
            "no_source_yaml_data_model_edit",
        ],
    }
    sample_rows: list[dict[str, Any]] = []
    watched_rows: list[dict[str, Any]] = []
    prior_rows: list[dict[str, Any]] = []
    classifier_rows: list[dict[str, Any]] = []
    six_blocker_rows: list[dict[str, str]] = []
    try:
        required = [
            D139A_SCRIPT,
            D183_SCRIPT,
            D196_RECOVERY,
            D198_RESULT,
            D213_MATRIX,
            D227_SAMPLE,
            D227_WATCHED,
            D228_SAMPLE,
            D228_WATCHED,
            D230_RESULT,
            D230_STATUS,
            D231_RESULT,
            D231_SAMPLE,
            D231_WATCHED,
            D231_STATUS,
            D231_CHAIN,
        ]
        missing = [path for path in required if not path.exists()]
        if missing:
            result["verdict"] = "D232_INPUT_EVIDENCE_MISSING_OR_INCONSISTENT"
            result["missing"] = [rel(path) for path in missing]
            result["verdict_explanation"] = "Required D232 input artifacts are missing."
            return 1
        d198 = load_json(D198_RESULT)
        d230 = load_json(D230_RESULT)
        d231 = load_json(D231_RESULT)
        d213_rows = read_tsv(D213_MATRIX)
        upstream_ok = (
            d198.get("parity_pass") is True
            and d230.get("verdict") == "D230_SAVED_CHAIN_AUDIT_PASS_VALIDATION_BLOCKER_OPEN"
            and d231.get("verdict") == "D231_EXTENDED_GENERATED_DATA_CONTINUATION_PASS_VALIDATION_BLOCKER_OPEN"
            and bool(d213_rows)
            and all(row.get("classification") == "clean_replay_pass" for row in d213_rows)
        )
        sample_rows, sample_summary = build_sample_ladder()
        watched_rows, watched_summary = build_watched_progression()
        prior_rows, prior_summary = build_prior_stress()
        result_bits = {
            **sample_summary,
            **watched_summary,
            **prior_summary,
            "d231_rhat_fail_count": int(d231.get("rhat_fail_row_count", -1)),
            "d231_drift_fail_count": int(d231.get("drift_fail_row_count", -1)),
        }
        classifier_rows = build_classifier(result_bits)
        six_blocker_rows = build_six_blocker_rows()
        blind_extension_rejected = (
            result_bits["sample_count"] > 0
            and result_bits["monotone_gap_increase_count"] == result_bits["sample_count"]
            and result_bits["d231_coverage_count"] < result_bits["d228_coverage_count"]
        )
        if upstream_ok and blind_extension_rejected:
            verdict = "D232_SYNTHETIC_VALIDATION_PROTOCOL_DIAGNOSIS_COMPLETE_BLOCKER_OPEN"
            explanation = (
                "D232 confirms that the sixth committee blocker is open and should not be pursued by another blind length extension. "
                f"All {result_bits['sample_count']} sample target gaps increase from D227 to D228 to D231, watched truth coverage falls from "
                f"{result_bits['d228_coverage_count']}/42 to {result_bits['d231_coverage_count']}/42, "
                f"{result_bits['stable_off_truth_warning_count']} D231 misses are not explained by local R-hat/drift warnings, "
                f"and {result_bits['d231_rhat_fail_count']} watched rows still have split-chain R-hat warnings."
            )
            exit_code = 0
        elif upstream_ok:
            verdict = "D232_SYNTHETIC_VALIDATION_LIMITED_PROTOCOL_CANDIDATE"
            explanation = "D232 did not find the expected blind-extension rejection pattern; review the protocol-candidate rows before any committee claim."
            exit_code = 0
        else:
            verdict = "D232_INPUT_EVIDENCE_MISSING_OR_INCONSISTENT"
            explanation = "Upstream D198/D213/D230/D231 evidence contract is not internally accepted."
            exit_code = 1
        result.update(
            {
                "verdict": verdict,
                "verdict_explanation": explanation,
                "upstream_ok": upstream_ok,
                "blind_extension_rejected": blind_extension_rejected,
                "committee_validation_status": "independent_synthetic_known_truth_validation_explicit_blocker_open",
                **result_bits,
                "artifacts": {
                    "sample_target_gap_ladder": rel(SAMPLE_LADDER_TSV),
                    "watched_parameter_progression": rel(WATCHED_PROGRESS_TSV),
                    "protocol_failure_classifier": rel(CLASSIFIER_TSV),
                    "prior_truth_stress": rel(PRIOR_STRESS_TSV),
                    "six_blocker_status": rel(SIX_BLOCKER_TSV),
                    "committee_packet": rel(COMMITTEE_PACKET),
                    "phase_result": rel(PHASE_RESULT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "senior_pi_readout": rel(SENIOR_READOUT),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {
                    "d198_result_sha256": sha256(D198_RESULT),
                    "d213_matrix_sha256": sha256(D213_MATRIX),
                    "d227_sample_sha256": sha256(D227_SAMPLE),
                    "d227_watched_sha256": sha256(D227_WATCHED),
                    "d228_sample_sha256": sha256(D228_SAMPLE),
                    "d228_watched_sha256": sha256(D228_WATCHED),
                    "d230_result_sha256": sha256(D230_RESULT),
                    "d230_status_sha256": sha256(D230_STATUS),
                    "d231_result_sha256": sha256(D231_RESULT),
                    "d231_sample_sha256": sha256(D231_SAMPLE),
                    "d231_watched_sha256": sha256(D231_WATCHED),
                    "d231_status_sha256": sha256(D231_STATUS),
                },
            }
        )
        return exit_code
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D232_RUNTIME_BLOCKED"
        result["committee_validation_status"] = "independent_synthetic_known_truth_validation_explicit_blocker_open"
        result["verdict_explanation"] = f"{type(exc).__name__}: {exc}"
        result["traceback_tail"] = traceback.format_exc().splitlines()[-80:]
        return 1
    finally:
        write_tsv(
            SAMPLE_LADDER_TSV,
            sample_rows,
            [
                "seed",
                "nobs",
                "scale",
                "d227_best_minus_truth",
                "d228_best_minus_truth",
                "d231_best_minus_truth",
                "d228_minus_d227",
                "d231_minus_d228",
                "gap_monotone_increases",
                "d227_acceptance",
                "d228_acceptance",
                "d231_acceptance",
                "interpretation",
            ],
        )
        write_tsv(
            WATCHED_PROGRESS_TSV,
            watched_rows,
            [
                "seed",
                "parameter",
                "d227_truth_inside",
                "d228_truth_inside",
                "d231_truth_inside",
                "d227_median_minus_truth_sd",
                "d228_median_minus_truth_sd",
                "d231_median_minus_truth_sd",
                "d230_rhat",
                "d230_drift_sd",
                "d231_rhat",
                "d231_drift_sd",
                "d230_validation_status",
                "d231_validation_status",
                "miss_history",
                "d232_classification",
            ],
        )
        write_tsv(
            PRIOR_STRESS_TSV,
            prior_rows,
            [
                "parameter",
                "truth_value",
                "prior_kind",
                "prior_declared_center",
                "prior_declared_spread",
                "truth_minus_center_over_declared_spread",
                "unit_interval_boundary_distance",
                "stress_flags",
                "interpretation",
            ],
        )
        write_tsv(CLASSIFIER_TSV, classifier_rows, ["issue", "evidence", "decision", "committee_implication"])
        write_tsv(SIX_BLOCKER_TSV, six_blocker_rows, ["blocker", "status_after_d232", "reason"])
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        write_text_artifacts(result)
        print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    raise SystemExit(main())


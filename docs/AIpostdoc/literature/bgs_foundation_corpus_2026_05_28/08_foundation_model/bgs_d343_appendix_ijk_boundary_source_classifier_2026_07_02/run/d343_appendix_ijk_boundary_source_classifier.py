#!/usr/bin/env python3
"""D343 classifier for D341 Appendix I/J/K remaining improvement directions.

This script does not optimize, sample, or construct covariance matrices. It
classifies the remaining D341 local cloud directions by prior-bound proximity,
parameter family, duplicated-root structure, and local YAML/source-prior rows.
"""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import math
import os
import platform
import re
import subprocess
import sys
import time
import traceback
from pathlib import Path
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
NODE_DIR = PKG / "node_cards"

os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))

PLAN = ROOT / "docs/plans/bgs_d343_appendix_ijk_boundary_source_classifier_plan_2026_07_02.md"
D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"
D341_RESULT = BASE / "bgs_d341_appendix_i_j_k_honest_budget_mode_continuation_2026_07_02/run/d341_appendix_i_j_k_honest_budget_mode_continuation_result.json"
D341_FINAL_CLOUD = BASE / "bgs_d341_appendix_i_j_k_honest_budget_mode_continuation_2026_07_02/run/d341_final_cloud_table.tsv"

RESULT_JSON = RUN / "d343_appendix_ijk_boundary_source_classifier_result.json"
TOP_TSV = RUN / "d343_top_direction_classification.tsv"
SEED_TSV = RUN / "d343_seed_boundary_source_summary.tsv"
ROUTE_TSV = RUN / "d343_route_matrix.tsv"
MANIFEST_TSV = RUN / "d343_artifact_manifest.tsv"
PHASE_RESULT = PKG / "d343_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d343.md"
NODE_CARD = NODE_DIR / "d343_node_001_boundary_source_classifier.md"

TOP_N_PER_SEED = 20
BOUNDARY_FRAC = 0.10
LPROB_RESIDUAL_TOL = 1e-5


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


def json_default(obj: Any) -> Any:
    if isinstance(obj, np.integer):
        return int(obj)
    if isinstance(obj, np.floating):
        return float(obj)
    if isinstance(obj, np.bool_):
        return bool(obj)
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    return str(obj)


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def git_commit() -> str:
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=str(ROOT),
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    return proc.stdout.strip() or "UNKNOWN"


def safe_float(value: Any) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return math.nan


def find_seed(seed_name: str) -> dict[str, Any]:
    for seed in D309.SEEDS:
        if seed["seed"] == seed_name:
            return seed
    raise KeyError(f"seed not found in D309.SEEDS: {seed_name}")


def parse_prior_rows(yaml_path: Path) -> dict[str, dict[str, Any]]:
    text = yaml_path.read_text(encoding="utf-8")
    in_estimation = False
    rows: dict[str, dict[str, Any]] = {}
    for lineno, line in enumerate(text.splitlines(), start=1):
        if re.match(r"^estimation:\s*$", line):
            in_estimation = True
            continue
        if in_estimation and re.match(r"^[A-Za-z_][A-Za-z0-9_]*:\s*$", line):
            # Defensive only; current YAML keeps rows indented.
            in_estimation = False
        if not in_estimation:
            continue
        match = re.match(r"^\s+([A-Za-z_][A-Za-z0-9_]*)\s*:\s*\[([^\]]+)\]", line)
        if not match:
            continue
        name = match.group(1)
        payload = [part.strip() for part in match.group(2).split(",")]
        rows[name] = {
            "prior_line": lineno,
            "prior_payload": "[" + ", ".join(payload) + "]",
            "prior_family": payload[0] if payload else "",
            "prior_mean": safe_float(payload[1]) if len(payload) > 1 else math.nan,
            "prior_scale": safe_float(payload[2]) if len(payload) > 2 else math.nan,
            "prior_row": line.strip(),
        }
    return rows


def load_candidate(path: Path) -> tuple[list[str], np.ndarray, dict[str, Any]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    return [str(x) for x in payload["parameter_names"]], np.asarray(payload["candidate_vector"], dtype=float), dict(payload.get("summary", {}))


def family(name: str) -> str:
    if name in {"rootb1", "rootb2", "rootk1", "rootk2"}:
        return "duplicated_qe_ar_roots"
    if name.startswith("sig_qe"):
        return "qe_shock_scale"
    if name in {"rho_i", "rho_w", "rho_u", "rho_p", "rho_z", "rho_g", "rho_cbl", "rho_lk", "rho"}:
        return "persistence"
    if name in {"sig_l", "sig_c", "sig_i", "sig_w", "sig_u", "sig_z", "sig_g", "sig_cbl", "sig_p", "sig_r", "sig_lk"}:
        return "shock_or_preference_scale"
    if name in {"zeta_w", "zeta_p", "i_w", "i_p"}:
        return "nominal_rigidity_indexation"
    if name in {"mu_w", "mu_p"}:
        return "markup_ma"
    if name in {"phiss", "h", "psi", "alpha", "Phi_p"}:
        return "real_side_structural"
    if name in {"LEV", "lamb_cbl", "pac", "mean_l", "mean_spread", "mean_term_spread"}:
        return "financial_or_measurement_level"
    if name.startswith("phi_"):
        return "policy_rule"
    return "other"


def root_group(name: str) -> str:
    if name in {"rootb1", "rootb2"}:
        return "bond_qe_root_pair"
    if name in {"rootk1", "rootk2"}:
        return "capital_qe_root_pair"
    return ""


def bound_metrics(value: float, lower: float, upper: float, direction: str) -> dict[str, Any]:
    has_bounds = math.isfinite(lower) and math.isfinite(upper) and upper > lower
    if not has_bounds:
        return {
            "has_finite_bounds": False,
            "lower_bound": lower,
            "upper_bound": upper,
            "support_width": math.nan,
            "distance_to_lower": math.nan,
            "distance_to_upper": math.nan,
            "distance_to_nearest_bound": math.nan,
            "nearest_bound": "",
            "nearest_bound_fraction": math.nan,
            "direction_points_toward_nearest_bound": False,
            "boundary_pressure": False,
        }
    width = upper - lower
    dist_lower = value - lower
    dist_upper = upper - value
    if dist_lower <= dist_upper:
        nearest = "lower"
        nearest_dist = dist_lower
    else:
        nearest = "upper"
        nearest_dist = dist_upper
    frac = nearest_dist / width if width > 0 else math.nan
    toward = (nearest == "lower" and direction == "minus") or (nearest == "upper" and direction == "plus")
    return {
        "has_finite_bounds": True,
        "lower_bound": lower,
        "upper_bound": upper,
        "support_width": width,
        "distance_to_lower": dist_lower,
        "distance_to_upper": dist_upper,
        "distance_to_nearest_bound": nearest_dist,
        "nearest_bound": nearest,
        "nearest_bound_fraction": frac,
        "direction_points_toward_nearest_bound": toward,
        "boundary_pressure": bool(math.isfinite(frac) and frac <= BOUNDARY_FRAC and toward),
    }


def classify_row(name: str, direction: str, metrics: dict[str, Any], prior_row: dict[str, Any] | None) -> tuple[str, str]:
    fam = family(name)
    if metrics["boundary_pressure"]:
        return "boundary_pressure", "candidate is within 10 percent of finite prior support and the improving direction points toward the nearest bound"
    if fam == "duplicated_qe_ar_roots":
        return "duplicated_root_degeneracy", "remaining gain is in paired QE autoregressive-root parameterization"
    if prior_row is None:
        return "source_prior_row_missing", "parameter is active in pydsge prior names/cloud but no local YAML estimation row was parsed"
    if fam in {"financial_or_measurement_level", "qe_shock_scale"}:
        return "source_model_sensitive", "remaining gain is in a financial/QE/measurement parameter with known BGS reconstruction sensitivity"
    if fam in {"persistence", "nominal_rigidity_indexation", "markup_ma"}:
        return "macro_persistence_or_nominal_shape", "ordinary DSGE persistence/nominal-shape direction remains locally improvable"
    return "ordinary_interior_search", "finite interior local direction remains improvable"


def classify_seed(seed_summary: dict[str, Any], cloud_rows: list[dict[str, str]]) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    seed_name = seed_summary["seed"]
    seed = find_seed(seed_name)
    mod, _loaded = D309.setup_model(seed)
    prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
    names, vector, candidate_summary = load_candidate(ROOT / seed_summary["candidate_json"])
    if prior_names != names:
        raise RuntimeError(f"prior-name mismatch for {seed_name}")
    comp = D309.evaluate_components(mod, vector)
    recorded = safe_float(seed_summary.get("final_lprob"))
    residual = abs(float(comp["lprob"] - recorded)) if comp["all_finite"] and math.isfinite(recorded) else math.nan
    if not comp["all_finite"] or not (math.isfinite(residual) and residual <= LPROB_RESIDUAL_TOL):
        raise RuntimeError(f"candidate recomputation failed for {seed_name}: finite={comp['all_finite']} residual={residual}")
    bounds = D309.bounds_for(mod, len(names))
    prior_rows = parse_prior_rows(seed["yaml"])
    top = [row for row in cloud_rows if row.get("all_finite") == "True" and safe_float(row.get("gain_vs_center")) > 0]
    top.sort(key=lambda row: safe_float(row.get("gain_vs_center")), reverse=True)
    out_rows: list[dict[str, Any]] = []
    class_counts: dict[str, int] = {}
    family_counts: dict[str, int] = {}
    boundary_count = 0
    root_pair_count = 0
    missing_prior_count = 0
    for rank, row in enumerate(top[:TOP_N_PER_SEED], start=1):
        idx = int(row["parameter_index"])
        name = row["parameter"]
        direction = row["direction"]
        lower, upper = bounds[idx]
        value = safe_float(row.get("center_value"))
        metrics = bound_metrics(value, lower, upper, direction)
        prior = prior_rows.get(name)
        classifier, reason = classify_row(name, direction, metrics, prior)
        fam = family(name)
        class_counts[classifier] = class_counts.get(classifier, 0) + 1
        family_counts[fam] = family_counts.get(fam, 0) + 1
        boundary_count += int(bool(metrics["boundary_pressure"]))
        root_pair_count += int(fam == "duplicated_qe_ar_roots")
        missing_prior_count += int(prior is None)
        out_rows.append(
            {
                "seed": seed_name,
                "appendix": seed_summary.get("appendix", ""),
                "rank": rank,
                "parameter_index": idx,
                "parameter": name,
                "direction": direction,
                "gain_vs_center": safe_float(row.get("gain_vs_center")),
                "center_value": value,
                "trial_value": safe_float(row.get("trial_value")),
                "proposal_scale": safe_float(row.get("proposal_scale")),
                "family": fam,
                "root_group": root_group(name),
                "classification": classifier,
                "classification_reason": reason,
                **metrics,
                "prior_family": prior.get("prior_family", "") if prior else "",
                "prior_mean": prior.get("prior_mean", math.nan) if prior else math.nan,
                "prior_scale": prior.get("prior_scale", math.nan) if prior else math.nan,
                "prior_line": prior.get("prior_line", "") if prior else "",
                "prior_row": prior.get("prior_row", "") if prior else "",
                "yaml": rel(seed["yaml"]),
            }
        )
    if root_pair_count >= 4:
        seed_class = "duplicated_root_dominated_mixed"
    elif boundary_count >= max(3, len(out_rows) // 3):
        seed_class = "boundary_pressure_dominated"
    elif missing_prior_count:
        seed_class = "source_prior_row_missing_mixed"
    elif class_counts.get("source_model_sensitive", 0) >= 3:
        seed_class = "source_model_sensitive_mixed"
    else:
        seed_class = "ordinary_interior_search_mixed"
    summary = {
        "seed": seed_name,
        "appendix": seed_summary.get("appendix", ""),
        "seed_classification": seed_class,
        "top_direction_count": len(out_rows),
        "candidate_lprob": comp["lprob"],
        "recorded_lprob": recorded,
        "lprob_residual_abs": residual,
        "final_improving_cloud_rate": seed_summary.get("final_improving_cloud_rate"),
        "final_best_cloud_gain": seed_summary.get("final_best_cloud_gain"),
        "boundary_pressure_count": boundary_count,
        "duplicated_root_count": root_pair_count,
        "missing_prior_row_count": missing_prior_count,
        "classification_counts": ";".join(f"{k}:{v}" for k, v in sorted(class_counts.items())),
        "family_counts": ";".join(f"{k}:{v}" for k, v in sorted(family_counts.items())),
        "top_parameters": ";".join(f"{row['parameter']}:{row['direction']}:{row['gain_vs_center']:.6g}:{row['classification']}" for row in out_rows[:12]),
        "yaml": rel(seed["yaml"]),
    }
    return summary, out_rows


def build_route_rows(summaries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for row in summaries:
        seed_class = row["seed_classification"]
        if seed_class == "duplicated_root_dominated_mixed":
            next_action = "inspect QE root parameterization and source/code transformation before further mode search"
            effect = "remaining D341 gains are not generic; they are concentrated in duplicated QE root pairs plus mixed macro directions"
        elif seed_class == "boundary_pressure_dominated":
            next_action = "treat as boundary-mode/prior-support issue before posterior work"
            effect = "remaining D341 gains point toward prior support boundaries"
        elif seed_class == "source_model_sensitive_mixed":
            next_action = "inspect source/model-sensitive financial or QE parameters before sampler work"
            effect = "remaining D341 gains include source-sensitive BGS reconstruction parameters"
        else:
            next_action = "ordinary bounded mode construction remains possible but still cannot authorize sampler"
            effect = "remaining D341 gains look like mixed interior incomplete mode search"
        rows.append(
            {
                "gate": row["seed"],
                "status": seed_class,
                "evidence": f"top={row['top_parameters']} classes={row['classification_counts']} families={row['family_counts']}",
                "committee_effect": effect,
                "nonclaim": "classification only; not posterior mode, covariance, sampler, appendix output, final BGS replication, or paper-error evidence",
                "next_action": next_action,
            }
        )
    return rows


def write_markdown(verdict: str, summaries: list[dict[str, Any]], routes: list[dict[str, Any]]) -> None:
    summary_lines = "\n".join(
        f"- `{row['seed']}`: `{row['seed_classification']}`; classes `{row['classification_counts']}`; families `{row['family_counts']}`."
        for row in summaries
    )
    route_lines = "\n".join(
        f"| {row['gate']} | {row['status']} | {row['evidence']} | {row['committee_effect']} | {row['nonclaim']} | {row['next_action']} |"
        for row in routes
    )
    PHASE_RESULT.write_text(
        f"""# D343 Phase Result: Appendix I/J/K Boundary-Source Classifier

Date: 2026-07-02

Verdict: `{verdict}`

D343 classifies the remaining D341 local-improvement directions. It does not
run optimizers, MCMC, covariance construction, counterfactuals, or appendix
replication commands.

## Seed Classifications

{summary_lines}

## Route Matrix

| seed | status | evidence | committee effect | nonclaim | next action |
| --- | --- | --- | --- | --- | --- |
{route_lines}
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D343 Appendix I/J/K Classifier

D343 verdict: `{verdict}`.

The main new information is whether D341's persistent local gains are generic
unfinished mode search or concentrated in model/source-sensitive parameter
families. See `d343_top_direction_classification.tsv` for row-level details.
""",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        f"""# D343 Node 001: Boundary-Source Classifier

- Verdict: `{verdict}`.
- Input: D341 final candidates and final clouds.
- Nonclaim: no posterior mode, covariance, sampler, appendix output,
  final-BGS replication, or paper-error claim.
""",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in [RUN, NODE_DIR, Path(os.environ["MPLCONFIGDIR"]), Path(os.environ["NUMBA_CACHE_DIR"])]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D343",
        "objective": "Appendix I/J/K D341 remaining direction boundary/source classifier",
        "git_commit": git_commit(),
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX", "NA"),
        "plan": rel(PLAN),
        "top_n_per_seed": TOP_N_PER_SEED,
        "boundary_fraction_threshold": BOUNDARY_FRAC,
        "nonclaims": [
            "no_posterior_mode",
            "no_covariance_matrix_certificate",
            "no_mcmc",
            "no_appendix_table_or_figure_replication",
            "no_obc_validation",
            "no_paper_error_claim",
        ],
    }
    missing = [path for path in [PLAN, D309_SCRIPT, D341_RESULT, D341_FINAL_CLOUD] if not path.exists()]
    if missing:
        result.update({"verdict": "D343_APPENDIX_IJK_BOUNDARY_SOURCE_CLASSIFIER_BLOCKED", "missing": [rel(path) for path in missing]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 1
    global D309
    D309 = load_module(D309_SCRIPT, "d343_d309")
    d341 = json.loads(D341_RESULT.read_text(encoding="utf-8"))
    cloud_rows_by_seed: dict[str, list[dict[str, str]]] = {}
    for row in read_tsv(D341_FINAL_CLOUD):
        cloud_rows_by_seed.setdefault(row["seed"], []).append(row)
    summaries: list[dict[str, Any]] = []
    top_rows: list[dict[str, Any]] = []
    try:
        for seed_summary in d341["summaries"]:
            summary, rows = classify_seed(seed_summary, cloud_rows_by_seed.get(seed_summary["seed"], []))
            summaries.append(summary)
            top_rows.extend(rows)
        routes = build_route_rows(summaries)
        verdict = "D343_APPENDIX_IJK_BOUNDARY_SOURCE_CLASSIFIER_ACCEPTED"
        write_tsv(
            TOP_TSV,
            top_rows,
            [
                "seed",
                "appendix",
                "rank",
                "parameter_index",
                "parameter",
                "direction",
                "gain_vs_center",
                "center_value",
                "trial_value",
                "proposal_scale",
                "family",
                "root_group",
                "classification",
                "classification_reason",
                "has_finite_bounds",
                "lower_bound",
                "upper_bound",
                "support_width",
                "distance_to_lower",
                "distance_to_upper",
                "distance_to_nearest_bound",
                "nearest_bound",
                "nearest_bound_fraction",
                "direction_points_toward_nearest_bound",
                "boundary_pressure",
                "prior_family",
                "prior_mean",
                "prior_scale",
                "prior_line",
                "prior_row",
                "yaml",
            ],
        )
        write_tsv(
            SEED_TSV,
            summaries,
            [
                "seed",
                "appendix",
                "seed_classification",
                "top_direction_count",
                "candidate_lprob",
                "recorded_lprob",
                "lprob_residual_abs",
                "final_improving_cloud_rate",
                "final_best_cloud_gain",
                "boundary_pressure_count",
                "duplicated_root_count",
                "missing_prior_row_count",
                "classification_counts",
                "family_counts",
                "top_parameters",
                "yaml",
            ],
        )
        write_tsv(ROUTE_TSV, routes, ["gate", "status", "evidence", "committee_effect", "nonclaim", "next_action"])
        write_markdown(verdict, summaries, routes)
        artifacts = [PLAN, D309_SCRIPT, D341_RESULT, D341_FINAL_CLOUD, TOP_TSV, SEED_TSV, ROUTE_TSV, PHASE_RESULT, SENIOR_READOUT, NODE_CARD]
        manifest = [
            {"artifact": path.name, "path": rel(path), "exists": path.exists(), "sha256": sha256(path) if path.exists() else "", "bytes": path.stat().st_size if path.exists() else 0}
            for path in artifacts
        ]
        write_tsv(MANIFEST_TSV, manifest, ["artifact", "path", "exists", "sha256", "bytes"])
        result.update(
            {
                "verdict": verdict,
                "summaries": summaries,
                "top_direction_table": rel(TOP_TSV),
                "seed_summary_table": rel(SEED_TSV),
                "route_matrix": rel(ROUTE_TSV),
                "phase_result": rel(PHASE_RESULT),
                "senior_readout": rel(SENIOR_READOUT),
                "artifact_manifest": rel(MANIFEST_TSV),
                "wall_time_seconds": round(time.time() - started, 6),
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 0
    except Exception as exc:  # noqa: BLE001
        result.update(
            {
                "verdict": "D343_APPENDIX_IJK_BOUNDARY_SOURCE_CLASSIFIER_BLOCKED",
                "error": f"{type(exc).__name__}: {exc}",
                "traceback_tail": traceback.format_exc().splitlines()[-80:],
                "wall_time_seconds": round(time.time() - started, 6),
            }
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

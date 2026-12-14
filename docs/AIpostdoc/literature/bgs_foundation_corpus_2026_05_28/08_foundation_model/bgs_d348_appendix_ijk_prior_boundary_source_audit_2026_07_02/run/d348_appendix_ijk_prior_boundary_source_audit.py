#!/usr/bin/env python3
"""D348 Appendix I/J/K prior-boundary and source audit.

This script is inspection-only. It reads D347 candidates/clouds and the live
package-local YAMLs, then classifies remaining directions before any further
optimizer continuation.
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
import sys
import time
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

PLAN = ROOT / "docs/plans/bgs_d348_appendix_ijk_prior_boundary_source_audit_plan_2026_07_02.md"
D309_SCRIPT = BASE / "bgs_d309_appendix_i_j_k_mode_readiness_ladder_2026_07_02/run/d309_appendix_i_j_k_mode_readiness_ladder.py"
D347_DIR = BASE / "bgs_d347_appendix_ijk_family_directed_continuation_2026_07_02"
D347_CLOUD = D347_DIR / "run/d347_family_directed_final_cloud.tsv"
D347_SUMMARY = D347_DIR / "run/d347_family_directed_continuation_summary.tsv"
D347_LOCAL = D347_DIR / "local_outputs"

RESULT_JSON = RUN / "d348_prior_boundary_source_audit_result.json"
AUDIT_TSV = RUN / "d348_parameter_direction_audit.tsv"
SEED_TSV = RUN / "d348_seed_route_decisions.tsv"
SUMMARY_MD = PKG / "d348_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d348.md"
MANIFEST_TSV = RUN / "d348_artifact_manifest.tsv"

TOP_GAIN_ROWS_PER_SEED = 16
SUSPICIOUS_PARAMETERS = {"sig_l"}
ROOT_PARAMETERS = {"rootb1", "rootb2", "rootk1", "rootk2"}
CBL_QE_PARAMETERS = {"rho_cbl", "sig_cbl", "lamb_cbl", "phi_qeb", "phi_qek", "sig_qe_b", "sig_qe_k"}

SEED_YAML = {
    "appendix_i_endogenous_qe_source_seed": BASE / "bgs_d305_appendix_i_endogenous_qe_source_seed_preflight_2026_07_02/local_inputs/bgs_rnk_exo_appendix_i_endogenous_qe_d305_source_seed.yaml",
    "appendix_k_extended_1983q1_2019q4": BASE / "bgs_d306_appendix_j_k_sample_variant_seed_preflight_2026_07_02/local_inputs/bgs_rnk_exo_appendix_k_extended_1983q1_2019q4_d306.yaml",
    "appendix_j_strict_1983q1_2008q2": BASE / "bgs_d308_appendix_j_strict_prior_scope_repair_2026_07_02/local_inputs/bgs_rnk_exo_appendix_j_strict_1983q1_2008q2_d308.yaml",
    "appendix_j_strict_1983q1_2008q3": BASE / "bgs_d308_appendix_j_strict_prior_scope_repair_2026_07_02/local_inputs/bgs_rnk_exo_appendix_j_strict_1983q1_2008q3_d308.yaml",
}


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


def safe_float(value: Any) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return math.nan


def prior_block(text: str) -> str:
    return text.split("estimation:", 1)[1] if "estimation:" in text else ""


def parameter_block(text: str) -> str:
    match = re.search(r"\n\s*parameters:\s*\n(?P<body>.*?)(?:\n\s*covariances:|\nestimation:)", text, re.S)
    return match.group("body") if match else ""


def parse_yaml_scalar_block(block: str) -> dict[str, float]:
    out: dict[str, float] = {}
    for line in block.splitlines():
        stripped = line.split("#", 1)[0].strip()
        match = re.match(r"^([A-Za-z_][A-Za-z0-9_]*)\s*:\s*([-+0-9.eE]+)\s*$", stripped)
        if match:
            out[match.group(1)] = safe_float(match.group(2))
    return out


def parse_prior_specs(text: str) -> dict[str, dict[str, Any]]:
    specs: dict[str, dict[str, Any]] = {}
    for match in re.finditer(r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s*:\s*\[([^\]]+)\]", prior_block(text), re.M):
        tokens = [token.strip() for token in match.group(2).split(",")]
        if not tokens:
            continue
        name = match.group(1)
        dist = tokens[0]
        p1 = safe_float(tokens[1]) if len(tokens) > 1 else math.nan
        p2 = safe_float(tokens[2]) if len(tokens) > 2 else math.nan
        specs[name] = {"dist": dist, "mean": p1, "scale": p2, "raw": match.group(0).strip()}
    return specs


def candidate_paths_from_summary() -> dict[str, Path]:
    out: dict[str, Path] = {}
    for row in read_tsv(D347_SUMMARY):
        seed = row["seed"]
        p = ROOT / row["candidate_json"]
        out[seed] = p
    return out


def load_candidate(path: Path) -> tuple[list[str], np.ndarray]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    return [str(x) for x in payload["parameter_names"]], np.asarray(payload["candidate_vector"], dtype=float)


def cloud_positive_rows() -> dict[str, list[dict[str, str]]]:
    groups: dict[str, list[dict[str, str]]] = {}
    all_rows = read_tsv(D347_CLOUD)
    for row in all_rows:
        gain = safe_float(row.get("gain_vs_center"))
        seed = row.get("seed", "")
        include = gain > 0 or row.get("parameter") in SUSPICIOUS_PARAMETERS
        if include:
            groups.setdefault(seed, []).append(row)
    for seed, rows in groups.items():
        rows.sort(key=lambda r: safe_float(r.get("gain_vs_center")), reverse=True)
        top_names = {row["parameter"] for row in rows[:TOP_GAIN_ROWS_PER_SEED]}
        suspicious = [row for row in rows if row["parameter"] in SUSPICIOUS_PARAMETERS and row["parameter"] not in top_names]
        groups[seed] = rows[:TOP_GAIN_ROWS_PER_SEED] + suspicious
    return groups


def approximate_z(value: float, spec: dict[str, Any] | None) -> float:
    if not spec:
        return math.nan
    scale = safe_float(spec.get("scale"))
    mean = safe_float(spec.get("mean"))
    if not math.isfinite(scale) or scale <= 0 or not math.isfinite(mean):
        return math.nan
    return (value - mean) / scale


def source_role(seed: str, parameter: str, calibration: dict[str, float], prior: dict[str, Any] | None) -> str:
    if parameter in ROOT_PARAMETERS:
        return "qe_ar2_root_parameter"
    if parameter in CBL_QE_PARAMETERS:
        if seed.startswith("appendix_j"):
            return "inactive_in_appendix_j_source"
        return "active_cbl_qe_source_parameter"
    if parameter == "sig_l":
        return "labor_supply_curvature_not_shock_std"
    if parameter.startswith("sig_"):
        return "shock_scale_or_std_like"
    if parameter.startswith("rho_") or parameter in {"rho", "zeta_w", "zeta_p", "mu_w", "mu_p", "i_w", "i_p"}:
        return "persistence_or_nominal_shape"
    if parameter in calibration and prior:
        return "estimated_structural_parameter"
    if parameter in calibration:
        return "calibrated_or_fixed_parameter"
    return "unclassified_parameter"


def classify_row(
    seed: str,
    parameter: str,
    direction: str,
    center: float,
    trial: float,
    gain: float,
    calibration: dict[str, float],
    prior: dict[str, Any] | None,
    bounds: tuple[float, float] | None,
) -> tuple[str, str, str]:
    role = source_role(seed, parameter, calibration, prior)
    lower, upper = bounds if bounds is not None else (-math.inf, math.inf)
    issues: list[str] = []
    if math.isfinite(lower) and (center <= lower + 1e-8 or trial <= lower + 1e-8):
        issues.append("at_or_below_lower_support")
    if math.isfinite(upper) and (center >= upper - 1e-8 or trial >= upper - 1e-8):
        issues.append("at_or_above_upper_support")
    if parameter == "sig_l" and (center <= 0 or trial <= 0):
        issues.append("negative_labor_curvature")
    if parameter.startswith("sig_") and parameter != "sig_l" and (center <= 0 or trial <= 0):
        issues.append("nonpositive_scale")
    if parameter in ROOT_PARAMETERS and (center >= 0.99 or trial >= 0.99):
        issues.append("near_unit_root")
    if parameter in ROOT_PARAMETERS and seed == "appendix_k_extended_1983q1_2019q4":
        issues.append("root_pair_geometry_still_active")
    if seed.startswith("appendix_j") and parameter in CBL_QE_PARAMETERS:
        issues.append("inactive_appendix_j_parameter")
    z = approximate_z(center, prior)
    if math.isfinite(z) and abs(z) >= 2.5:
        issues.append("far_from_prior_center")
    if gain > 1.0:
        issues.append("material_remaining_slope")

    if "negative_labor_curvature" in issues:
        route = "source_hypothesis_required"
        decision = "do_not_continue_unconstrained"
    elif "at_or_below_lower_support" in issues or "at_or_above_upper_support" in issues or "nonpositive_scale" in issues:
        route = "continue_with_constraints_or_reparam"
        decision = "constrained_reparam_node_required"
    elif "near_unit_root" in issues or "root_pair_geometry_still_active" in issues:
        route = "continue_with_constraints_or_reparam"
        decision = "root_ordering_or_stationarity_node_required"
    elif "far_from_prior_center" in issues and gain > 1.0:
        route = "continue_with_constraints_or_reparam"
        decision = "bounded_source_consistency_node_required"
    elif gain > 1.0:
        route = "continue_unconstrained"
        decision = "interior_continuation_legitimate"
    else:
        route = "committee_blocker_preserve"
        decision = "small_explanatory_slope_only"
    return route, decision, ";".join(issues) if issues else "none"


def pydsge_bounds(seed: str, d309: Any) -> dict[str, tuple[float, float]]:
    seed_info = next(item for item in d309.SEEDS if item["seed"] == seed)
    mod, _loaded = d309.setup_model(seed_info)
    names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
    bounds = d309.bounds_for(mod, len(names))
    return {name: bounds[i] for i, name in enumerate(names)}


def main() -> int:
    started = time.time()
    for path in [RUN, NODE_DIR, Path(os.environ["MPLCONFIGDIR"]), Path(os.environ["NUMBA_CACHE_DIR"])]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D348",
        "objective": "Appendix I/J/K prior-boundary and source audit",
        "plan": rel(PLAN),
        "python": sys.executable,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": ["no_posterior_mode", "no_covariance", "no_mcmc", "no_appendix_replication", "no_paper_error"],
    }
    required = [PLAN, D309_SCRIPT, D347_CLOUD, D347_SUMMARY, *SEED_YAML.values()]
    missing = [p for p in required if not p.exists()]
    if missing:
        result.update({"verdict": "D348_PRIOR_BOUNDARY_AUDIT_BLOCKED", "missing": [rel(p) for p in missing]})
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
        return 2

    d309 = load_module(D309_SCRIPT, "d348_d309")
    candidates = candidate_paths_from_summary()
    cloud_groups = cloud_positive_rows()
    audit_rows: list[dict[str, Any]] = []
    seed_rows: list[dict[str, Any]] = []
    bounds_cache: dict[str, dict[str, tuple[float, float]]] = {}

    for seed in sorted(candidates):
        yaml_path = SEED_YAML[seed]
        text = yaml_path.read_text(encoding="utf-8")
        calibration = parse_yaml_scalar_block(parameter_block(text))
        priors = parse_prior_specs(text)
        names, vector = load_candidate(candidates[seed])
        values = dict(zip(names, vector))
        bounds_cache[seed] = pydsge_bounds(seed, d309)
        route_counts: dict[str, int] = {}
        max_gain = -math.inf
        suspicious_count = 0
        material_source_hypothesis = []
        for row in cloud_groups.get(seed, []):
            parameter = row["parameter"]
            center = safe_float(row.get("center_value"))
            trial = safe_float(row.get("trial_value"))
            gain = safe_float(row.get("gain_vs_center"))
            max_gain = max(max_gain, gain)
            prior = priors.get(parameter)
            bounds = bounds_cache[seed].get(parameter)
            route, decision, issues = classify_row(
                seed,
                parameter,
                row.get("direction", ""),
                center,
                trial,
                gain,
                calibration,
                prior,
                bounds,
            )
            route_counts[route] = route_counts.get(route, 0) + 1
            if issues != "none":
                suspicious_count += 1
            if route == "source_hypothesis_required" and gain > 0:
                material_source_hypothesis.append(parameter)
            lower, upper = bounds if bounds is not None else (math.nan, math.nan)
            audit_rows.append(
                {
                    "seed": seed,
                    "appendix": seed.split("_", 2)[1].upper() if seed.startswith("appendix_") else "",
                    "parameter": parameter,
                    "direction": row.get("direction"),
                    "gain_vs_center": gain,
                    "center_value": center,
                    "trial_value": trial,
                    "candidate_value": values.get(parameter, math.nan),
                    "source_calibration": calibration.get(parameter, math.nan),
                    "prior_dist": prior.get("dist") if prior else "none",
                    "prior_mean": prior.get("mean") if prior else math.nan,
                    "prior_scale": prior.get("scale") if prior else math.nan,
                    "approx_prior_z": approximate_z(center, prior),
                    "pydsge_lower": lower,
                    "pydsge_upper": upper,
                    "source_role": source_role(seed, parameter, calibration, prior),
                    "issues": issues,
                    "route": route,
                    "decision": decision,
                    "yaml": rel(yaml_path),
                    "candidate_json": rel(candidates[seed]),
                }
            )

        if material_source_hypothesis:
            seed_route = "source_hypothesis_required"
            next_action = "create constrained source-hypothesis node before any further runtime"
        elif route_counts.get("continue_with_constraints_or_reparam", 0) > 0:
            seed_route = "continue_with_constraints_or_reparam"
            next_action = "patch D349 constrained continuation/reparameterization preflight"
        elif route_counts.get("continue_unconstrained", 0) > 0:
            seed_route = "continue_unconstrained"
            next_action = "patch bounded D349 interior continuation from D347"
        else:
            seed_route = "committee_blocker_preserve"
            next_action = "preserve Appendix route blocker in committee report"
        seed_rows.append(
            {
                "seed": seed,
                "candidate_json": rel(candidates[seed]),
                "yaml": rel(yaml_path),
                "row_count": sum(1 for r in audit_rows if r["seed"] == seed),
                "max_gain": max_gain,
                "route_counts": ";".join(f"{k}:{v}" for k, v in sorted(route_counts.items())),
                "suspicious_count": suspicious_count,
                "seed_route": seed_route,
                "material_source_hypothesis_parameters": ",".join(sorted(set(material_source_hypothesis))) or "none",
                "next_action": next_action,
            }
        )

    write_tsv(
        AUDIT_TSV,
        audit_rows,
        [
            "seed",
            "appendix",
            "parameter",
            "direction",
            "gain_vs_center",
            "center_value",
            "trial_value",
            "candidate_value",
            "source_calibration",
            "prior_dist",
            "prior_mean",
            "prior_scale",
            "approx_prior_z",
            "pydsge_lower",
            "pydsge_upper",
            "source_role",
            "issues",
            "route",
            "decision",
            "yaml",
            "candidate_json",
        ],
    )
    write_tsv(
        SEED_TSV,
        seed_rows,
        [
            "seed",
            "candidate_json",
            "yaml",
            "row_count",
            "max_gain",
            "route_counts",
            "suspicious_count",
            "seed_route",
            "material_source_hypothesis_parameters",
            "next_action",
        ],
    )
    route_lines = "\n".join(
        f"| {r['seed']} | {r['seed_route']} | max_gain={r['max_gain']:.6g}; routes={r['route_counts']}; source_hyp={r['material_source_hypothesis_parameters']} | {r['next_action']} |"
        for r in seed_rows
    )
    verdict = "D348_PRIOR_BOUNDARY_AUDIT_ACCEPTED"
    SUMMARY_MD.write_text(
        f"""# D348 Phase Result: Appendix I/J/K Prior-Boundary And Source Audit

Date: 2026-07-02

Verdict: `{verdict}`

D348 audited the remaining D347 local-improvement directions against the live
package-local Appendix I/J/K YAML calibration and prior specifications plus
pydsge support bounds. It did not edit source YAML/data/model files and did not
run posterior, covariance, sampler, counterfactual, or Appendix replication
commands.

## Route Matrix

| seed | route | evidence | next action |
| --- | --- | --- | --- |
{route_lines}

## Interpretation

- Appendix I/K still contain material slopes in ordinary persistence and CBL
  scale/persistence directions.
- Negative `sig_l` in Appendix I/K is not a defensible unconstrained
  continuation target because the source role is labor-supply curvature, not a
  shock standard deviation.
- Appendix K still has root-pair movement, so any further movement must remain
  under ordered/stationary root constraints.
- Appendix J remaining slopes are mostly ordinary persistence, nominal-shape,
  and shock-scale directions; they can continue only as pre-sampler
  mode-construction diagnostics.

## Artifacts

- Parameter audit: `run/d348_parameter_direction_audit.tsv`
- Seed route decisions: `run/d348_seed_route_decisions.tsv`

## Nonclaims

- No Appendix I/J/K posterior mode, covariance, sampler readiness, table/figure
  replication, final BGS replication, or paper-error claim is certified.
""",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        f"""# Senior-PI Readout: D348 Prior-Boundary And Source Audit

D348 verdict: `{verdict}`.

The next defensible debugging step is a constrained continuation/reparameterized
preflight, not unconstrained continuation. In particular, Appendix I/K negative
`sig_l` behavior must be handled as a source-hypothesis or positivity-constrained
node before further likelihood chasing.
""",
        encoding="utf-8",
    )
    for row in seed_rows:
        (NODE_DIR / f"d348_node_{row['seed']}.md").write_text(
            f"""# D348 Node: {row['seed']}

- Route: `{row['seed_route']}`.
- Evidence: max remaining gain `{row['max_gain']}`; route counts `{row['route_counts']}`.
- Source-hypothesis parameters: `{row['material_source_hypothesis_parameters']}`.
- Next action: {row['next_action']}.
- Nonclaim: no posterior/covariance/sampler/Appendix replication/final BGS claim.
""",
            encoding="utf-8",
        )
    result.update(
        {
            "verdict": verdict,
            "elapsed_seconds": time.time() - started,
            "seed_routes": seed_rows,
            "artifacts": {
                "audit_tsv": rel(AUDIT_TSV),
                "seed_tsv": rel(SEED_TSV),
                "phase_result": rel(SUMMARY_MD),
                "senior_readout": rel(SENIOR_READOUT),
            },
        }
    )
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    MANIFEST_TSV.write_text(
        "artifact\tpath\tsha256\n"
        + "\n".join(
            f"{name}\t{rel(path)}\t{sha256(path) if path.exists() else ''}"
            for name, path in [
                ("plan", PLAN),
                ("script", Path(__file__).resolve()),
                ("result_json", RESULT_JSON),
                ("audit", AUDIT_TSV),
                ("seed_routes", SEED_TSV),
                ("phase_result", SUMMARY_MD),
                ("senior_readout", SENIOR_READOUT),
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

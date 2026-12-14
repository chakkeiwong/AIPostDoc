#!/usr/bin/env python3
"""D403 bounded robustness diagnostics for the Appendix L source-preferred candidate."""

from __future__ import annotations

import csv
import importlib.util
import json
import math
import re
import shutil
import sys
import time
import traceback
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[7]
CORPUS = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
PKG = CORPUS / "08_foundation_model/bgs_d403_appendix_l_source_preferred_robustness_2026_07_04"
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
NODE_CARDS = PKG / "node_cards"

D401 = CORPUS / "08_foundation_model/bgs_d401_appendix_l_finite_mechanics_preflight_2026_07_04"
D402 = CORPUS / "08_foundation_model/bgs_d402_appendix_l_source_preferred_candidate_comparison_2026_07_04"
D91_RUNNER = (
    CORPUS
    / "08_foundation_model/bgs_d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol_2026_06_26/run/d91_author_sampler_pydsge_dime_or_transformed_parameter_protocol.py"
)

RESULT_JSON = RUN / "d403_appendix_l_source_preferred_robustness_result.json"
MECH_TABLE = RUN / "d403_finite_mechanics_replay.tsv"
PARAM_TABLE = RUN / "d403_prior_parameter_perturbations.tsv"
CALIB_TABLE = RUN / "d403_calibrated_stabilizer_perturbations.tsv"
STOP_AUDIT = RUN / "d403_stop_audit.tsv"
COMPAT_PATH = RUN / "d403_compatibility_shim_report.tsv"
PHASE_RESULT = PKG / "d403_phase_result.md"
READOUT = PKG / "senior_pi_readout_d403.md"
NODE_CARD = NODE_CARDS / "d403_node_001_source_preferred_robustness.md"


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def write_tsv(path: Path, rows: list[dict[str, object]], fieldnames: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({key: row.get(key, "") for key in fieldnames})


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def install_pydsge_shims() -> None:
    d91 = load_module(D91_RUNNER, "d403_d91_runner")
    d91.COMPAT_PATH = COMPAT_PATH
    d91.COMPAT_ROWS = []
    d91.install_numba_cache_shim()
    d91.install_compat_shims()
    d91.install_pydsge_symbol_shim()
    d91.write_compat_report()


def read_bgs_data(path: Path) -> pd.DataFrame:
    data = pd.read_csv(path, sep=";")
    parsed = pd.to_datetime(data["date"], dayfirst=True)
    future_mask = parsed.dt.year > 2026
    if future_mask.any():
        parsed.loc[future_mask] = parsed.loc[future_mask] - pd.DateOffset(years=100)
    data = data.drop(columns=["date"])
    data.index = pd.PeriodIndex(parsed.dt.to_period("Q"), freq="Q").to_timestamp(how="start")
    data.index.name = "date"
    return data


def prior_block(text: str) -> str:
    return text.split("estimation:", 1)[1] if "estimation:" in text else ""


def parse_prior_means(text: str) -> dict[str, float]:
    means: dict[str, float] = {}
    for match in re.finditer(r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s*:\s*\[([^\]]+)\]", prior_block(text), re.M):
        tokens = [token.strip() for token in match.group(2).split(",")]
        if len(tokens) >= 2:
            try:
                means[match.group(1)] = float(tokens[1])
            except ValueError:
                continue
    return means


def setup_model(yaml_path: Path, data_path: Path):
    from pydsge import DSGE

    mod = DSGE.read(str(yaml_path))
    zlb = float(mod.get_par("elb_level"))
    data = read_bgs_data(data_path)
    data = data.copy()
    data["FFR"] = np.maximum(data["FFR"], zlb)
    loaded = mod.load_data(data, start="1998Q1")
    mod.prep_estim(N=350, seed=0, verbose=False, linear=True)
    obs_cov = mod.create_obs_cov(1e-1)
    for obs in ["FFR", "CB_Bonds_10Y", "CB_Loans", "CBL"]:
        if obs in mod.observables:
            idx = mod.observables.index(obs)
            obs_cov[idx, idx] /= 1e1
    mod.filter.R = obs_cov
    return mod, loaded, obs_cov


def finite_float(value: Any) -> tuple[str, str]:
    try:
        arr = np.asarray(value, dtype=float)
        return ("pass" if np.all(np.isfinite(arr)) else "fail", repr(value)[:300])
    except Exception as exc:  # noqa: BLE001
        return ("fail", f"{type(exc).__name__}: {exc}")


def replay_candidate(candidate: str, yaml_path: Path, data_path: Path) -> dict[str, object]:
    row: dict[str, object] = {
        "candidate": candidate,
        "yaml": rel(yaml_path),
        "parse_status": "not_run",
        "data_status": "not_run",
        "setup_status": "not_run",
        "obs_cov_status": "not_run",
        "obs_cov_min_eig": "",
        "get_ll_status": "not_run",
        "get_ll_value": "",
        "nobs": "",
        "npara": "",
        "state_count": "",
        "prior_count": "",
        "seconds": "",
        "error_type": "",
        "error": "",
        "traceback_tail": "",
    }
    start = time.time()
    try:
        mod, loaded, obs_cov = setup_model(yaml_path, data_path)
        row["parse_status"] = "pass"
        row["data_status"] = "pass"
        row["setup_status"] = "pass"
        row["nobs"] = int(loaded.shape[0]) if hasattr(loaded, "shape") else ""
        row["npara"] = getattr(mod, "npara", "")
        row["prior_count"] = len(list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys()))
        try:
            row["state_count"] = len(getattr(mod, "vv", []))
        except TypeError:
            row["state_count"] = "unknown"
        eigvals = np.linalg.eigvalsh(np.asarray(obs_cov, dtype=float))
        row["obs_cov_min_eig"] = float(np.min(eigvals))
        row["obs_cov_status"] = "pass" if np.all(np.isfinite(eigvals)) and np.min(eigvals) > 0 else "fail"
        value = mod.get_ll()
        status, value_repr = finite_float(value)
        row["get_ll_status"] = status
        row["get_ll_value"] = value_repr
    except Exception as exc:  # noqa: BLE001
        row["error_type"] = type(exc).__name__
        row["error"] = str(exc)
        if row["parse_status"] == "not_run":
            row["parse_status"] = "fail"
        elif row["data_status"] == "not_run":
            row["data_status"] = "fail"
        else:
            row["setup_status"] = "fail"
        row["traceback_tail"] = "\n".join(traceback.format_exc().splitlines()[-35:])
    finally:
        row["seconds"] = round(time.time() - start, 3)
    return row


def build_test_vector(yaml_path: Path, prior_names: list[str]) -> tuple[np.ndarray, list[str]]:
    means = parse_prior_means(yaml_path.read_text(encoding="utf-8"))
    missing = [name for name in prior_names if name not in means]
    vector = np.asarray([means.get(name, math.nan) for name in prior_names], dtype=float)
    return vector, missing


def bounds_for(mod: Any, ndim: int) -> list[tuple[float, float]]:
    raw = getattr(mod, "fdict", {}).get("prior_bounds", None)
    if raw is None:
        return [(-math.inf, math.inf)] * ndim
    arr = np.asarray(raw, dtype=float)
    if arr.shape == (2, ndim):
        return [(float(arr[0, i]), float(arr[1, i])) for i in range(ndim)]
    if arr.shape == (ndim, 2):
        return [(float(arr[i, 0]), float(arr[i, 1])) for i in range(ndim)]
    return [(-math.inf, math.inf)] * ndim


def evaluate_components(mod: Any, vector: np.ndarray) -> dict[str, object]:
    out: dict[str, object] = {
        "lprior": math.nan,
        "llike": math.nan,
        "lprob": math.nan,
        "all_finite": False,
        "error": "",
    }
    try:
        out["lprior"] = float(mod.lprior(vector))
    except Exception as exc:  # noqa: BLE001
        out["error"] += f"lprior {type(exc).__name__}: {exc}; "
    try:
        out["llike"] = float(mod.llike(vector, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
    except Exception as exc:  # noqa: BLE001
        out["error"] += f"llike {type(exc).__name__}: {exc}; "
    try:
        out["lprob"] = float(mod.lprob(vector, linear=True, verbose=False, lprob_seed="set"))
    except Exception as exc:  # noqa: BLE001
        out["error"] += f"lprob {type(exc).__name__}: {exc}; "
    out["all_finite"] = bool(np.isfinite([out["lprior"], out["llike"], out["lprob"]]).all())
    return out


def local_step(value: float, lower: float, upper: float) -> float:
    if math.isfinite(lower) and math.isfinite(upper) and upper > lower:
        return max(1e-6, min(0.02 * (upper - lower), 0.25 * max(abs(value), 1.0)))
    return max(1e-4, 0.02 * max(abs(value), 1.0))


def clipped_perturb(base: np.ndarray, idx: int, sign: int, step: float, lower: float, upper: float) -> tuple[np.ndarray, float, str]:
    trial = base.copy()
    proposed = float(base[idx] + sign * step)
    raw = proposed
    status = "raw"
    if math.isfinite(lower):
        proposed = max(proposed, lower + 1e-9)
    if math.isfinite(upper):
        proposed = min(proposed, upper - 1e-9)
    if proposed != raw:
        status = "clipped"
    if proposed == base[idx]:
        status = "no_movement_after_clipping"
    trial[idx] = proposed
    return trial, proposed, status


def prior_parameter_perturbations(yaml_path: Path, data_path: Path, target_params: list[str]) -> tuple[dict[str, object], list[dict[str, object]]]:
    rows: list[dict[str, object]] = []
    summary: dict[str, object] = {
        "selected_yaml": rel(yaml_path),
        "status": "not_run",
        "target_params": ",".join(target_params),
        "missing_targets": "",
        "base_all_finite": False,
        "finite_sides": 0,
        "total_sides": 0,
        "finite_side_rate": 0.0,
        "error": "",
    }
    try:
        mod, _loaded, _obs_cov = setup_model(yaml_path, data_path)
        prior_names = list(getattr(mod, "prior_names", []) or getattr(mod, "prior", {}).keys())
        vector, missing = build_test_vector(yaml_path, prior_names)
        summary["prior_count"] = len(prior_names)
        summary["missing_seed_vector_priors"] = ",".join(missing)
        missing_targets = [param for param in target_params if param not in prior_names]
        summary["missing_targets"] = ",".join(missing_targets)
        if missing or not np.isfinite(vector).all():
            summary["status"] = "blocked_missing_seed_vector"
            return summary, rows
        base = evaluate_components(mod, vector)
        summary["base_lprior"] = base["lprior"]
        summary["base_llike"] = base["llike"]
        summary["base_lprob"] = base["lprob"]
        summary["base_all_finite"] = base["all_finite"]
        if not base["all_finite"]:
            summary["status"] = "blocked_nonfinite_base_components"
            summary["error"] = str(base["error"])
            return summary, rows

        bounds = bounds_for(mod, len(prior_names))
        finite_sides = 0
        total_sides = 0
        for param in target_params:
            if param not in prior_names:
                continue
            idx = prior_names.index(param)
            lower, upper = bounds[idx]
            step = local_step(float(vector[idx]), lower, upper)
            for direction, sign in [("minus", -1), ("plus", 1)]:
                trial, trial_value, move_status = clipped_perturb(vector, idx, sign, step, lower, upper)
                comp = evaluate_components(mod, trial)
                total_sides += 1
                if comp["all_finite"]:
                    finite_sides += 1
                rows.append(
                    {
                        "parameter": param,
                        "direction": direction,
                        "base_value": float(vector[idx]),
                        "trial_value": trial_value,
                        "step": step,
                        "lower_bound": lower,
                        "upper_bound": upper,
                        "move_status": move_status,
                        "lprior": comp["lprior"],
                        "llike": comp["llike"],
                        "lprob": comp["lprob"],
                        "all_finite": comp["all_finite"],
                        "lprob_minus_base": float(comp["lprob"]) - float(base["lprob"]) if comp["all_finite"] else "",
                        "error": comp["error"],
                    }
                )
        summary["finite_sides"] = finite_sides
        summary["total_sides"] = total_sides
        summary["finite_side_rate"] = finite_sides / total_sides if total_sides else 0.0
        summary["status"] = "pass" if total_sides and finite_sides == total_sides and not missing_targets else "partial_or_blocked"
    except Exception as exc:  # noqa: BLE001
        summary["status"] = f"fail:{type(exc).__name__}"
        summary["error"] = str(exc)
        summary["traceback_tail"] = "\n".join(traceback.format_exc().splitlines()[-35:])
    return summary, rows


def yaml_float_literal(value: float) -> str:
    # pydsge's YAML/symbol path treats scientific notation as a string in this
    # historical environment, so local variants use plain decimal literals.
    literal = f"{value:.12f}".rstrip("0").rstrip(".")
    return literal or "0"


def replace_calibration(text: str, name: str, value: float) -> str:
    pattern = rf"(^\s*{re.escape(name)}\s*:\s*)([-+0-9.eE]+)(.*$)"
    replacement = rf"\g<1>{yaml_float_literal(value)}\g<3>"
    new_text, count = re.subn(pattern, replacement, text, count=1, flags=re.M)
    if count != 1:
        raise ValueError(f"could not replace calibration {name}")
    return new_text


def build_calibrated_variants(selected_yaml: Path) -> list[dict[str, object]]:
    text = selected_yaml.read_text(encoding="utf-8")
    specs = [
        ("theta_debt_down", "theta_debt", 5.0e-7),
        ("theta_debt_up", "theta_debt", 2.0e-6),
        ("gamma_debt_down", "gamma_debt", 0.5),
        ("gamma_debt_up", "gamma_debt", 2.0),
    ]
    rows: list[dict[str, object]] = []
    for variant_id, param, value in specs:
        variant_path = LOCAL / f"d403_{variant_id}.yaml"
        variant_path.write_text(replace_calibration(text, param, value), encoding="utf-8")
        rows.append({"variant_id": variant_id, "parameter": param, "value": value, "yaml": variant_path})
    return rows


def write_phase_artifacts(result: dict[str, object], selected: str, next_frontier: str) -> None:
    verdict = str(result["verdict"])
    PHASE_RESULT.write_text(
        f"""# D403 Appendix L Source-Preferred Robustness Result

Date: 2026-07-04 HKT

Verdict:

```text
{verdict}
```

D403 ran bounded package-local robustness diagnostics for the D402
source-preferred Appendix L candidate:

```text
{selected}
```

Primary diagnostics:

```text
run/d403_finite_mechanics_replay.tsv
run/d403_prior_parameter_perturbations.tsv
run/d403_calibrated_stabilizer_perturbations.tsv
run/d403_appendix_l_source_preferred_robustness_result.json
run/d403_stop_audit.tsv
```

Selected-candidate prior perturbation status:

```text
{result.get("prior_perturbation_status")}
```

Calibrated-stabilizer perturbation status:

```text
{result.get("calibrated_stabilizer_status")}
```

Next frontier: {next_frontier}.

Nonclaims: D403 does not establish posterior convergence, exact Appendix L
author code, Table L.8 replication, Figure L.16--L.17 replication, paper error,
or final BGS committee-submission completion.
""",
        encoding="utf-8",
    )

    READOUT.write_text(
        f"""# Senior-PI Readout: D403 Appendix L

Verdict: `{verdict}`.

D403 tested the source-preferred Appendix L mechanics candidate with bounded
finite-mechanics replay, prior-vector perturbations for `ppremium` and `chi`,
and package-local calibrated-stabilizer perturbations for `theta_debt` and
`gamma_debt`.

Next scientifically legitimate step: {next_frontier}.

This remains a phase result, not overall BGS goal completion.
""",
        encoding="utf-8",
    )

    NODE_CARD.write_text(
        f"""# D403 Node 001: Source-Preferred Appendix L Robustness

Hypothesis: the D402 source-preferred candidate can survive bounded local
robustness diagnostics before any mode/posterior frontier.

Result: `{verdict}`.

Evidence: `run/d403_finite_mechanics_replay.tsv`,
`run/d403_prior_parameter_perturbations.tsv`, and
`run/d403_calibrated_stabilizer_perturbations.tsv`.

Next frontier: {next_frontier}.
""",
        encoding="utf-8",
    )


def main() -> int:
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    NODE_CARDS.mkdir(parents=True, exist_ok=True)

    selection = json.loads((D402 / "run/d402_candidate_selection_result.json").read_text(encoding="utf-8"))
    selected_src = Path(selection["selected_candidate_yaml"])
    witness_src = Path(selection["retained_witness_candidate_yaml"])
    baseline_src = D401 / "local_inputs/d401_baseline_bgs_rnk_exo.yaml"
    data_src = D401 / "local_inputs/BGS_est_data_d401.csv"

    selected_yaml = LOCAL / "d403_selected_d401_v2_forward_rp_qp.yaml"
    witness_yaml = LOCAL / "d403_witness_d401_v5_forward_bbp.yaml"
    baseline_yaml = LOCAL / "d403_baseline_bgs_rnk_exo.yaml"
    data_path = LOCAL / "BGS_est_data_d403.csv"
    for src, dst in [
        (selected_src, selected_yaml),
        (witness_src, witness_yaml),
        (baseline_src, baseline_yaml),
        (data_src, data_path),
    ]:
        shutil.copy2(src, dst)

    install_pydsge_shims()

    replay_rows = [
        replay_candidate("baseline", baseline_yaml, data_path),
        replay_candidate("selected_d401_v2_forward_rp_qp", selected_yaml, data_path),
        replay_candidate("witness_d401_v5_forward_bbp", witness_yaml, data_path),
    ]

    param_summary, param_rows = prior_parameter_perturbations(selected_yaml, data_path, ["ppremium", "chi"])

    calib_specs = build_calibrated_variants(selected_yaml)
    calib_rows: list[dict[str, object]] = []
    for spec in calib_specs:
        row = replay_candidate(str(spec["variant_id"]), Path(spec["yaml"]), data_path)
        row["parameter"] = spec["parameter"]
        row["value"] = spec["value"]
        calib_rows.append(row)

    selected_replay = next(row for row in replay_rows if row["candidate"] == "selected_d401_v2_forward_rp_qp")
    selected_finite = selected_replay["setup_status"] == "pass" and selected_replay["obs_cov_status"] == "pass" and selected_replay["get_ll_status"] == "pass"
    param_pass = param_summary.get("status") == "pass"
    calib_pass = bool(calib_rows) and all(row["setup_status"] == "pass" and row["obs_cov_status"] == "pass" and row["get_ll_status"] == "pass" for row in calib_rows)

    if not selected_finite:
        verdict = "D403_SOURCE_PREFERRED_SELECTED_REPLAY_BLOCKED"
        next_frontier = "D404 repair selected-candidate replay failure before mode/readiness work"
    elif param_pass and calib_pass:
        verdict = "D403_SOURCE_PREFERRED_ROBUSTNESS_PASS_MODE_READINESS_FRONTIER_NOMINATED"
        next_frontier = "D404 bounded source-preferred mode/readiness construction for Appendix L candidate"
    else:
        verdict = "D403_SOURCE_PREFERRED_ROBUSTNESS_PARTIAL_REPAIR_REQUIRED"
        next_frontier = "D404 localize non-passing perturbation dimensions before mode/readiness work"

    stop_rows = [
        {
            "audit_question": "active_goal_final_gates_pass",
            "answer": "no",
            "evidence": "D403 is robustness/pre-posterior only; final code/report gates not passed",
        },
        {
            "audit_question": "declared_time_or_budget_frontier_exhausted",
            "answer": "no",
            "evidence": "no D403 time frontier exhausted",
        },
        {
            "audit_question": "every_safe_next_frontier_has_true_blocker_certificate",
            "answer": "no",
            "evidence": next_frontier,
        },
        {
            "audit_question": "senior_pi_decision_or_permission_boundary_crossed",
            "answer": "no",
            "evidence": "D404 can remain bounded/package-local under existing scope",
        },
        {
            "audit_question": "environment_prevents_all_independent_safe_work",
            "answer": "no",
            "evidence": "D403 local pydsge diagnostics completed",
        },
    ]

    write_tsv(
        MECH_TABLE,
        replay_rows,
        [
            "candidate",
            "yaml",
            "parse_status",
            "data_status",
            "setup_status",
            "obs_cov_status",
            "obs_cov_min_eig",
            "get_ll_status",
            "get_ll_value",
            "nobs",
            "npara",
            "state_count",
            "prior_count",
            "seconds",
            "error_type",
            "error",
            "traceback_tail",
        ],
    )
    write_tsv(
        PARAM_TABLE,
        param_rows,
        [
            "parameter",
            "direction",
            "base_value",
            "trial_value",
            "step",
            "lower_bound",
            "upper_bound",
            "move_status",
            "lprior",
            "llike",
            "lprob",
            "all_finite",
            "lprob_minus_base",
            "error",
        ],
    )
    write_tsv(
        CALIB_TABLE,
        calib_rows,
        [
            "candidate",
            "parameter",
            "value",
            "yaml",
            "parse_status",
            "data_status",
            "setup_status",
            "obs_cov_status",
            "obs_cov_min_eig",
            "get_ll_status",
            "get_ll_value",
            "nobs",
            "npara",
            "state_count",
            "prior_count",
            "seconds",
            "error_type",
            "error",
            "traceback_tail",
        ],
    )
    write_tsv(STOP_AUDIT, stop_rows, ["audit_question", "answer", "evidence"])

    result = {
        "verdict": verdict,
        "selected_candidate": selection["selected_candidate"],
        "selected_yaml": rel(selected_yaml),
        "timing_witness_yaml": rel(witness_yaml),
        "baseline_yaml": rel(baseline_yaml),
        "selected_finite_replay": selected_finite,
        "prior_perturbation_status": param_summary.get("status"),
        "prior_perturbation_summary": param_summary,
        "calibrated_stabilizer_status": "pass" if calib_pass else "partial_or_blocked",
        "next_frontier": next_frontier,
        "nonclaims": [
            "no posterior convergence claim",
            "no exact Appendix L author implementation",
            "no Table L.8 replication",
            "no Figure L.16-L.17 replication",
            "no paper-error claim",
            "no final BGS committee-submission completion",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    write_phase_artifacts(result, selection["selected_candidate"], next_frontier)
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

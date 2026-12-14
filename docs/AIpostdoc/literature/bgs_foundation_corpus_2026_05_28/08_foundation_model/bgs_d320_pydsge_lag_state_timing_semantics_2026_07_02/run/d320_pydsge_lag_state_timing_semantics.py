#!/usr/bin/env python3
"""D320 pydsge lag-state timing semantics diagnostic."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import os
import platform
import re
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[7]
PKG = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
OUTPUT = RUN / "output"
NODE_DIR = PKG / "node_cards"
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"

PLAN = ROOT / "docs/plans/bgs_d320_pydsge_lag_state_timing_semantics_plan_2026_07_02.md"
D286 = BASE / "bgs_d286_active_lambda_fresh_extraction_obc_gate_2026_07_01"
D286_RUNNER = D286 / "run/d286_active_lambda_fresh_extraction_obc_gate.py"
D286_NPZ = D286 / "run/output/d286_active_lambda_mode_fresh_active_lambda_epsd.npz"
D281 = BASE / "bgs_d281_active_lambda_posterior_mechanics_preflight_2026_07_01"
D281_YAML = D281 / "local_inputs/bgs_rnk_exo_l68a_d281_active_lambda_copy.yaml"
D279_YAML = BASE / "bgs_d279_paper_shadow_active_lambda_runtime_preflight_2026_07_01/local_inputs/bgs_rnk_exo_l68a_d279_paper_shadow_active_lambda.yaml"
D319 = BASE / "bgs_d319_exactness_bound_nonzero_init_occbin_preflight_2026_07_02"
D319_MAPPING = D319 / "run/d319_initial_state_mapping.tsv"
D319_SUMMARY = D319 / "run/d319_occbin_nonzero_init_run_summary.tsv"
D319_DRIVER = D319 / "run/generated_mods/+d319_base_zero_init_source/driver.m"

PYDSGE_GENSYS = Path("/home/chakwong/miniconda3/envs/bgs-pydsge-py38/lib/python3.8/site-packages/pydsge/gensys.py")
PYDSGE_TOOLS = Path("/home/chakwong/miniconda3/envs/bgs-pydsge-py38/lib/python3.8/site-packages/pydsge/tools.py")
OCCBIN_SOLVE = Path("/usr/lib/dynare/matlab/+occbin/solve_one_constraint.m")
OCCBIN_MKDATA = Path("/usr/lib/dynare/matlab/+occbin/mkdatap_anticipated_dyn.m")
OCCBIN_DEFAULTS = Path("/usr/lib/dynare/matlab/+occbin/set_default_options.m")

RESULT_JSON = RUN / "d320_pydsge_lag_state_timing_semantics_result.json"
MANIFEST_JSON = RUN / "d320_run_manifest.json"
STATE_TSV = RUN / "d320_pydsge_state_semantics.tsv"
PARENT_TSV = RUN / "d320_lag_parent_equation_sources.tsv"
OCCBIN_TSV = RUN / "d320_occbin_state_init_semantics.tsv"
TRANSITION_TSV = RUN / "d320_one_step_transition_probe.tsv"
PHASE_RESULT = PKG / "d320_phase_result.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d320.md"
NODE_CARD = NODE_DIR / "d320_node_001_pydsge_lag_state_timing_semantics.md"

UNRESOLVED_LAGS = ["w_lag", "c_r_lag", "i_lag", "Pi_lag", "i_f_lag", "cf_r_lag"]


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


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace") if path.exists() else ""


def write_tsv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def json_default(obj: Any) -> Any:
    if isinstance(obj, Path):
        return rel(obj)
    if isinstance(obj, np.integer):
        return int(obj)
    if isinstance(obj, np.floating):
        return float(obj)
    if isinstance(obj, np.bool_):
        return bool(obj)
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    return str(obj)


def finite_float(value: Any) -> float | str:
    try:
        v = float(value)
    except Exception:
        return str(value)
    if math.isnan(v):
        return "nan"
    if math.isinf(v):
        return "inf" if v > 0 else "-inf"
    return v


def strip_lag_suffix(name: str) -> str:
    return name[:-4] if name.endswith("_lag") else name


def git_commit() -> str:
    proc = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    return proc.stdout.strip() or "UNKNOWN"


def load_module(path: Path, name: str):
    import importlib.util

    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def setup_model() -> tuple[Any, np.ndarray, np.ndarray, np.ndarray]:
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    Path(os.environ["NUMBA_CACHE_DIR"]).mkdir(parents=True, exist_ok=True)
    d286 = load_module(D286_RUNNER, "d320_d286")
    mod, _loaded, _names, _raw = d286.setup_active_lambda_nonlinear()
    z = np.load(D286_NPZ)
    pars = np.asarray(z["pars"], dtype=float)
    init = np.asarray(z["init"], dtype=float)
    resid = np.asarray(z["resid"], dtype=float)
    mod.set_par(pars[0], l_max=3, k_max=16)
    return mod, init, resid, pars


def line_hits(path: Path, patterns: list[str]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    text = read(path)
    for lineno, line in enumerate(text.splitlines(), start=1):
        for pattern in patterns:
            if pattern in line:
                rows.append({"source_file": rel(path), "line": lineno, "pattern": pattern, "text": line.strip()})
                break
    return rows


def source_excerpt_rows() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    rows.extend(line_hits(PYDSGE_GENSYS, ["create auxiliry vars for those both in A & C", 'v + "_lag"', "self.svv", "self.cvv", "self.vv = np.hstack"]))
    rows.extend(line_hits(PYDSGE_TOOLS, ["full state in y-space", "state[-dimq + dimeps :]", "newstate = (q, pobs)", "np.hstack((pobs, q))"]))
    rows.extend(line_hits(OCCBIN_SOLVE, ["endo_init = opts_simul_.endo_init", "initial condition for state variables", "mkdatap_anticipated_dyn", "endo_init = zdatalinear_"]))
    rows.extend(line_hits(OCCBIN_MKDATA, ["init=zeros", "history(:,1) = init", "history(:,irfpos+1)", "zdata = history(:,2:end)'"]))
    rows.extend(line_hits(OCCBIN_DEFAULTS, ["options_occbin_.simul.endo_init=zeros"]))
    return rows


def active_yaml() -> Path:
    return D281_YAML if D281_YAML.exists() else D279_YAML


def parent_equation_rows(yaml_path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    text = read(yaml_path)
    for parent_lag in UNRESOLVED_LAGS:
        parent = strip_lag_suffix(parent_lag)
        patterns = [f"{parent}(-1)", f"{parent}(+1)", f"{parent}(1)"]
        for lineno, line in enumerate(text.splitlines(), start=1):
            stripped = line.strip()
            if parent in stripped and any(pattern in stripped for pattern in patterns):
                rows.append(
                    {
                        "lag_state": parent_lag,
                        "parent_variable": parent,
                        "source_file": rel(yaml_path),
                        "line": lineno,
                        "has_parent_lag": f"{parent}(-1)" in stripped,
                        "has_parent_lead_plus": f"{parent}(+1)" in stripped,
                        "has_parent_lead_plain": f"{parent}(1)" in stripped,
                        "equation_text": stripped,
                    }
                )
    return rows


def d319_mapping_status() -> dict[str, str]:
    out: dict[str, str] = {}
    if not D319_MAPPING.exists():
        return out
    with D319_MAPPING.open("r", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            if row.get("mapping_mode") == "lag_aware" and row.get("pydsge_name"):
                out[row["pydsge_name"]] = row.get("mapping_status", "")
    return out


def state_rows(mod: Any, init: np.ndarray, one_step: np.ndarray) -> list[dict[str, Any]]:
    vv = [str(x) for x in mod.vv]
    cvv = {str(x) for x in mod.cvv}
    svv = {str(x) for x in mod.svv}
    q_start = int(mod.dimx - (mod.dimq - mod.dimeps))
    mapping_status = d319_mapping_status()
    rows: list[dict[str, Any]] = []
    for idx, name in enumerate(vv):
        parent = strip_lag_suffix(name) if name.endswith("_lag") else ""
        parent_idx = vv.index(parent) if parent in vv else ""
        rows.append(
            {
                "pydsge_index_0based": idx,
                "pydsge_name": name,
                "is_unresolved_d319_lag": name in UNRESOLVED_LAGS,
                "parent_variable": parent,
                "parent_index_0based": parent_idx,
                "in_cvv": name in cvv,
                "in_svv": name in svv,
                "in_transition_input_slice": idx >= q_start,
                "transition_input_slice_start_index": q_start,
                "d319_lag_aware_mapping_status": mapping_status.get(name, ""),
                "init_value": finite_float(init[0, idx]),
                "one_step_zero_shock_value": finite_float(one_step[idx]),
                "parent_init_value": finite_float(init[0, parent_idx]) if isinstance(parent_idx, int) else "",
                "parent_one_step_zero_shock_value": finite_float(one_step[parent_idx]) if isinstance(parent_idx, int) else "",
                "lag_equals_parent_init_after_one_step": bool(abs(float(one_step[idx]) - float(init[0, parent_idx])) < 1e-8) if isinstance(parent_idx, int) else "",
            }
        )
    return rows


def transition_rows(mod: Any, init: np.ndarray, resid: np.ndarray, one_step: np.ndarray) -> list[dict[str, Any]]:
    vv = [str(x) for x in mod.vv]
    rows: list[dict[str, Any]] = []
    for lag_name in UNRESOLVED_LAGS:
        parent = strip_lag_suffix(lag_name)
        lag_idx = vv.index(lag_name)
        parent_idx = vv.index(parent)
        rows.append(
            {
                "lag_state": lag_name,
                "parent_variable": parent,
                "init_lag": finite_float(init[0, lag_idx]),
                "init_parent": finite_float(init[0, parent_idx]),
                "one_step_lag": finite_float(one_step[lag_idx]),
                "one_step_parent": finite_float(one_step[parent_idx]),
                "first_residual_norm": finite_float(np.linalg.norm(resid[0, 0])),
                "one_step_lag_minus_init_parent": finite_float(float(one_step[lag_idx]) - float(init[0, parent_idx])),
                "one_step_lag_minus_init_lag": finite_float(float(one_step[lag_idx]) - float(init[0, lag_idx])),
                "diagnostic_interpretation": "lag_state_updates_to_parent_memory_if_first_difference_near_zero",
            }
        )
    return rows


def generated_aux_rows() -> list[dict[str, Any]]:
    text = read(D319_DRIVER)
    rows: list[dict[str, Any]] = []
    aux_pairs = re.findall(r"M_\.endo_names\((\d+)\) = \{'(AUX_[^']+)'\};", text)
    for idx, name in aux_pairs:
        rows.append({"source_file": rel(D319_DRIVER), "dynare_index_1based": int(idx), "aux_name": name})
    return rows


def write_records(result: dict[str, Any]) -> None:
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    verdict = result.get("verdict", "UNKNOWN")
    if verdict == "D320_PYDSGE_LAG_STATE_SEMANTICS_DEEPER_HARNESS_REQUIRED":
        bottom = (
            "D320 classifies the six unresolved D319 `_lag` states as pydsge-generated "
            "state-space memory for variables that appear with both leads and lags. They live in "
            "`svv` and the transition input slice, so a one-vector Dynare `endo_init` injection is "
            "not an accepted same-object mapping. The exact-OBC gate remains blocked pending a "
            "deeper state-space/history matching harness."
        )
    else:
        bottom = f"D320 ended with `{verdict}`; see the result JSON for the exact blocker."
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D320 Phase Result: pydsge Lag-State Timing Semantics",
                "",
                f"Verdict: `{verdict}`",
                "",
                bottom,
                "",
                f"State semantics: `{rel(STATE_TSV)}`.",
                f"Parent equations: `{rel(PARENT_TSV)}`.",
                f"OccBin source semantics: `{rel(OCCBIN_TSV)}`.",
                f"One-step transition probe: `{rel(TRANSITION_TSV)}`.",
                "",
                "Nonclaims: no final BGS replication, no paper-error claim, no structural QE/CBL effect-size validation, no proof of pydsge-Dynare exact OBC equivalence, and no posterior/convergence claim.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text("# Senior-PI Readout: D320\n\n" + bottom + "\n", encoding="utf-8")
    NODE_CARD.write_text(
        "# D320 Node 001: pydsge Lag-State Timing Semantics\n\n"
        f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    for path in [OUTPUT, NODE_DIR, RUN / "mplconfig", RUN / "numba_cache"]:
        path.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D320",
        "objective": "classify pydsge lag-state timing semantics after D319",
        "plan": rel(PLAN),
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "platform": platform.platform(),
        "nonclaims": [
            "no_final_bgs_replication",
            "no_paper_error_claim",
            "no_structural_qe_cbl_effect_size_validation",
            "no_pydsge_dynare_exact_obc_equivalence",
            "no_posterior_convergence_claim",
        ],
    }
    try:
        required = [PLAN, D286_RUNNER, D286_NPZ, D319_MAPPING, D319_SUMMARY, PYDSGE_GENSYS, PYDSGE_TOOLS, OCCBIN_SOLVE, OCCBIN_MKDATA, OCCBIN_DEFAULTS]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            result["verdict"] = "D320_BLOCKED_MISSING_INPUTS"
            result["missing_inputs"] = missing
            return 1
        mod, init, resid, _pars = setup_model()
        one_step, (l_val, k_val), flag = mod.t_func(init[0], np.zeros(int(mod.dimeps)), return_k=True, linear=False)
        one_step = np.asarray(one_step, dtype=float)

        states = state_rows(mod, init, one_step)
        parents = parent_equation_rows(active_yaml())
        occbin_rows = source_excerpt_rows()
        transitions = transition_rows(mod, init, resid, one_step)
        aux_rows = generated_aux_rows()

        write_tsv(
            STATE_TSV,
            states,
            [
                "pydsge_index_0based",
                "pydsge_name",
                "is_unresolved_d319_lag",
                "parent_variable",
                "parent_index_0based",
                "in_cvv",
                "in_svv",
                "in_transition_input_slice",
                "transition_input_slice_start_index",
                "d319_lag_aware_mapping_status",
                "init_value",
                "one_step_zero_shock_value",
                "parent_init_value",
                "parent_one_step_zero_shock_value",
                "lag_equals_parent_init_after_one_step",
            ],
        )
        write_tsv(PARENT_TSV, parents, ["lag_state", "parent_variable", "source_file", "line", "has_parent_lag", "has_parent_lead_plus", "has_parent_lead_plain", "equation_text"])
        write_tsv(OCCBIN_TSV, occbin_rows, ["source_file", "line", "pattern", "text"])
        write_tsv(TRANSITION_TSV, transitions, ["lag_state", "parent_variable", "init_lag", "init_parent", "one_step_lag", "one_step_parent", "first_residual_norm", "one_step_lag_minus_init_parent", "one_step_lag_minus_init_lag", "diagnostic_interpretation"])

        unresolved_state_rows = [row for row in states if row["is_unresolved_d319_lag"]]
        all_in_svv = all(bool(row["in_svv"]) for row in unresolved_state_rows)
        all_in_q_slice = all(bool(row["in_transition_input_slice"]) for row in unresolved_state_rows)
        all_parent_sources = all(any(row["lag_state"] == lag for row in parents) for lag in UNRESOLVED_LAGS)
        all_memory_updates = all(bool(row["lag_equals_parent_init_after_one_step"]) for row in unresolved_state_rows)
        verdict = (
            "D320_PYDSGE_LAG_STATE_SEMANTICS_DEEPER_HARNESS_REQUIRED"
            if all_in_svv and all_in_q_slice and all_parent_sources
            else "D320_PYDSGE_LAG_STATE_SEMANTICS_INCOMPLETE_SOURCE_CLASSIFICATION"
        )
        result.update(
            {
                "verdict": verdict,
                "blocker": "exact same-object comparator remains blocked pending deeper pydsge-y-space to Dynare-history matching harness" if verdict.endswith("REQUIRED") else "source classification incomplete",
                "pydsge_dims": {"dimx": int(mod.dimx), "dimp": int(mod.dimp), "dimq": int(mod.dimq), "dimeps": int(mod.dimeps), "transition_input_slice_start_index": int(mod.dimx - (mod.dimq - mod.dimeps))},
                "unresolved_lag_states": UNRESOLVED_LAGS,
                "unresolved_all_in_svv": bool(all_in_svv),
                "unresolved_all_in_transition_input_slice": bool(all_in_q_slice),
                "all_unresolved_parent_equations_found": bool(all_parent_sources),
                "one_step_all_unresolved_lags_update_to_parent_init": bool(all_memory_updates),
                "one_step_lk": [int(l_val), int(k_val)],
                "one_step_flag": int(flag) if isinstance(flag, (np.integer, int, bool, np.bool_)) else int(bool(flag)),
                "active_yaml": rel(active_yaml()),
                "active_yaml_sha256": sha256(active_yaml()) if active_yaml().exists() else "",
                "d319_mapping": rel(D319_MAPPING),
                "d319_summary": rel(D319_SUMMARY),
                "generated_dynare_auxiliaries": aux_rows,
                "state_tsv": rel(STATE_TSV),
                "parent_tsv": rel(PARENT_TSV),
                "occbin_tsv": rel(OCCBIN_TSV),
                "transition_tsv": rel(TRANSITION_TSV),
                "run_seconds": round(time.time() - started, 3),
            }
        )
        return 0 if verdict.endswith("REQUIRED") else 1
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D320_RUNTIME_EXCEPTION"
        result["blocker"] = f"{type(exc).__name__}:{exc}"
        result["run_seconds"] = round(time.time() - started, 3)
        raise
    finally:
        result.setdefault("run_seconds", round(time.time() - started, 3))
        MANIFEST_JSON.write_text(
            json.dumps(
                {
                    "phase": "D320",
                    "git_commit": result.get("git_commit"),
                    "plan": rel(PLAN),
                    "python_executable": sys.executable,
                    "python_prefix": sys.prefix,
                    "platform": platform.platform(),
                },
                indent=2,
                sort_keys=True,
            )
            + "\n",
            encoding="utf-8",
        )
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_records(result)


if __name__ == "__main__":
    raise SystemExit(main())

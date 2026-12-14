#!/usr/bin/env python3
"""D279 paper-shadow active-lambda bounded runtime preflight."""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import math
import os
import platform
import re
import shutil
import subprocess
import sys
import time
import traceback
from pathlib import Path
from typing import Any

import numpy as np
import scipy.io as sio


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"
NODE_DIR = PKG / "node_cards"

D139A = BASE / "bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28"
D139A_SCRIPT = D139A / "run/d139a_same_surface_replication_gate.py"
D246 = BASE / "bgs_d246_paper_shadow_omission_bounded_runtime_preflight_2026_06_30"
D246_YAML = D246 / "local_inputs/bgs_rnk_exo_l68a_d246_paper_shadow_omission.yaml"
D246_DATA = D246 / "local_inputs/BGS_est_data_d246_b16.csv"
D246_MODE = D246 / "local_inputs/d246_paper_shadow_mode.mat"
D246_MOD = D246 / "local_inputs/d246_paper_shadow_omission_runtime.mod"
D246_RESULT = D246 / "run/d246_runtime_preflight_result.json"
D278_RESULT = BASE / "bgs_d278_active_cbl_prior_support_derivation_contract_2026_07_01/run/d278_active_cbl_prior_support_contract_result.json"

PLAN = ROOT / "docs/plans/bgs_d279_paper_shadow_active_lambda_runtime_preflight_plan_2026_07_01.md"
LOCAL_YAML = LOCAL / "bgs_rnk_exo_l68a_d279_paper_shadow_active_lambda.yaml"
LOCAL_DATA = LOCAL / "BGS_est_data_d279_b16.csv"
LOCAL_MODE = LOCAL / "d279_paper_shadow_active_lambda_mode.mat"
LOCAL_MOD = LOCAL / "d279_paper_shadow_active_lambda_runtime.mod"

RESULT_JSON = RUN / "d279_paper_shadow_active_lambda_result.json"
MANIFEST_TSV = RUN / "d279_artifact_manifest.tsv"
VALIDATION_TSV = RUN / "d279_contract_validation.tsv"
PROFILE_TSV = RUN / "d279_lambda_profile.tsv"
PYDSGE_TSV = RUN / "d279_pydsge_component_accounting.tsv"
DYNA_TSV = RUN / "d279_dynare_replay_summary.tsv"
PHASE_RESULT = PKG / "d279_phase_result.md"
GAP_LEDGER = PKG / "d279_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d279.md"
NODE_CARD = NODE_DIR / "d279_node_001_paper_shadow_active_lambda.md"

LIKELIHOOD_RESIDUAL_TOL = 1.0
PROFILE_BOUNDARY_DELTA_TOL = 1.0
PROFILE_VALUES = [1e-6, 0.01, 0.05, 0.149, 0.5, 1.0, 2.0, 3.0]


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


def run_logged(cmd: list[str], label: str, timeout_seconds: int, cwd: Path) -> tuple[int, float]:
    LOGS.mkdir(parents=True, exist_ok=True)
    started = time.time()
    try:
        proc = subprocess.run(
            cmd,
            cwd=str(cwd),
            capture_output=True,
            text=True,
            timeout=timeout_seconds,
            check=False,
        )
        (LOGS / f"{label}_stdout.log").write_text(proc.stdout, encoding="utf-8")
        (LOGS / f"{label}_stderr.log").write_text(proc.stderr, encoding="utf-8")
        return proc.returncode, time.time() - started
    except subprocess.TimeoutExpired as exc:
        stdout = exc.stdout.decode() if isinstance(exc.stdout, bytes) else (exc.stdout or "")
        stderr = exc.stderr.decode() if isinstance(exc.stderr, bytes) else (exc.stderr or "")
        (LOGS / f"{label}_stdout.log").write_text(stdout, encoding="utf-8")
        (LOGS / f"{label}_stderr.log").write_text(stderr + "\nTIMEOUT_EXPIRED\n", encoding="utf-8")
        return 124, time.time() - started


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
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    return proc.stdout.strip() or "UNKNOWN"


def replace_exact(text: str, old: str, new: str, label: str) -> str:
    count = text.count(old)
    if count != 1:
        raise RuntimeError(f"{label}: expected exactly one occurrence, found {count}")
    return text.replace(old, new)


def patch_yaml_active_lambda(text: str) -> str:
    if "lamb_cbl: [gamma,3.0,3.0]" in text:
        return text
    anchor = "    theta   : [beta,0.95,0.05]\n"
    addition = "    lamb_cbl: [gamma,3.0,3.0] # D279 restores source active-lambda prior on D246 paper-shadow equations\n"
    return replace_exact(text, anchor, anchor + addition, "YAML active lamb_cbl prior anchor")


def patch_mod_active_lambda(text: str) -> str:
    text = text.replace(
        "// D56F diagnostic freeze: removed from estimated_params: lamb_cbl,3.0,0.1,20,GAMMA_PDF,3.0,3.0;",
        "lamb_cbl,0.149,0.1,20,GAMMA_PDF,3.0,3.0; // D279 restores source gamma prior on D246 paper-shadow equations",
    )
    text = text.replace(
        "estimation(mode_file='d246_paper_shadow_mode', datafile='BGS_est_data_d246_b16'",
        "estimation(mode_file='d279_paper_shadow_active_lambda_mode', datafile='BGS_est_data_d279_b16'",
    )
    header = (
        "// D279 package-local bounded runtime preflight.\n"
        "// Built from D246 paper-shadow equations with source lamb_cbl prior restored.\n"
        "// Bounded command: mode_compute=0, mh_replic=0, cova_compute=0.\n"
        "// No posterior, final-BGS, OBC, effect-size, or paper-error claim.\n"
    )
    return header + text


def dynare_estimated_entries(text: str) -> list[tuple[str, str]]:
    match = re.search(r"estimated_params\s*;(.*?)end\s*;", text, re.S)
    if not match:
        return []
    rows: list[tuple[str, str]] = []
    for raw in match.group(1).splitlines():
        line = raw.strip()
        if not line or line.startswith("//"):
            continue
        line = line.rstrip(";")
        parts = [part.strip() for part in line.split(",")]
        if len(parts) < 7:
            continue
        if parts[0].split(None, 1)[0] == "stderr" and len(parts[0].split(None, 1)) == 2:
            mode_name = parts[0].split(None, 1)[1]
            shock_name = mode_name[2:] if mode_name.startswith("e_") else mode_name
            rows.append((mode_name, "sig_" + shock_name))
        else:
            rows.append((parts[0], parts[0]))
    return rows


def dynare_estimated_names(text: str) -> list[str]:
    return [raw_name for _mode_name, raw_name in dynare_estimated_entries(text)]


def write_active_mode_file(prior_names: list[str], raw: np.ndarray, mod_text: str) -> None:
    template = sio.loadmat(D246_MODE)
    raw_by_name = {name: float(raw[idx]) for idx, name in enumerate(prior_names)}
    entries = dynare_estimated_entries(mod_text)
    missing = [raw_name for _mode_name, raw_name in entries if raw_name not in raw_by_name]
    if missing:
        raise RuntimeError(f"mode cannot map Dynare estimated names to pydsge raw vector: {missing}")
    arr = np.empty((len(entries), 1), dtype=object)
    values = []
    for idx, (mode_name, raw_name) in enumerate(entries):
        arr[idx, 0] = mode_name
        values.append(raw_by_name[raw_name])
    out = {
        "parameter_names": arr,
        "xparam1": np.asarray(values, dtype=float).reshape(-1, 1),
        "hh": np.eye(len(values)),
        "fval": np.asarray([[np.nan]]),
    }
    sio.savemat(LOCAL_MODE, out)


def build_runtime_inputs() -> dict[str, Any]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    shutil.copy2(D246_DATA, LOCAL_DATA)
    yaml_text = patch_yaml_active_lambda(D246_YAML.read_text(encoding="utf-8"))
    LOCAL_YAML.write_text(yaml_text, encoding="utf-8")
    mod_text = patch_mod_active_lambda(D246_MOD.read_text(encoding="utf-8"))
    LOCAL_MOD.write_text(mod_text, encoding="utf-8")
    artifacts = [LOCAL_YAML, LOCAL_DATA, LOCAL_MOD, PLAN, D246_RESULT, D278_RESULT]
    rows = [
        {
            "artifact": path.name,
            "path": rel(path),
            "exists": path.exists(),
            "sha256": sha256(path) if path.exists() else "",
            "bytes": path.stat().st_size if path.exists() else 0,
        }
        for path in artifacts
    ]
    write_tsv(MANIFEST_TSV, rows, ["artifact", "path", "exists", "sha256", "bytes"])
    return {"artifact_rows": rows}


def validate_contract() -> dict[str, Any]:
    yaml = LOCAL_YAML.read_text(encoding="utf-8") if LOCAL_YAML.exists() else ""
    mod = LOCAL_MOD.read_text(encoding="utf-8") if LOCAL_MOD.exists() else ""
    names = dynare_estimated_names(mod)
    checks = {
        "yaml_paper_shadow_incentive": "lamb_cbl*cbl" in yaml and "(lamb_cbl+NU_CBL)*cbl" not in yaml,
        "yaml_nucbl_zeroed": "NU_CBL  : 0 # D245" in yaml,
        "yaml_active_lamb_cbl_prior_restored": "lamb_cbl: [gamma,3.0,3.0]" in yaml,
        "mod_paper_shadow_incentive": "+ lamb_cbl*cbl;" in mod and "(lamb_cbl+DYN_NU_CBL)*cbl" not in mod,
        "mod_global_nucbl_zeroed": "NU_CBL = 0; // D246" in mod,
        "mod_dyn_nucbl_zeroed": "DYN_NU_CBL = 0; // D246" in mod,
        "mod_active_lamb_cbl_prior_restored": "lamb_cbl,0.149,0.1,20,GAMMA_PDF,3.0,3.0" in mod,
        "mod_lamb_cbl_estimated_once": names.count("lamb_cbl") == 1,
        "bounded_runtime_no_mcmc": "mh_replic=0" in mod,
        "bounded_runtime_no_optimizer": "mode_compute=0" in mod,
        "d279_mode_reference": "d279_paper_shadow_active_lambda_mode" in mod,
        "d279_data_reference": "BGS_est_data_d279_b16" in mod,
    }
    rows = [{"check": name, "status": "PASS" if ok else "FAIL"} for name, ok in checks.items()]
    write_tsv(VALIDATION_TSV, rows, ["check", "status"])
    failed = [name for name, ok in checks.items() if not ok]
    return {"failed_contract_checks": failed, "contract_pass": not failed, "dynare_estimated_count": len(names)}


def mode_vector_from_names(d139a: Any, prior_names: list[str]) -> np.ndarray:
    names, values = d139a.mode_names_values(D246_MODE)
    mapped = {d139a.SHOCK_NAME_MAP.get(name, name): float(value) for name, value in zip(names, values)}
    mapped["lamb_cbl"] = 0.149
    missing = [name for name in prior_names if name not in mapped]
    if missing:
        raise RuntimeError(f"mode vector missing pydsge prior names: {missing}")
    return np.asarray([mapped[name] for name in prior_names], dtype=float)


def run_pydsge_preflight() -> tuple[dict[str, Any], list[str], np.ndarray]:
    d139a = load_module(D139A_SCRIPT, "d279_d139a")
    d139a.LOCAL_YAML = LOCAL_YAML
    d139a.LOCAL_DATA = LOCAL_DATA
    d139a.LOCAL_MODE = LOCAL_MODE
    d139a.RUN = RUN
    d139a.LOGS = LOGS
    d139a.LOCAL = LOCAL
    mod, loaded, prior_names, _d91 = d139a.setup_pydsge_model()
    raw = mode_vector_from_names(d139a, prior_names)
    write_active_mode_file(prior_names, raw, LOCAL_MOD.read_text(encoding="utf-8"))
    lprior = float(mod.lprior(raw))
    llike = float(mod.llike(raw, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
    lprob = float(mod.lprob(raw, linear=True, verbose=False, lprob_seed="set"))
    row = {
        "label": "d279_paper_shadow_active_lambda_mode",
        "loaded_rows": int(getattr(loaded, "shape", [0])[0]),
        "prior_dimension": len(prior_names),
        "lamb_cbl": float(raw[prior_names.index("lamb_cbl")]),
        "pydsge_lprior": lprior,
        "pydsge_llike": llike,
        "pydsge_raw_lprob": lprob,
        "components_finite": bool(np.isfinite([lprior, llike, lprob]).all()),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
    }
    write_tsv(
        PYDSGE_TSV,
        [row],
        [
            "label",
            "loaded_rows",
            "prior_dimension",
            "lamb_cbl",
            "pydsge_lprior",
            "pydsge_llike",
            "pydsge_raw_lprob",
            "components_finite",
            "python_executable",
            "python_prefix",
        ],
    )
    profile_rows: list[dict[str, Any]] = []
    idx = prior_names.index("lamb_cbl")
    for value in PROFILE_VALUES:
        probe = raw.copy()
        probe[idx] = value
        try:
            p_lprior = float(mod.lprior(probe))
            p_llike = float(mod.llike(probe, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
            p_lprob = float(mod.lprob(probe, linear=True, verbose=False, lprob_seed="set"))
            err = ""
        except Exception as exc:  # noqa: BLE001
            p_lprior = math.nan
            p_llike = math.nan
            p_lprob = math.nan
            err = f"{type(exc).__name__}: {exc}"
        profile_rows.append(
            {
                "lamb_cbl": value,
                "pydsge_lprior": p_lprior,
                "pydsge_llike": p_llike,
                "pydsge_raw_lprob": p_lprob,
                "finite": bool(np.isfinite([p_lprior, p_llike, p_lprob]).all()),
                "error": err,
            }
        )
    finite = [row for row in profile_rows if row["finite"]]
    best = max(finite, key=lambda row: row["pydsge_raw_lprob"]) if finite else None
    fixed = next((row for row in profile_rows if abs(row["lamb_cbl"] - 0.149) < 1e-12), None)
    boundary = profile_rows[0]
    for rowp in profile_rows:
        rowp["best_profile_lamb_cbl"] = best["lamb_cbl"] if best else math.nan
        rowp["delta_vs_fixed_low"] = (
            rowp["pydsge_raw_lprob"] - fixed["pydsge_raw_lprob"]
            if rowp["finite"] and fixed and fixed["finite"]
            else math.nan
        )
    write_tsv(
        PROFILE_TSV,
        profile_rows,
        [
            "lamb_cbl",
            "pydsge_lprior",
            "pydsge_llike",
            "pydsge_raw_lprob",
            "finite",
            "delta_vs_fixed_low",
            "best_profile_lamb_cbl",
            "error",
        ],
    )
    row["profile_best_lamb_cbl"] = best["lamb_cbl"] if best else math.nan
    row["profile_boundary_delta_vs_fixed_low"] = (
        boundary["pydsge_raw_lprob"] - fixed["pydsge_raw_lprob"]
        if boundary["finite"] and fixed and fixed["finite"]
        else math.nan
    )
    row["profile_all_finite"] = all(rowp["finite"] for rowp in profile_rows)
    return row, prior_names, raw


def parse_initial_value(*paths: Path) -> float:
    chunks: list[str] = []
    for path in paths:
        if path.exists():
            chunks.append(path.read_text(encoding="utf-8", errors="replace"))
    text = "\n".join(chunks)
    match = re.search(r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)", text)
    return float(match.group(1)) if match else math.nan


def run_prior_probe(label: str) -> dict[str, Any]:
    prior_def = LOCAL / label / "prior" / "definition.mat"
    if not prior_def.exists():
        return {"prior_probe_status": "SKIPPED_MISSING_PRIOR_DEFINITION", "dynare_prior": math.nan}
    code = (
        "addpath('/usr/lib/dynare/matlab'); "
        f"r=load('{prior_def}'); b=r.bayestopt_; "
        f"m=load('{LOCAL_MODE}'); "
        "priordens(m.xparam1(:),b.pshape(:),b.p6(:),b.p7(:),b.p3(:),b.p4(:),1); "
        "[lp,dl,d2,info]=priordens(m.xparam1(:),b.pshape(:),b.p6(:),b.p7(:),b.p3(:),b.p4(:)); "
        "fprintf('D279_PRIOR_DIM %d\\n', length(b.pshape(:))); "
        "fprintf('D279_PRIOR_LOGDENSITY %.15g\\n', lp); "
        "fprintf('D279_PRIOR_INFO %.15g\\n', info);"
    )
    rc, seconds = run_logged(["timeout", "120", "octave", "--no-gui", "--quiet", "--eval", code], f"{label}_prior_probe", 150, ROOT)
    stdout = (LOGS / f"{label}_prior_probe_stdout.log").read_text(encoding="utf-8", errors="replace")
    prior = math.nan
    dim = math.nan
    info = math.nan
    for line in stdout.splitlines():
        if line.startswith("D279_PRIOR_DIM"):
            dim = int(line.split()[-1])
        elif line.startswith("D279_PRIOR_LOGDENSITY"):
            prior = float(line.split()[-1])
        elif line.startswith("D279_PRIOR_INFO"):
            info = float(line.split()[-1])
    return {
        "prior_probe_status": "OK" if rc == 0 and math.isfinite(prior) else "FAILED",
        "prior_probe_returncode": rc,
        "prior_probe_seconds": round(seconds, 3),
        "dynare_prior_dim": dim,
        "dynare_prior": prior,
        "dynare_prior_info": info,
    }


def run_dynare_preflight(pydsge_row: dict[str, Any]) -> dict[str, Any]:
    label = LOCAL_MOD.stem
    parser_rc, parser_seconds = run_logged(
        ["/usr/bin/dynare-preprocessor", LOCAL_MOD.name, "onlyjson", "json=parse", "notime"],
        f"{label}_parser",
        90,
        LOCAL,
    )
    row: dict[str, Any] = {
        "label": label,
        "parser_returncode": parser_rc,
        "parser_seconds": round(parser_seconds, 3),
        "dynare_returncode": "SKIPPED",
        "dynare_seconds": "SKIPPED",
        "dynare_objective": math.nan,
        "dynare_prior": math.nan,
        "dynare_implied_likelihood": math.nan,
        "pydsge_llike": pydsge_row.get("pydsge_llike", math.nan),
        "pydsge_minus_dynare_likelihood": math.nan,
        "abs_likelihood_residual": math.nan,
    }
    if parser_rc == 0:
        rc, seconds = run_logged(
            [
                "octave",
                "--no-gui",
                "--quiet",
                "--eval",
                (
                    "setenv('XDG_RUNTIME_DIR','/tmp/d279-paper-shadow-active-lambda'); "
                    "addpath('/usr/lib/dynare/matlab'); "
                    f"dynare {LOCAL_MOD.name} noclearall nograph nointeractive"
                ),
            ],
            f"{label}_dynare",
            420,
            LOCAL,
        )
        row["dynare_returncode"] = rc
        row["dynare_seconds"] = round(seconds, 3)
        row["dynare_objective"] = parse_initial_value(
            LOCAL / f"{label}.log",
            LOGS / f"{label}_dynare_stdout.log",
            LOGS / f"{label}_dynare_stderr.log",
        )
        prior = run_prior_probe(label)
        row.update(prior)
        if math.isfinite(row["dynare_objective"]) and math.isfinite(row.get("dynare_prior", math.nan)):
            row["dynare_implied_likelihood"] = row["dynare_objective"] - row["dynare_prior"]
            row["pydsge_minus_dynare_likelihood"] = float(row["pydsge_llike"]) - float(row["dynare_implied_likelihood"])
            row["abs_likelihood_residual"] = abs(float(row["pydsge_minus_dynare_likelihood"]))
    write_tsv(
        DYNA_TSV,
        [row],
        [
            "label",
            "parser_returncode",
            "parser_seconds",
            "dynare_returncode",
            "dynare_seconds",
            "dynare_objective",
            "dynare_prior",
            "dynare_implied_likelihood",
            "pydsge_llike",
            "pydsge_minus_dynare_likelihood",
            "abs_likelihood_residual",
            "prior_probe_status",
            "prior_probe_returncode",
            "dynare_prior_dim",
            "dynare_prior_info",
        ],
    )
    return row


def classify(contract: dict[str, Any], pydsge_row: dict[str, Any] | None, dynare_row: dict[str, Any] | None, error: str | None) -> dict[str, Any]:
    if error is not None and not contract.get("contract_pass"):
        verdict = "D279_PAPER_SHADOW_ACTIVE_LAMBDA_PREFLIGHT_BLOCKED_IMPLEMENTATION"
        interpretation = f"D279 stopped before a valid runtime surface could be built: {error}"
        next_frontier = "repair package-local active-lambda artifact construction before any scientific interpretation"
    elif not contract.get("contract_pass"):
        verdict = "D279_PAPER_SHADOW_ACTIVE_LAMBDA_PREFLIGHT_BLOCKED_IMPLEMENTATION"
        interpretation = "D279 package-local active-lambda artifacts failed the contract validation."
        next_frontier = "repair D279 YAML/MOD/mode mapping while preserving D246 paper-shadow deltas"
    elif pydsge_row is None or not pydsge_row.get("components_finite"):
        verdict = "D279_PAPER_SHADOW_ACTIVE_LAMBDA_PREFLIGHT_BLOCKED_IMPLEMENTATION"
        interpretation = "D279 did not produce finite pydsge components at the fixed-low active-lambda point."
        next_frontier = "localize pydsge nonfinite component before Dynare or posterior work"
    elif not pydsge_row.get("profile_all_finite"):
        verdict = "D279_PAPER_SHADOW_ACTIVE_LAMBDA_PREFLIGHT_BLOCKED_BOUNDARY_OR_BRIDGE"
        interpretation = "D279 fixed-low pydsge components are finite, but the lambda profile contains nonfinite points."
        next_frontier = "classify the lambda support interval and boundary behavior before posterior work"
    elif float(pydsge_row.get("profile_boundary_delta_vs_fixed_low", math.nan)) > PROFILE_BOUNDARY_DELTA_TOL:
        verdict = "D279_PAPER_SHADOW_ACTIVE_LAMBDA_PREFLIGHT_BLOCKED_BOUNDARY_OR_BRIDGE"
        interpretation = "D279 lambda profile strongly prefers the smallest profiled boundary point over the fixed-low point."
        next_frontier = "write a boundary-aware prior/mass-at-zero posterior contract or keep D246 fixed-low as restricted surface"
    elif dynare_row is None or dynare_row.get("parser_returncode") != 0:
        verdict = "D279_PAPER_SHADOW_ACTIVE_LAMBDA_PREFLIGHT_BLOCKED_IMPLEMENTATION"
        interpretation = "D279 pydsge components passed, but Dynare parser failed."
        next_frontier = "repair D279 Dynare runtime-copy syntax"
    elif not math.isfinite(float(dynare_row.get("dynare_objective", math.nan))):
        verdict = "D279_PAPER_SHADOW_ACTIVE_LAMBDA_PREFLIGHT_BLOCKED_IMPLEMENTATION"
        interpretation = "D279 Dynare parser passed, but Dynare did not return a finite one-point objective."
        next_frontier = "repair D279 Dynare objective replay or mode-file mapping"
    elif not math.isfinite(float(dynare_row.get("abs_likelihood_residual", math.nan))):
        verdict = "D279_PAPER_SHADOW_ACTIVE_LAMBDA_PREFLIGHT_BLOCKED_IMPLEMENTATION"
        interpretation = "D279 did not complete Dynare prior/likelihood decomposition."
        next_frontier = "repair D279 Dynare prior probe"
    elif float(dynare_row["abs_likelihood_residual"]) > LIKELIHOOD_RESIDUAL_TOL:
        verdict = "D279_PAPER_SHADOW_ACTIVE_LAMBDA_PREFLIGHT_BLOCKED_BOUNDARY_OR_BRIDGE"
        interpretation = "D279 finite pydsge and Dynare quantities disagree beyond the inherited bridge tolerance."
        next_frontier = "audit active-lambda prior ordering, mode mapping, and measurement covariance"
    else:
        verdict = "D279_PAPER_SHADOW_ACTIVE_LAMBDA_PREFLIGHT_PASS_CANDIDATE_NOMINATED"
        interpretation = "D279 nominates an active-lambda paper-shadow candidate for a later bounded posterior/mechanics ladder."
        next_frontier = "run a bounded active-lambda posterior mechanics preflight only after preserving D279 nonclaims and OBC blockers"
    senior = (
        f"{interpretation} This is still not final scientific BGS replication. "
        "It only classifies whether the closest paper-shadow active-lambda surface is eligible for the next validation rung."
    )
    return {
        "verdict": verdict,
        "interpretation": interpretation,
        "next_frontier": next_frontier,
        "senior_pi_readout": senior,
        "gap_ledger_text": f"D279 verdict `{verdict}`. Final scientific replication remains blocked unless candidate-surface, posterior, OBC, effect-size, and robustness gates later pass.",
    }


def write_markdown(result: dict[str, Any]) -> None:
    verdict = result["verdict"]
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D279 Phase Result: Paper-Shadow Active-Lambda Runtime Preflight",
                "",
                "Date: 2026-07-01",
                "",
                f"Verdict: `{verdict}`",
                "",
                result["interpretation"],
                "",
                "Key diagnostics:",
                "",
                f"- pydsge/Dynare likelihood residual: `{result.get('abs_likelihood_residual', math.nan)}`",
                f"- profile best `lambda_CBL`: `{result.get('profile_best_lamb_cbl', math.nan)}`",
                f"- boundary log-probability delta versus fixed-low: `{result.get('profile_boundary_delta_vs_fixed_low', math.nan)}`",
                "",
                "Artifacts:",
                "",
                f"- pydsge accounting: `{rel(PYDSGE_TSV)}`",
                f"- lambda profile: `{rel(PROFILE_TSV)}`",
                f"- Dynare replay summary: `{rel(DYNA_TSV)}`",
                f"- contract validation: `{rel(VALIDATION_TSV)}`",
                f"- result JSON: `{rel(RESULT_JSON)}`",
                "",
                "Nonclaims: no posterior convergence, no final BGS truth, no exact OBC validation, no headline QE/CBL replication, and no paper-error claim.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D279 Gap Ledger Update\n\n"
        + result["gap_ledger_text"]
        + "\n\n"
        + f"Next frontier: `{result['next_frontier']}`.\n",
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text("# Senior-PI Readout: D279\n\n" + result["senior_pi_readout"] + "\n", encoding="utf-8")
    NODE_CARD.write_text(
        "# D279 Node 001: Paper-Shadow Active Lambda\n\n"
        "Hypothesis: D246 paper-shadow equations can support an active estimated `lambda_CBL` surface under the source gamma prior.\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Evidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    os.environ.setdefault("NUMBA_CACHE_DIR", str(RUN / "numba_cache"))
    os.environ.setdefault("XDG_CACHE_HOME", str(RUN / "xdg_cache"))
    for key in ["MPLCONFIGDIR", "NUMBA_CACHE_DIR", "XDG_CACHE_HOME"]:
        Path(os.environ[key]).mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D279",
        "objective": "bounded preflight for D246 paper-shadow equations with source active lambda prior restored",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": [
            "no_posterior_convergence",
            "no_final_bgs_truth",
            "no_exact_obc_validation",
            "no_headline_qe_cbl_replication",
            "no_paper_error_claim",
        ],
    }
    pydsge_row: dict[str, Any] | None = None
    dynare_row: dict[str, Any] | None = None
    error: str | None = None
    contract: dict[str, Any] = {"contract_pass": False}
    try:
        required = [PLAN, D139A_SCRIPT, D246_YAML, D246_DATA, D246_MODE, D246_MOD, D246_RESULT, D278_RESULT]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            raise RuntimeError(f"missing required inputs: {missing}")
        result.update(build_runtime_inputs())
        contract = validate_contract()
        result.update(contract)
        if contract["contract_pass"]:
            pydsge_row, _prior_names, _raw = run_pydsge_preflight()
            result["profile_best_lamb_cbl"] = pydsge_row.get("profile_best_lamb_cbl", math.nan)
            result["profile_boundary_delta_vs_fixed_low"] = pydsge_row.get("profile_boundary_delta_vs_fixed_low", math.nan)
            if pydsge_row.get("components_finite"):
                dynare_row = run_dynare_preflight(pydsge_row)
    except Exception as exc:  # noqa: BLE001
        error = f"{type(exc).__name__}: {exc}"
        result["traceback_tail"] = traceback.format_exc().splitlines()[-60:]
    classification = classify(contract, pydsge_row, dynare_row, error)
    result.update(classification)
    if pydsge_row:
        result["pydsge_row"] = pydsge_row
    if dynare_row:
        result["dynare_row"] = dynare_row
        result["abs_likelihood_residual"] = dynare_row.get("abs_likelihood_residual", math.nan)
    if error:
        result["error"] = error
    result["elapsed_seconds"] = round(time.time() - started, 6)
    RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
    write_markdown(result)
    print(json.dumps(result, indent=2, sort_keys=True, default=json_default))
    return 0 if result["verdict"].endswith("NOMINATED") else 1


if __name__ == "__main__":
    raise SystemExit(main())

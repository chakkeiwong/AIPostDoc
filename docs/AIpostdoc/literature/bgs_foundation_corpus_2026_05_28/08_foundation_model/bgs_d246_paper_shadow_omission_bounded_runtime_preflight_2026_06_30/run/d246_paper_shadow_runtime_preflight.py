#!/usr/bin/env python3
"""D246 bounded runtime preflight for the D245 paper-shadow candidate."""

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


ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model"
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"
NODE_DIR = PKG / "node_cards"

D139A = BASE / "bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28"
D245 = BASE / "bgs_d245_paper_shadow_omission_code_paper_reconciliation_preflight_2026_06_30"
D139A_SCRIPT = D139A / "run/d139a_same_surface_replication_gate.py"
D139A_RUNTIME_MOD = D139A / "local_inputs/d139a_m.mod"
D245_YAML = D245 / "local_inputs/bgs_rnk_exo_l68a_d245_paper_shadow_omission.yaml"
D245_DATA = D245 / "local_inputs/BGS_est_data_d245_b16.csv"
D245_MODE = D245 / "local_inputs/d245_b16_dynare_mode.mat"
D245_VALIDATOR = D245 / "run/validate_d245_preflight.py"

PLAN = ROOT / "docs/plans/bgs_d246_paper_shadow_omission_bounded_runtime_preflight_plan_2026_06_30.md"
LOCAL_YAML = LOCAL / "bgs_rnk_exo_l68a_d246_paper_shadow_omission.yaml"
LOCAL_DATA = LOCAL / "BGS_est_data_d246_b16.csv"
LOCAL_MODE = LOCAL / "d246_paper_shadow_mode.mat"
LOCAL_MOD = LOCAL / "d246_paper_shadow_omission_runtime.mod"

RESULT_JSON = RUN / "d246_runtime_preflight_result.json"
MANIFEST_TSV = RUN / "d246_artifact_manifest.tsv"
VALIDATION_TSV = RUN / "d246_contract_validation.tsv"
PYDSGE_TSV = RUN / "d246_pydsge_component_accounting.tsv"
DYNA_TSV = RUN / "d246_dynare_replay_summary.tsv"
PHASE_RESULT = PKG / "d246_phase_result.md"
GAP_LEDGER = PKG / "d246_gap_ledger_update.md"
SENIOR_READOUT = PKG / "senior_pi_readout_d246.md"
NODE_CARD = NODE_DIR / "d246_node_001_paper_shadow_runtime_preflight.md"

PY38 = Path("/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python")
LIKELIHOOD_RESIDUAL_TOL = 1.0

MOD_GLOBAL_NUCBL_OLD = "NU_CBL = betabar*theta*rho_cbl*(MU*lamb_cbl+OM*R)/(1-betabar*theta*rho_cbl*(1+MU));"
MOD_GLOBAL_NUCBL_NEW = "NU_CBL = 0; // D246 paper-shadow runtime preflight: CBL shadow non-propagating"
MOD_DYN_NUCBL_OLD = "DYN_NU_CBL = DYN_betabar*theta*rho_cbl*(DYN_MU*lamb_cbl+DYN_OM*DYN_R)/(1-DYN_betabar*theta*rho_cbl*(1+DYN_MU));"
MOD_DYN_NUCBL_NEW = "DYN_NU_CBL = 0; // D246 paper-shadow runtime preflight: CBL shadow non-propagating"
MOD_INCENTIVE_OLD = "+ (lamb_cbl+DYN_NU_CBL)*cbl;"
MOD_INCENTIVE_NEW = "+ lamb_cbl*cbl;"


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


def patch_estimation_command(text: str) -> str:
    match = re.search(r"estimation\s*\((.*?)\)\s*;", text, flags=re.S)
    if not match:
        raise RuntimeError("runtime estimation command not found in D139A bridge")
    body = match.group(1)
    replacements = {
        "mode_file": "'d246_paper_shadow_mode'",
        "datafile": "'BGS_est_data_d246_b16'",
        "first_obs": "2",
        "nobs": "186",
        "mode_compute": "0",
        "mh_replic": "0",
        "mh_nblocks": "1",
        "mh_drop": "0",
        "cova_compute": "0",
        "lik_init": "1",
        "prefilter": "0",
        "sub_draws": "0",
    }
    for key, value in replacements.items():
        if re.search(rf"{key}\s*=", body):
            body = re.sub(rf"{key}\s*=\s*[^,\)]+", f"{key}={value}", body)
        else:
            body = body.rstrip() + f", {key}={value}"
    return text[: match.start()] + f"estimation({body});" + text[match.end() :]


def sanitize_runtime_residue(text: str) -> str:
    """Remove stale authorization comments inherited from older runtime gates."""
    lines = []
    for line in text.splitlines():
        if "AUTHORIZED_" in line:
            continue
        lines.append(line)
    return "\n".join(lines) + "\n"


def build_runtime_inputs() -> dict[str, Any]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    shutil.copy2(D245_YAML, LOCAL_YAML)
    shutil.copy2(D245_DATA, LOCAL_DATA)
    shutil.copy2(D245_MODE, LOCAL_MODE)
    text = D139A_RUNTIME_MOD.read_text(encoding="utf-8")
    text = replace_exact(text, MOD_GLOBAL_NUCBL_OLD, MOD_GLOBAL_NUCBL_NEW, "global NU_CBL")
    text = replace_exact(text, MOD_DYN_NUCBL_OLD, MOD_DYN_NUCBL_NEW, "model-local DYN_NU_CBL")
    text = replace_exact(text, MOD_INCENTIVE_OLD, MOD_INCENTIVE_NEW, "direct incentive")
    text = patch_estimation_command(text)
    text = sanitize_runtime_residue(text)
    header = (
        "// D246 package-local bounded runtime preflight.\n"
        "// Built from D139A runtime bridge with exactly the D245 paper-shadow deltas.\n"
        "// Bounded command: mode_compute=0, mh_replic=0, cova_compute=0.\n"
        "// No posterior, final-BGS, active-CBL repair, or paper-error claim.\n"
    )
    LOCAL_MOD.write_text(header + text, encoding="utf-8")
    artifacts = [LOCAL_YAML, LOCAL_DATA, LOCAL_MODE, LOCAL_MOD, PLAN]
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
    checks = {
        "yaml_direct_incentive_shadow_omitted": "lamb_cbl*cbl" in yaml and "(lamb_cbl+NU_CBL)*cbl" not in yaml,
        "mod_direct_incentive_shadow_omitted": "+ lamb_cbl*cbl;" in mod and "(lamb_cbl+DYN_NU_CBL)*cbl" not in mod,
        "yaml_nucbl_zeroed": "NU_CBL  : 0 # D245" in yaml,
        "mod_global_nucbl_zeroed": "NU_CBL = 0; // D246" in mod,
        "mod_dyn_nucbl_zeroed": "DYN_NU_CBL = 0; // D246" in mod,
        "cashflow_preserved_yaml": "(R-RCBL)/Y*cbl(-1)" in yaml,
        "state_preserved_yaml": "cbl          = rho_cbl*cbl(-1) + e_cbl" in yaml,
        "observable_preserved_yaml": "CBL       : 0 + cbl" in yaml,
        "cashflow_preserved_mod": "(DYN_R-DYN_RCBL)/DYN_Y*cbl(-1)" in mod,
        "state_preserved_mod": "cbl = rho_cbl*cbl(-1) + e_cbl;" in mod,
        "observable_preserved_mod": "CBL = cbl;" in mod,
        "fixed_lamb_cbl_preserved_yaml": "lamb_cbl  : 0.149" in yaml,
        "fixed_lamb_cbl_preserved_mod": "lamb_cbl = 0.149;" in mod,
        "active_lamb_cbl_prior_absent_yaml": "lamb_cbl:" not in yaml,
        "active_lamb_cbl_not_reactivated_mod": "removed from estimated_params: lamb_cbl,3.0,0.1,20,GAMMA_PDF,3.0,3.0" in mod,
        "bounded_runtime_no_mcmc": "mh_replic=0" in mod,
        "bounded_runtime_no_optimizer": "mode_compute=0" in mod,
        "estimation_command_present_only_in_d246_runtime": "estimation(" in mod,
        "no_authorized_runtime_residue": "AUTHORIZED_" not in mod,
    }
    rows = [
        {"check": name, "status": "PASS" if ok else "FAIL"}
        for name, ok in checks.items()
    ]
    write_tsv(VALIDATION_TSV, rows, ["check", "status"])
    failed = [name for name, ok in checks.items() if not ok]
    return {"failed_contract_checks": failed, "contract_pass": not failed}


def mode_vector_from_names(d139a: Any, prior_names: list[str]) -> np.ndarray:
    names, values = d139a.mode_names_values(LOCAL_MODE)
    mapped = {d139a.SHOCK_NAME_MAP.get(name, name): float(value) for name, value in zip(names, values)}
    missing = [name for name in prior_names if name not in mapped]
    if missing:
        raise RuntimeError(f"mode vector missing pydsge prior names: {missing}")
    return np.asarray([mapped[name] for name in prior_names], dtype=float)


def run_pydsge_preflight() -> dict[str, Any]:
    d139a = load_module(D139A_SCRIPT, "d246_d139a")
    d139a.LOCAL_YAML = LOCAL_YAML
    d139a.LOCAL_DATA = LOCAL_DATA
    d139a.LOCAL_MODE = LOCAL_MODE
    d139a.RUN = RUN
    d139a.LOGS = LOGS
    d139a.LOCAL = LOCAL
    mod, loaded, prior_names, _d91 = d139a.setup_pydsge_model()
    raw = mode_vector_from_names(d139a, prior_names)
    lprior = float(mod.lprior(raw))
    llike = float(mod.llike(raw, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
    lprob = float(mod.lprob(raw, linear=True, verbose=False, lprob_seed="set"))
    row = {
        "label": "d246_paper_shadow_mode",
        "loaded_rows": int(getattr(loaded, "shape", [0])[0]),
        "prior_dimension": len(prior_names),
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
            "pydsge_lprior",
            "pydsge_llike",
            "pydsge_raw_lprob",
            "components_finite",
            "python_executable",
            "python_prefix",
        ],
    )
    return row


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
        "fprintf('D246_PRIOR_DIM %d\\n', length(b.pshape(:))); "
        "fprintf('D246_PRIOR_LOGDENSITY %.15g\\n', lp); "
        "fprintf('D246_PRIOR_INFO %.15g\\n', info);"
    )
    rc, seconds = run_logged(["timeout", "120", "octave", "--no-gui", "--quiet", "--eval", code], f"{label}_prior_probe", 150, ROOT)
    stdout = (LOGS / f"{label}_prior_probe_stdout.log").read_text(encoding="utf-8", errors="replace")
    prior = math.nan
    dim = math.nan
    info = math.nan
    for line in stdout.splitlines():
        if line.startswith("D246_PRIOR_DIM"):
            dim = int(line.split()[-1])
        elif line.startswith("D246_PRIOR_LOGDENSITY"):
            prior = float(line.split()[-1])
        elif line.startswith("D246_PRIOR_INFO"):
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
                    "setenv('XDG_RUNTIME_DIR','/tmp/d246-paper-shadow'); "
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


def write_markdown(result: dict[str, Any]) -> None:
    verdict = result["verdict"]
    residual = result.get("abs_likelihood_residual", math.nan)
    PHASE_RESULT.write_text(
        "\n".join(
            [
                "# D246 Phase Result: Paper-Shadow-Omission Bounded Runtime Preflight",
                "",
                f"Date: 2026-06-30",
                "",
                f"Verdict: `{verdict}`",
                "",
                result["interpretation"],
                "",
                f"Absolute pydsge-Dynare likelihood residual, when available: `{residual}`.",
                "",
                "Artifacts:",
                "",
                f"- pydsge accounting: `{rel(PYDSGE_TSV)}`",
                f"- Dynare replay summary: `{rel(DYNA_TSV)}`",
                f"- contract validation: `{rel(VALIDATION_TSV)}`",
                f"- result JSON: `{rel(RESULT_JSON)}`",
                "",
                "Nonclaims: no active-CBL repair, no final BGS code, no posterior validity, no exact OBC validation, no structural effect-size validation, no synthetic/known-truth validation, and no paper-error accusation.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "\n".join(
            [
                "# D246 Gap Ledger Update",
                "",
                result["gap_ledger_text"],
                "",
                f"Next frontier: `{result['next_frontier']}`.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    SENIOR_READOUT.write_text(
        "\n".join(
            [
                "# Senior-PI Readout: D246 Paper-Shadow Runtime Preflight",
                "",
                result["senior_pi_readout"],
                "",
            ]
        ),
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "\n".join(
            [
                "# D246 Node 001: Paper-Shadow Runtime Preflight",
                "",
                "Hypothesis: the D245 paper-shadow-omission CBL candidate can enter the limited-B16 pydsge/Dynare bridge without breaking the five-object CBL contract.",
                "",
                f"Verdict: `{verdict}`.",
                "",
                f"Evidence: `{rel(RESULT_JSON)}`.",
                "",
            ]
        ),
        encoding="utf-8",
    )


def classify(contract: dict[str, Any], pydsge_row: dict[str, Any] | None, dynare_row: dict[str, Any] | None, error: str | None) -> dict[str, Any]:
    if not contract.get("contract_pass"):
        verdict = "D246_OVERCLAIM_OR_CONTRACT_VETO_FAILED"
        interpretation = "D246 stopped because the package-local runtime copy failed the five-object CBL or bounded-runtime contract."
        next_frontier = "repair D246 runtime-copy localization before any runtime claim"
    elif error is not None and pydsge_row is None:
        verdict = "D246_PAPER_SHADOW_RUNTIME_PREFLIGHT_BLOCKED_PYDSGE"
        interpretation = f"D246 stopped in the pydsge setup/loglike leg: {error}"
        next_frontier = "repair pydsge setup/import/runtime environment for the D245 candidate or classify exact pydsge blocker"
    elif pydsge_row is None or not pydsge_row.get("components_finite"):
        verdict = "D246_PAPER_SHADOW_RUNTIME_PREFLIGHT_BLOCKED_PYDSGE"
        interpretation = "D246 produced nonfinite or missing pydsge likelihood components."
        next_frontier = "localize pydsge nonfinite component before Dynare promotion"
    elif dynare_row is None or dynare_row.get("parser_returncode") != 0:
        verdict = "D246_PAPER_SHADOW_RUNTIME_PREFLIGHT_BLOCKED_DYNARE"
        interpretation = "D246 pydsge setup/loglike passed, but the Dynare parser did not pass."
        next_frontier = "repair the D246 Dynare runtime-copy syntax while preserving the D245 CBL delta"
    elif dynare_row.get("dynare_returncode") == "SKIPPED" or not math.isfinite(float(dynare_row.get("dynare_objective", math.nan))):
        verdict = "D246_PAPER_SHADOW_RUNTIME_PREFLIGHT_BLOCKED_DYNARE"
        interpretation = "D246 pydsge setup/loglike and Dynare parser passed, but Dynare did not produce a finite one-point objective."
        next_frontier = "repair D246 Dynare runtime initialization/objective replay"
    elif not math.isfinite(float(dynare_row.get("abs_likelihood_residual", math.nan))):
        verdict = "D246_PAPER_SHADOW_RUNTIME_PREFLIGHT_BLOCKED_DYNARE"
        interpretation = "D246 produced a Dynare objective but could not complete the prior/likelihood decomposition needed for same-surface residual accounting."
        next_frontier = "repair D246 Dynare prior probe or lower-level objective harness"
    elif float(dynare_row["abs_likelihood_residual"]) <= LIKELIHOOD_RESIDUAL_TOL:
        verdict = "D246_PAPER_SHADOW_RUNTIME_PREFLIGHT_PASS_LIMITED_BRIDGE_NOMINATED"
        interpretation = "D246 passed the bounded pydsge setup/loglike and Dynare one-point bridge preflight for the paper-shadow-omission candidate."
        next_frontier = "compare D246 paper-shadow candidate against limited-B16 baseline and decide whether to promote it to a bounded posterior/synthetic validation lane"
    else:
        verdict = "D246_PAPER_SHADOW_RUNTIME_PREFLIGHT_FAILS_SAME_SURFACE_RESIDUAL"
        interpretation = "D246 produced finite pydsge and Dynare one-point quantities, but the pydsge-Dynare likelihood residual exceeds the declared tolerance."
        next_frontier = "audit measurement covariance, prior translation, and observation window for the D246 candidate"
    senior = (
        f"{interpretation} The result is still only a runtime preflight. It does not close active CBL or final BGS. "
        "The useful committee implication is whether the source-backed paper-shadow branch is mechanically eligible for the next validation lane."
    )
    gap_text = (
        f"D246 verdict `{verdict}`. Active-CBL/full-BGS remains open. The final committee blockers remain the six D243 blockers unless a later validation lane closes them."
    )
    return {
        "verdict": verdict,
        "interpretation": interpretation,
        "next_frontier": next_frontier,
        "senior_pi_readout": senior,
        "gap_ledger_text": gap_text,
    }


def main() -> int:
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    NODE_DIR.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D246",
        "objective": "bounded runtime preflight for D245 paper-shadow-omission candidate",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": [
            "no_active_cbl_repair",
            "no_final_bgs_code",
            "no_posterior_validity",
            "no_exact_obc_validation",
            "no_structural_effect_size_validation",
            "no_synthetic_known_truth_validation",
            "no_paper_error_accusation",
        ],
    }
    pydsge_row: dict[str, Any] | None = None
    dynare_row: dict[str, Any] | None = None
    error: str | None = None
    try:
        required = [PLAN, D139A_SCRIPT, D139A_RUNTIME_MOD, D245_YAML, D245_DATA, D245_MODE, D245_VALIDATOR]
        missing = [rel(path) for path in required if not path.exists()]
        if missing:
            raise RuntimeError(f"missing required inputs: {missing}")
        build_payload = build_runtime_inputs()
        contract = validate_contract()
        if contract["contract_pass"]:
            pydsge_row = run_pydsge_preflight()
            if pydsge_row.get("components_finite"):
                dynare_row = run_dynare_preflight(pydsge_row)
        else:
            error = "contract validation failed"
        result.update(build_payload)
        result.update(contract)
    except Exception as exc:  # noqa: BLE001
        error = f"{type(exc).__name__}: {exc}"
        result["traceback_tail"] = traceback.format_exc().splitlines()[-40:]
        contract = result if "contract_pass" in result else {"contract_pass": False}
    classification = classify(result if "contract_pass" in result else contract, pydsge_row, dynare_row, error)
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

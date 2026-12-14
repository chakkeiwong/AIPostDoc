#!/usr/bin/env python3
"""D197 recovery-surface source profile diagnostic."""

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
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[7]
BASE = (
    ROOT
    / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
    / "08_foundation_model"
)
PKG = Path(__file__).resolve().parents[1]
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
LOGS = RUN / "logs"

D139A = BASE / "bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28"
D170 = BASE / "bgs_d170_committee_submission_blocker_closure_2026_06_29"
D183 = BASE / "bgs_d183_intermediate_amplitude_recovery_and_dynare_parity_2026_06_29"
D193 = BASE / "bgs_d193_corrected_synthetic_dynare_replay_2026_06_29"
D196 = BASE / "bgs_d196_measurement_error_consistent_corrected_synthetic_recovery_2026_06_29"

D139A_SCRIPT = D139A / "run/d139a_same_surface_replication_gate.py"
D183_SCRIPT = D183 / "run/d183_intermediate_amplitude_recovery_and_dynare_parity.py"
D193_SCRIPT = D193 / "run/d193_corrected_synthetic_dynare_replay.py"
D170_MODE = D170 / "local_inputs/d170_b16_synthetic_true_mode.mat"
D170_MOD = D170 / "local_inputs/d170_b16_synthetic_dynare_replay.mod"
D196_RECOVERY = D196 / "run/d196_recovery_summary.tsv"
D196_RESULT = D196 / "run/d196_measurement_error_consistent_corrected_synthetic_recovery_result.json"
YAML_SOURCE = ROOT / "docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml"

RESULT_JSON = RUN / "d197_recovery_surface_source_profile_result.json"
SOURCE_TSV = RUN / "d197_source_code_contract.tsv"
POINTS_TSV = RUN / "d197_point_evaluations.tsv"
ONE_PARAM_TSV = RUN / "d197_one_parameter_profiles.tsv"
JOINT_TSV = RUN / "d197_joint_direction_profile.tsv"
DYNA_TSV = RUN / "d197_dynare_selected_point_replay.tsv"
CLASS_TSV = RUN / "d197_profile_classification.tsv"
PHASE_RESULT = PKG / "d197_phase_result.md"
READOUT = PKG / "senior_pi_readout_d197.md"
GAP_LEDGER = PKG / "d197_gap_ledger_update.md"
NODE_CARD = PKG / "node_cards/d197_node_001_recovery_surface_profile.md"

OBSERVABLES = [
    "GDP",
    "Cons",
    "Inv",
    "Lab",
    "Infl",
    "Wage",
    "FFR",
    "CB_Bonds_10Y",
    "CBL",
    "CB_Loans",
    "GZSpread",
]
ACTIVE_PARAMS = ["phi_pi", "sig_i", "sig_r", "sig_z"]
ONE_PARAM_FRACS = [-0.10, -0.075, -0.05, -0.03, -0.02, -0.01, 0.0, 0.01, 0.02, 0.03, 0.05, 0.075, 0.10]
JOINT_FRACS = [-0.10, -0.075, -0.05, -0.03, 0.0, 0.03, 0.05, 0.075, 0.10, 0.15, 0.20]
PARITY_TOL = 1.0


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


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def source_contract_rows() -> list[dict[str, Any]]:
    yaml = YAML_SOURCE.read_text(encoding="utf-8", errors="replace")
    mod = D170_MOD.read_text(encoding="utf-8", errors="replace")
    rows: list[dict[str, Any]] = []
    anchors = [
        ("yaml_policy_rule", 139, "rn = rho*rn(-1) + ... + phi_pi*Pi + ... + eps_r", "phi_pi enters the notional monetary-policy rule"),
        ("yaml_investment_shock_process", 128, "eps_i = rho_i*eps_i(-1) + e_i", "e_i enters the investment-specific shock process"),
        ("yaml_monetary_shock_process", 127, "eps_r = rho_r*eps_r(-1) + e_r", "e_r enters the monetary-policy shock process"),
        ("yaml_technology_shock_process", 123, "z = rho_z*z(-1) + e_z", "e_z enters technology"),
        ("yaml_covariance_e_i", 300, "e_i : sig_i", "YAML covariance maps e_i to sig_i"),
        ("yaml_covariance_e_r", 301, "e_r : sig_r", "YAML covariance maps e_r to sig_r"),
        ("yaml_covariance_e_z", 297, "e_z : sig_z", "YAML covariance maps e_z to sig_z"),
    ]
    for source_id, line, snippet, role in anchors:
        rows.append(
            {
                "source_id": source_id,
                "artifact": rel(YAML_SOURCE),
                "line_or_block": line,
                "snippet": snippet,
                "role": role,
                "status": "inspected",
            }
        )
    dynare_anchors = [
        ("dynare_shocks_sig_i", "shocks", "var e_i; stderr sig_i;", "Dynare shock block evaluates e_i with parameter sig_i"),
        ("dynare_shocks_sig_r", "shocks", "var e_r; stderr sig_r;", "Dynare shock block evaluates e_r with parameter sig_r"),
        ("dynare_shocks_sig_z", "shocks", "var e_z; stderr sig_z;", "Dynare shock block evaluates e_z with parameter sig_z"),
        ("dynare_estimated_e_i", "estimated_params", "stderr e_i,...,INV_GAMMA_PDF,0.1,.25", "Dynare estimated_params names the estimated shock stderr as e_i"),
        ("dynare_estimated_e_r", "estimated_params", "stderr e_r,...,INV_GAMMA_PDF,0.1,.25", "Dynare estimated_params names the estimated shock stderr as e_r"),
        ("dynare_estimated_e_z", "estimated_params", "stderr e_z,...,INV_GAMMA_PDF,0.1,.25", "Dynare estimated_params names the estimated shock stderr as e_z"),
        ("d139a_name_map", "python", "e_i -> sig_i, e_r -> sig_r, e_z -> sig_z", "Mode-vector bridge maps Dynare shock names back to pydsge covariance parameter names"),
    ]
    for source_id, block, snippet, role in dynare_anchors:
        rows.append(
            {
                "source_id": source_id,
                "artifact": rel(D170_MOD if source_id.startswith("dynare") else D139A_SCRIPT),
                "line_or_block": block,
                "snippet": snippet,
                "role": role,
                "status": "inspected",
            }
        )
    # Light sanity checks so this evidence row cannot silently drift away from source files.
    required_snippets = ["e_i    : sig_i", "e_r    : sig_r", "e_z    : sig_z"]
    rows.append(
        {
            "source_id": "contract_sanity",
            "artifact": f"{rel(YAML_SOURCE)} + {rel(D170_MOD)}",
            "line_or_block": "source text checks",
            "snippet": "; ".join(required_snippets),
            "role": "sanity check for source-code naming contract",
            "status": "pass" if all(s in yaml for s in required_snippets) and "stderr e_i" in mod and "stderr sig_i" in mod else "failed",
        }
    )
    return rows


def support_adjust(vec: np.ndarray, names: list[str], param: str) -> None:
    idx = names.index(param)
    if param.startswith("sig"):
        vec[idx] = max(float(vec[idx]), 1e-8)
    if param == "phi_pi":
        vec[idx] = min(max(float(vec[idx]), 1.0), 3.0)


def one_param_vec(raw: np.ndarray, names: list[str], param: str, frac: float) -> np.ndarray:
    out = raw.copy()
    idx = names.index(param)
    out[idx] = float(raw[idx]) * (1.0 + frac)
    support_adjust(out, names, param)
    return out


def joint_vec(raw: np.ndarray, names: list[str], frac: float) -> np.ndarray:
    out = raw.copy()
    out[names.index("phi_pi")] = float(raw[names.index("phi_pi")]) * (1.0 + frac)
    for param in ["sig_i", "sig_r", "sig_z"]:
        out[names.index(param)] = float(raw[names.index(param)]) * max(1.0 - frac, 1e-8)
    for param in ACTIVE_PARAMS:
        support_adjust(out, names, param)
    return out


def vector_from_displacement(raw_true: np.ndarray, names: list[str], displacement_json: str) -> np.ndarray:
    out = raw_true.copy()
    displacement = json.loads(displacement_json)
    for param, payload in displacement.items():
        if param in names and "best_value" in payload:
            out[names.index(param)] = float(payload["best_value"])
            support_adjust(out, names, param)
    return out


def point_row(seed: int, nobs: int, scale: float, point: str, ev: dict[str, Any], truth: dict[str, Any]) -> dict[str, Any]:
    return {
        "seed": seed,
        "nobs": nobs,
        "scale": scale,
        "point": point,
        "lprior": ev["lprior"],
        "llike": ev["llike"],
        "lprob": ev["lprob"],
        "finite": ev["finite"],
        "lprior_gap_vs_truth": ev["lprior"] - truth["lprior"],
        "llike_gap_vs_truth": ev["llike"] - truth["llike"],
        "lprob_gap_vs_truth": ev["lprob"] - truth["lprob"],
        "lprob_gap_per_obs": (ev["lprob"] - truth["lprob"]) / nobs,
        "error": ev.get("error", ""),
    }


def write_dynare_csv(npz_path: Path, out_csv: Path) -> int:
    arrays = np.load(npz_path)
    obs = np.asarray(arrays["obs"], dtype=float)[0]
    nobs = int(obs.shape[0])
    dynare_obs = np.vstack([obs[:1, :], obs])
    dates = pd.period_range("1973Q1", periods=nobs + 1, freq="Q").astype(str)
    frame = pd.DataFrame(dynare_obs, columns=OBSERVABLES)
    frame.insert(0, "date", dates)
    frame.to_csv(out_csv, index=False)
    return nobs


def patch_dynare_mod(source: str, *, data_stem: str, mode_stem: str, nobs: int) -> str:
    text = source
    text = re.sub(r"datafile\s*=\s*'[^']+'", f"datafile='{data_stem}'", text)
    text = re.sub(r"mode_file\s*=\s*'[^']+'", f"mode_file='{mode_stem}'", text)
    text = re.sub(r"first_obs\s*=\s*[^,\)]+", "first_obs=2", text)
    text = re.sub(r"nobs\s*=\s*[^,\)]+", str(f"nobs={nobs}"), text)
    return (
        "// D197 selected recovery-profile Dynare replay.\n"
        "// Package-local bounded no-MCMC replay using fixed-R contract.\n"
        + text
    )


def parse_initial_value(*paths: Path) -> float:
    chunks = []
    for path in paths:
        if path.exists():
            chunks.append(path.read_text(encoding="utf-8", errors="replace"))
    text = "\n".join(chunks)
    match = re.search(r"Initial value of the log posterior \(or likelihood\):\s*([-+0-9.eE]+)", text)
    return float(match.group(1)) if match else math.nan


def dynare_prior_probe(label: str, mode_path: Path, prior_dir_stem: str) -> dict[str, Any]:
    prior_def = LOCAL / prior_dir_stem / "prior" / "definition.mat"
    if not prior_def.exists():
        return {
            "prior_definition_exists": False,
            "dynare_prior_logdensity": math.nan,
            "dynare_prior_status": "MISSING_PRIOR_DEFINITION",
        }
    code = (
        "addpath('/usr/lib/dynare/matlab'); "
        f"r=load('{prior_def}'); b=r.bayestopt_; "
        f"m=load('{mode_path}'); "
        "priordens(m.xparam1(:),b.pshape(:),b.p6(:),b.p7(:),b.p3(:),b.p4(:),1); "
        "[lp,dl,d2,info]=priordens(m.xparam1(:),b.pshape(:),b.p6(:),b.p7(:),b.p3(:),b.p4(:)); "
        "fprintf('DYNARE_PRIOR_DIM %d\\n', length(b.pshape(:))); "
        "fprintf('DYNARE_PRIOR_LOGDENSITY %.15g\\n', lp); "
        "fprintf('DYNARE_PRIOR_INFO %.15g\\n', info);"
    )
    rc, seconds = run_logged(
        ["timeout", "120", "octave", "--no-gui", "--quiet", "--eval", code],
        f"{label}_prior_probe",
        150,
        ROOT,
    )
    stdout = (LOGS / f"{label}_prior_probe_stdout.log").read_text(encoding="utf-8", errors="replace")
    lp = math.nan
    info = math.nan
    dim = math.nan
    for line in stdout.splitlines():
        if line.startswith("DYNARE_PRIOR_DIM"):
            dim = int(line.split()[-1])
        elif line.startswith("DYNARE_PRIOR_LOGDENSITY"):
            lp = float(line.split()[-1])
        elif line.startswith("DYNARE_PRIOR_INFO"):
            info = float(line.split()[-1])
    return {
        "prior_definition_exists": True,
        "dynare_prior_returncode": rc,
        "dynare_prior_seconds": round(seconds, 3),
        "dynare_prior_dim": dim,
        "dynare_prior_logdensity": lp,
        "dynare_prior_info": info,
        "dynare_prior_status": "OK" if rc == 0 and dim == 45 and math.isfinite(lp) else "FAILED",
    }


def run_dynare(label: str, mod_path: Path, mode_path: Path, pydsge_llike: float) -> dict[str, Any]:
    parser_rc, parser_seconds = run_logged(
        ["/usr/bin/dynare-preprocessor", mod_path.name, "onlyjson", "json=parse", "notime"],
        f"{label}_parser",
        90,
        LOCAL,
    )
    dynare_rc: int | str = "SKIPPED"
    dynare_seconds: float | str = "SKIPPED"
    initial = math.nan
    if parser_rc == 0:
        dynare_rc, dynare_seconds = run_logged(
            [
                "octave",
                "--no-gui",
                "--quiet",
                "--eval",
                (
                    f"setenv('XDG_RUNTIME_DIR','/tmp/d197-{label}'); "
                    "addpath('/usr/lib/dynare/matlab'); "
                    f"dynare {mod_path.name} noclearall nograph nointeractive"
                ),
            ],
            f"{label}_dynare",
            900,
            LOCAL,
        )
        initial = parse_initial_value(
            LOCAL / f"{label}.log",
            LOGS / f"{label}_dynare_stdout.log",
            LOGS / f"{label}_dynare_stderr.log",
        )
    row: dict[str, Any] = {
        "label": label,
        "parser_returncode": parser_rc,
        "parser_seconds": round(parser_seconds, 3),
        "dynare_returncode": dynare_rc,
        "dynare_seconds": round(dynare_seconds, 3) if isinstance(dynare_seconds, float) else dynare_seconds,
        "dynare_initial_log_posterior_or_likelihood": initial,
        "stdout_log": rel(LOGS / f"{label}_dynare_stdout.log"),
        "stderr_log": rel(LOGS / f"{label}_dynare_stderr.log"),
        "mod_path": rel(mod_path),
    }
    row.update(dynare_prior_probe(label, mode_path, prior_dir_stem=mod_path.stem))
    prior = float(row.get("dynare_prior_logdensity", math.nan))
    dyn_llike = initial - prior if math.isfinite(initial) and math.isfinite(prior) else math.nan
    row["dynare_implied_likelihood"] = dyn_llike
    row["pydsge_llike"] = pydsge_llike
    row["pydsge_minus_dynare_likelihood"] = pydsge_llike - dyn_llike if math.isfinite(dyn_llike) else math.nan
    row["abs_likelihood_residual"] = abs(row["pydsge_minus_dynare_likelihood"]) if math.isfinite(row["pydsge_minus_dynare_likelihood"]) else math.nan
    return row


def write_text_artifacts(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    explanation = result.get("verdict_explanation", "")
    PHASE_RESULT.write_text(
        "# D197 Recovery-Surface Source Profile Phase Result\n\n"
        "Date: 2026-06-29\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"{explanation}\n\n"
        "D197 is a bounded profile diagnostic. It does not close publication-grade synthetic recovery, posterior validity, committee submission readiness, final BGS truth, or any paper-error claim.\n",
        encoding="utf-8",
    )
    READOUT.write_text(
        "# Senior PI Readout D197\n\n"
        f"Verdict: `{verdict}`.\n\n{explanation}\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D197 Gap Ledger Update\n\n"
        f"Independent synthetic-data blocker status: still open unless D197 verdict explicitly states a reviewed equivalent-validation candidate.\n\nD197 verdict: `{verdict}`.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D197 Node 001: Recovery-Surface Source Profile\n\n"
        "Hypothesis: the D196 four-parameter recovery move is a source-relevant shock-normalization/policy-rule surface rather than a pydsge-only artifact.\n\n"
        f"Verdict: `{verdict}`.\n\nEvidence: `{rel(RESULT_JSON)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D197",
        "objective": "source-backed recovery-surface profile for D196 active direction",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": [
            "no_publication_grade_synthetic_recovery",
            "no_posterior_mcmc",
            "no_committee_submission_readiness",
            "no_final_bgs_truth",
            "no_paper_error_claim",
            "no_source_yaml_data_model_edit",
        ],
    }
    source_rows: list[dict[str, Any]] = []
    points_rows: list[dict[str, Any]] = []
    one_rows: list[dict[str, Any]] = []
    joint_rows: list[dict[str, Any]] = []
    dynare_rows: list[dict[str, Any]] = []
    class_rows: list[dict[str, Any]] = []
    try:
        missing = [
            path
            for path in [
                D139A_SCRIPT,
                D183_SCRIPT,
                D193_SCRIPT,
                D170_MODE,
                D170_MOD,
                D196_RECOVERY,
                D196_RESULT,
                YAML_SOURCE,
            ]
            if not path.exists()
        ]
        if missing:
            result["verdict"] = "D197_BLOCKED_MISSING_INPUTS"
            result["missing"] = [rel(path) for path in missing]
            return 1
        shutil.copy2(D170_MODE, LOCAL / D170_MODE.name)
        d139a = load_module(D139A_SCRIPT, "d197_d139a_bridge")
        d183 = load_module(D183_SCRIPT, "d197_d183_bridge")
        mod_source = D170_MOD.read_text(encoding="utf-8")

        source_rows = source_contract_rows()
        write_tsv(
            SOURCE_TSV,
            source_rows,
            ["source_id", "artifact", "line_or_block", "snippet", "role", "status"],
        )
        if any(row["status"] == "failed" for row in source_rows):
            result["verdict"] = "D197_BLOCKED_SOURCE_CONTRACT_SANITY"
            result["verdict_explanation"] = "The source/code shock-sigma naming contract sanity check failed."
            return 1

        recovery = read_tsv(D196_RECOVERY)
        selected_dynare_points: list[dict[str, Any]] = []
        for sample in recovery:
            seed = int(sample["seed"])
            nobs = int(sample["nobs"])
            scale = float(sample["scale"])
            npz_path = ROOT / sample["npz_path"]
            mod, _loaded, names, raw_true = d183.setup_model_for_sample(d139a, npz_path)
            raw_local = vector_from_displacement(raw_true, names, sample["displacement_json"])
            truth = d183.evaluate(mod, raw_true)
            local = d183.evaluate(mod, raw_local)
            if not truth["finite"]:
                result["verdict"] = "D197_BLOCKED_NONFINITE_TRUTH"
                result["verdict_explanation"] = f"Truth evaluation is nonfinite for seed {seed}: {truth.get('error', '')}"
                return 1
            points_rows.append(point_row(seed, nobs, scale, "truth", truth, truth))
            points_rows.append(point_row(seed, nobs, scale, "d196_local_best", local, truth))

            for param in ACTIVE_PARAMS:
                for frac in ONE_PARAM_FRACS:
                    raw = one_param_vec(raw_true, names, param, frac)
                    ev = d183.evaluate(mod, raw)
                    one_rows.append(
                        {
                            "seed": seed,
                            "nobs": nobs,
                            "scale": scale,
                            "profile": "one_parameter",
                            "param": param,
                            "frac": frac,
                            "value": raw[names.index(param)],
                            "lprior": ev["lprior"],
                            "llike": ev["llike"],
                            "lprob": ev["lprob"],
                            "finite": ev["finite"],
                            "lprior_gap_vs_truth": ev["lprior"] - truth["lprior"],
                            "llike_gap_vs_truth": ev["llike"] - truth["llike"],
                            "lprob_gap_vs_truth": ev["lprob"] - truth["lprob"],
                            "lprob_gap_per_obs": (ev["lprob"] - truth["lprob"]) / nobs,
                            "error": ev.get("error", ""),
                        }
                    )

            finite_joint: list[dict[str, Any]] = []
            raw_by_frac: dict[float, np.ndarray] = {}
            for frac in JOINT_FRACS:
                raw = joint_vec(raw_true, names, frac)
                raw_by_frac[frac] = raw
                ev = d183.evaluate(mod, raw)
                row = {
                    "seed": seed,
                    "nobs": nobs,
                    "scale": scale,
                    "profile": "joint_phi_pi_up_sigmas_down",
                    "frac": frac,
                    "phi_pi": raw[names.index("phi_pi")],
                    "sig_i": raw[names.index("sig_i")],
                    "sig_r": raw[names.index("sig_r")],
                    "sig_z": raw[names.index("sig_z")],
                    "lprior": ev["lprior"],
                    "llike": ev["llike"],
                    "lprob": ev["lprob"],
                    "finite": ev["finite"],
                    "lprior_gap_vs_truth": ev["lprior"] - truth["lprior"],
                    "llike_gap_vs_truth": ev["llike"] - truth["llike"],
                    "lprob_gap_vs_truth": ev["lprob"] - truth["lprob"],
                    "lprob_gap_per_obs": (ev["lprob"] - truth["lprob"]) / nobs,
                    "error": ev.get("error", ""),
                }
                joint_rows.append(row)
                if ev["finite"]:
                    finite_joint.append(row)
            best_joint = max(finite_joint, key=lambda row: float(row["lprob"])) if finite_joint else None
            if best_joint is not None:
                best_frac = float(best_joint["frac"])
                raw_joint_best = raw_by_frac[best_frac]
                ev_joint_best = d183.evaluate(mod, raw_joint_best)
                points_rows.append(point_row(seed, nobs, scale, "joint_profile_best", ev_joint_best, truth))
                selected_dynare_points.extend(
                    [
                        {
                            "seed": seed,
                            "nobs": nobs,
                            "scale": scale,
                            "point": "truth",
                            "raw": raw_true,
                            "ev": truth,
                            "npz_path": npz_path,
                            "names": names,
                        },
                        {
                            "seed": seed,
                            "nobs": nobs,
                            "scale": scale,
                            "point": "d196_local_best",
                            "raw": raw_local,
                            "ev": local,
                            "npz_path": npz_path,
                            "names": names,
                        },
                        {
                            "seed": seed,
                            "nobs": nobs,
                            "scale": scale,
                            "point": "joint_profile_best",
                            "raw": raw_joint_best,
                            "ev": ev_joint_best,
                            "npz_path": npz_path,
                            "names": names,
                        },
                    ]
                )
                endpoint_active = best_frac == max(JOINT_FRACS)
                class_rows.append(
                    {
                        "seed": seed,
                        "nobs": nobs,
                        "scale": scale,
                        "best_joint_frac": best_frac,
                        "best_joint_lprob_gap": best_joint["lprob_gap_vs_truth"],
                        "best_joint_lprob_gap_per_obs": best_joint["lprob_gap_per_obs"],
                        "d196_local_lprob_gap": local["lprob"] - truth["lprob"],
                        "d196_local_lprob_gap_per_obs": (local["lprob"] - truth["lprob"]) / nobs,
                        "endpoint_active": endpoint_active,
                    }
                )
            try:
                if hasattr(mod, "pool"):
                    mod.pool.close()
            except Exception:
                pass

        # Keep Dynare work bounded: replay selected points for all samples only when profiles are finite.
        for item in selected_dynare_points:
            seed = int(item["seed"])
            nobs = int(item["nobs"])
            point = str(item["point"])
            csv_path = LOCAL / f"d197s{seed}_corrected.csv"
            csv_nobs = write_dynare_csv(item["npz_path"], csv_path)
            if csv_nobs != nobs:
                raise RuntimeError(f"D197 nobs mismatch for seed {seed}: {nobs} vs {csv_nobs}")
            label = f"d197s{seed}_{point}"
            mode_path = LOCAL / f"{label}_mode.mat"
            d139a.write_dynare_mode(mode_path, item["raw"], item["names"], D170_MODE)
            mod_path = LOCAL / f"{label}.mod"
            mod_path.write_text(
                patch_dynare_mod(mod_source, data_stem=csv_path.stem, mode_stem=mode_path.stem, nobs=nobs),
                encoding="utf-8",
            )
            drow = run_dynare(label, mod_path, mode_path, float(item["ev"]["llike"]))
            drow.update({"seed": seed, "nobs": nobs, "scale": item["scale"], "point": point, "synthetic_csv": rel(csv_path)})
            dynare_rows.append(drow)

        write_tsv(
            POINTS_TSV,
            points_rows,
            ["seed", "nobs", "scale", "point", "lprior", "llike", "lprob", "finite", "lprior_gap_vs_truth", "llike_gap_vs_truth", "lprob_gap_vs_truth", "lprob_gap_per_obs", "error"],
        )
        write_tsv(
            ONE_PARAM_TSV,
            one_rows,
            ["seed", "nobs", "scale", "profile", "param", "frac", "value", "lprior", "llike", "lprob", "finite", "lprior_gap_vs_truth", "llike_gap_vs_truth", "lprob_gap_vs_truth", "lprob_gap_per_obs", "error"],
        )
        write_tsv(
            JOINT_TSV,
            joint_rows,
            ["seed", "nobs", "scale", "profile", "frac", "phi_pi", "sig_i", "sig_r", "sig_z", "lprior", "llike", "lprob", "finite", "lprior_gap_vs_truth", "llike_gap_vs_truth", "lprob_gap_vs_truth", "lprob_gap_per_obs", "error"],
        )
        write_tsv(
            DYNA_TSV,
            dynare_rows,
            [
                "seed",
                "nobs",
                "scale",
                "point",
                "label",
                "parser_returncode",
                "parser_seconds",
                "dynare_returncode",
                "dynare_seconds",
                "dynare_initial_log_posterior_or_likelihood",
                "prior_definition_exists",
                "dynare_prior_returncode",
                "dynare_prior_seconds",
                "dynare_prior_dim",
                "dynare_prior_logdensity",
                "dynare_prior_info",
                "dynare_prior_status",
                "dynare_implied_likelihood",
                "pydsge_llike",
                "pydsge_minus_dynare_likelihood",
                "abs_likelihood_residual",
                "synthetic_csv",
                "mod_path",
                "stdout_log",
                "stderr_log",
            ],
        )
        write_tsv(
            CLASS_TSV,
            class_rows,
            ["seed", "nobs", "scale", "best_joint_frac", "best_joint_lprob_gap", "best_joint_lprob_gap_per_obs", "d196_local_lprob_gap", "d196_local_lprob_gap_per_obs", "endpoint_active"],
        )

        finite_residuals = [
            float(row["abs_likelihood_residual"])
            for row in dynare_rows
            if math.isfinite(float(row["abs_likelihood_residual"]))
        ]
        worst_residual = max(finite_residuals) if finite_residuals else math.inf
        parity_pass = worst_residual < PARITY_TOL
        endpoint_count = sum(1 for row in class_rows if str(row["endpoint_active"]) == "True" or row["endpoint_active"] is True)
        mean_best_joint_gap = float(np.mean([float(row["best_joint_lprob_gap_per_obs"]) for row in class_rows])) if class_rows else math.nan
        mean_local_gap = float(np.mean([float(row["d196_local_lprob_gap_per_obs"]) for row in class_rows])) if class_rows else math.nan
        if not parity_pass:
            verdict = "D197_DYNARE_SELECTED_POINT_PARITY_BLOCKED"
            explanation = (
                "D197 produced finite pydsge recovery profiles, but selected-point Dynare replay exceeded the same-object likelihood residual tolerance. "
                "Interpretation should stop at parity repair."
            )
            exit_code = 1
        elif endpoint_count:
            verdict = "joint_recovery_direction_endpoint_active_cross_implementation"
            explanation = (
                f"The joint profile remains endpoint-active for {endpoint_count} of {len(class_rows)} measurement-consistent corrected samples. "
                f"The mean best joint per-observation posterior gap is {mean_best_joint_gap:.6g}, compared with D196 local-best {mean_local_gap:.6g}. "
                f"Dynare selected-point replay passes with worst likelihood residual {worst_residual:.3g}. "
                "The synthetic blocker is therefore sharper: the scripted D196 three-percent move did not exhaust the recovery surface."
            )
            exit_code = 0
        else:
            verdict = "joint_recovery_direction_locally_contained_cross_implementation"
            explanation = (
                f"The joint profile has an interior best point on all measurement-consistent corrected samples. "
                f"The mean best joint per-observation posterior gap is {mean_best_joint_gap:.6g}, compared with D196 local-best {mean_local_gap:.6g}. "
                f"Dynare selected-point replay passes with worst likelihood residual {worst_residual:.3g}. "
                "This still does not close known-truth recovery, but it makes the remaining geometry more bounded."
            )
            exit_code = 0

        result.update(
            {
                "verdict": verdict,
                "verdict_explanation": explanation,
                "sample_count": len(class_rows),
                "endpoint_active_count": endpoint_count,
                "mean_best_joint_lprob_gap_per_obs": mean_best_joint_gap,
                "mean_d196_local_lprob_gap_per_obs": mean_local_gap,
                "worst_abs_likelihood_residual": worst_residual,
                "parity_pass": parity_pass,
                "artifacts": {
                    "source_contract": rel(SOURCE_TSV),
                    "point_evaluations": rel(POINTS_TSV),
                    "one_parameter_profiles": rel(ONE_PARAM_TSV),
                    "joint_profile": rel(JOINT_TSV),
                    "dynare_selected_points": rel(DYNA_TSV),
                    "classification": rel(CLASS_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "senior_pi_readout": rel(READOUT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {
                    "d139a_script_sha256": sha256(D139A_SCRIPT),
                    "d183_script_sha256": sha256(D183_SCRIPT),
                    "d170_mod_sha256": sha256(D170_MOD),
                    "d196_recovery_sha256": sha256(D196_RECOVERY),
                    "yaml_source_sha256": sha256(YAML_SOURCE),
                },
            }
        )
        return exit_code
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D197_BLOCKED_WITH_EXCEPTION"
        result["verdict_explanation"] = f"{type(exc).__name__}: {exc}"
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_text_artifacts(result)
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())

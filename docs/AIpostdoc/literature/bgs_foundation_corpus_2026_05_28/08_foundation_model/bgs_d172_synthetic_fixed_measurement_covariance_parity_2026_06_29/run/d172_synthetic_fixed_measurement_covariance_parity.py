#!/usr/bin/env python3
"""D172 fixed-measurement-covariance synthetic likelihood parity repair."""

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

D170 = BASE / "bgs_d170_committee_submission_blocker_closure_2026_06_29"
D171 = BASE / "bgs_d171_synthetic_likelihood_residual_accounting_audit_2026_06_29"
D139A = BASE / "bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28"

D139A_SCRIPT = D139A / "run/d139a_same_surface_replication_gate.py"
D170_CSV = D170 / "local_inputs/BGS_synthetic_known_truth_d170_b16_zero_shock.csv"
D170_MODE = D170 / "local_inputs/d170_b16_synthetic_true_mode.mat"
D171_DYNA = D171 / "run/d171_dynare_variant_accounting.tsv"
D171_COV = D171 / "run/d171_measurement_covariance_ledger.tsv"
D170_MOD = D170 / "local_inputs/d170_b16_synthetic_dynare_replay.mod"

RESULT_JSON = RUN / "d172_synthetic_fixed_measurement_covariance_parity_result.json"
PYDSGE_TSV = RUN / "d172_pydsge_fixed_R_likelihood_accounting.tsv"
COV_TSV = RUN / "d172_covariance_source_table.tsv"
COMPARISON_TSV = RUN / "d172_pydsge_dynare_synthetic_parity.tsv"
PHASE_RESULT = PKG / "d172_phase_result.md"
GAP_LEDGER = PKG / "d172_gap_ledger_update.md"
READOUT = PKG / "senior_pi_readout_d172.md"
NODE_CARD = PKG / "node_cards/d172_node_001_fixed_R_synthetic_parity.md"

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


def load_synthetic_csv() -> pd.DataFrame:
    raw = pd.read_csv(D170_CSV)
    raw_date = raw["date"].astype(str).str.strip()
    idx = pd.PeriodIndex(raw_date, freq="Q").to_timestamp(how="start")
    data = raw.drop(columns=["date"])
    data.index = idx
    data.index.name = "date"
    return data


def mode_vector_from_d139a(prior_names: list[str]) -> np.ndarray:
    d139a = sys.modules["d172_d139a"]
    names, values = d139a.mode_names_values(D170_MODE)
    mapped = {d139a.SHOCK_NAME_MAP.get(name, name): float(value) for name, value in zip(names, values)}
    vector = []
    missing = []
    for name in prior_names:
        if name in mapped:
            vector.append(mapped[name])
        else:
            missing.append(name)
    if missing:
        raise RuntimeError(f"mode vector missing pydsge prior names: {missing}")
    return np.asarray(vector, dtype=float)


def dynare_measurement_stderr() -> dict[str, float]:
    text = D170_MOD.read_text(encoding="utf-8")
    out: dict[str, float] = {}
    for match in re.finditer(r"var\s+([A-Za-z0-9_]+)\s*;\s*\n\s*stderr\s+([-+0-9.eE]+)\s*;", text):
        name, value = match.group(1), float(match.group(2))
        if name in OBSERVABLES:
            out[name] = value
    if set(out) != set(OBSERVABLES):
        raise RuntimeError(f"missing Dynare measurement stderr entries: {sorted(set(OBSERVABLES) - set(out))}")
    return out


def load_dynare_reference_likelihood() -> dict[str, Any]:
    if not D171_DYNA.exists():
        raise RuntimeError(f"missing D171 Dynare variant table: {D171_DYNA}")
    rows = list(csv.DictReader(D171_DYNA.open(encoding="utf-8"), delimiter="\t"))
    preferred = None
    for row in rows:
        if row.get("label") == "d171_synth_first2_n186":
            preferred = row
            break
    if preferred is None and rows:
        preferred = rows[0]
    if preferred is None:
        raise RuntimeError("empty D171 Dynare variant table")
    return {
        "label": preferred["label"],
        "dynare_objective": float(preferred["dynare_initial_log_posterior_or_likelihood"]),
        "dynare_prior": float(preferred["dynare_prior_logdensity"]),
        "dynare_implied_likelihood": float(preferred["dynare_implied_likelihood"]),
        "source_table": rel(D171_DYNA),
    }


def evaluate(mod: Any, vector: np.ndarray, label: str) -> dict[str, Any]:
    lprior = float(mod.lprior(vector))
    llike = float(mod.llike(vector, mod.par_fix.copy(), True, False, mod.fdict["seed"]))
    lprob = float(mod.lprob(vector, linear=True, verbose=False, lprob_seed="set"))
    return {
        "label": label,
        "pydsge_lprior": lprior,
        "pydsge_llike": llike,
        "pydsge_raw_lprob": lprob,
        "finite": bool(np.isfinite([lprior, llike, lprob]).all()),
    }


def write_text_artifacts(result: dict[str, Any]) -> None:
    verdict = result.get("verdict", "UNKNOWN")
    fixed_residual = result.get("fixed_R_abs_likelihood_residual", math.nan)
    PHASE_RESULT.write_text(
        "# D172 Synthetic Fixed-Measurement-Covariance Parity Phase Result\n\n"
        f"Date: 2026-06-29\n\n"
        f"Verdict: `{verdict}`\n\n"
        f"Fixed-R absolute likelihood residual: `{fixed_residual}` log units.\n\n"
        "D172 tested the D171 diagnosis that D170 compared different likelihood objects: pydsge rebuilt measurement covariance from a constant synthetic sample, while Dynare used the fixed D139A bridge covariance.\n\n"
        f"Evidence: `{rel(RESULT_JSON)}` and `{rel(COMPARISON_TSV)}`.\n\n"
        "Nonclaims: this is not posterior recovery, publication-grade synthetic validation, committee readiness, or final BGS truth.\n",
        encoding="utf-8",
    )
    GAP_LEDGER.write_text(
        "# D172 Gap Ledger Update\n\n"
        f"Verdict: `{verdict}`.\n\n"
        "If the fixed-R residual passes bridge scale, the independent synthetic-data blocker is narrowed to the next ladder: nonzero-shock synthetic recovery and bounded recovery diagnostics. If it fails, the blocker remains exact at the likelihood-object level.\n",
        encoding="utf-8",
    )
    READOUT.write_text(
        "# Senior PI Readout D172\n\n"
        f"D172 fixed-R synthetic parity verdict: `{verdict}`.\n\n"
        f"The fixed-R residual is `{fixed_residual}` log units.\n\n"
        "This is the right kind of narrowing: it checks whether pydsge and Dynare are evaluating the same likelihood object before any recovery or posterior claim.\n",
        encoding="utf-8",
    )
    NODE_CARD.write_text(
        "# D172 Node 001: Fixed-R Synthetic Parity\n\n"
        "Hypothesis: the D170 synthetic residual was caused by pydsge's degenerate synthetic-data measurement covariance.\n\n"
        f"Verdict: `{verdict}`.\n\n"
        f"Evidence: `{rel(COMPARISON_TSV)}`.\n",
        encoding="utf-8",
    )


def main() -> int:
    started = time.time()
    os.environ.setdefault("MPLCONFIGDIR", str(RUN / "mplconfig"))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    RUN.mkdir(parents=True, exist_ok=True)
    result: dict[str, Any] = {
        "phase": "D172",
        "objective": "fixed measurement covariance repair for D170/D171 synthetic pydsge-Dynare likelihood parity",
        "git_commit": git_commit(),
        "python_executable": sys.executable,
        "python_prefix": sys.prefix,
        "python_version": sys.version.replace("\n", " "),
        "platform": platform.platform(),
        "nonclaims": [
            "no_posterior_recovery",
            "no_publication_grade_synthetic_validation_yet",
            "no_committee_submission_readiness",
            "no_final_bgs_truth",
            "no_source_yaml_data_model_edit",
        ],
    }
    try:
        missing = [path for path in [D139A_SCRIPT, D170_CSV, D170_MODE, D170_MOD, D171_DYNA] if not path.exists()]
        if missing:
            result["verdict"] = "D172_BLOCKED_MISSING_REQUIRED_INPUTS"
            result["missing"] = [rel(path) for path in missing]
            return 1

        shutil.copy2(D170_CSV, LOCAL / D170_CSV.name)
        shutil.copy2(D170_MODE, LOCAL / D170_MODE.name)
        d139a = load_module(D139A_SCRIPT, "d172_d139a")
        mod, _loaded, prior_names, _d91 = d139a.setup_pydsge_model()
        raw_mode = mode_vector_from_d139a(prior_names)
        synth_df = load_synthetic_csv()
        synth_window = synth_df.iloc[1:187][OBSERVABLES].copy()
        loaded_synth = mod.load_data(
            synth_window,
            start=str(synth_window.index[0].date()),
            end=str(synth_window.index[-1].date()),
        )
        mod.prep_estim(N=350, seed=0, verbose=False, linear=True)

        default_R = mod.create_obs_cov(1e-1)
        for obs in ["FFR", "CB_Bonds_10Y", "CB_Loans", "CBL"]:
            default_R[mod.observables.index(obs), mod.observables.index(obs)] /= 1e1
        mod.filter.R = default_R
        default_eval = evaluate(mod, raw_mode, "pydsge_synthetic_default_rebuilt_R")

        dyn_stderr = dynare_measurement_stderr()
        fixed_R = np.diag([dyn_stderr[obs] ** 2 for obs in OBSERVABLES])
        mod.filter.R = fixed_R
        fixed_eval = evaluate(mod, raw_mode, "pydsge_synthetic_fixed_dynare_R")
        dynare_reference = load_dynare_reference_likelihood()
        dyn_llike = dynare_reference["dynare_implied_likelihood"]
        default_residual = default_eval["pydsge_llike"] - dyn_llike
        fixed_residual = fixed_eval["pydsge_llike"] - dyn_llike

        cov_rows = []
        for idx, obs in enumerate(OBSERVABLES):
            cov_rows.append(
                {
                    "observable": obs,
                    "default_R_diag": float(default_R[idx, idx]),
                    "fixed_R_diag": float(fixed_R[idx, idx]),
                    "dynare_stderr": dyn_stderr[obs],
                    "fixed_R_stderr": math.sqrt(float(fixed_R[idx, idx])),
                    "source": "D170/D139A Dynare shocks measurement stderr",
                }
            )
        write_tsv(COV_TSV, cov_rows, ["observable", "default_R_diag", "fixed_R_diag", "dynare_stderr", "fixed_R_stderr", "source"])
        pydsge_rows = []
        for row in [default_eval, fixed_eval]:
            pydsge_rows.append(
                {
                    **row,
                    "loaded_rows": int(getattr(loaded_synth, "shape", [0])[0]),
                    "window_start": str(synth_window.index[0].date()),
                    "window_end": str(synth_window.index[-1].date()),
                }
            )
        write_tsv(PYDSGE_TSV, pydsge_rows, ["label", "loaded_rows", "window_start", "window_end", "pydsge_lprior", "pydsge_llike", "pydsge_raw_lprob", "finite"])
        comparison_rows = [
            {
                "case": "default_rebuilt_R",
                "pydsge_llike": default_eval["pydsge_llike"],
                "dynare_implied_likelihood": dyn_llike,
                "pydsge_minus_dynare_likelihood": default_residual,
                "abs_residual": abs(default_residual),
                "classification": "D172_DEFAULT_R_REPRODUCES_D170_RESIDUAL" if abs(default_residual) > 100 else "D172_DEFAULT_R_UNEXPECTED",
            },
            {
                "case": "fixed_dynare_R",
                "pydsge_llike": fixed_eval["pydsge_llike"],
                "dynare_implied_likelihood": dyn_llike,
                "pydsge_minus_dynare_likelihood": fixed_residual,
                "abs_residual": abs(fixed_residual),
                "classification": "D172_FIXED_R_BRIDGE_SCALE_PASS" if abs(fixed_residual) < 1.0 else "D172_FIXED_R_STILL_BLOCKED",
            },
        ]
        write_tsv(COMPARISON_TSV, comparison_rows, ["case", "pydsge_llike", "dynare_implied_likelihood", "pydsge_minus_dynare_likelihood", "abs_residual", "classification"])

        if abs(fixed_residual) < 1.0:
            verdict = "D172_SYNTHETIC_FIXED_R_PARITY_PASS_RECOVERY_LADDER_NOMINATED"
            next_frontier = "Run bounded nonzero-shock synthetic known-truth recovery ladder with fixed-R contract before publication-grade synthetic validation."
        else:
            verdict = "D172_SYNTHETIC_FIXED_R_PARITY_FAILS_WITH_EXACT_NEXT_NODE"
            next_frontier = "Inspect Kalman initialization constants/state transition object because fixed measurement covariance did not close the residual."

        result.update(
            {
                "verdict": verdict,
                "loaded_synthetic_rows": int(getattr(loaded_synth, "shape", [0])[0]),
                "dynare_reference": dynare_reference,
                "default_R_pydsge_llike": default_eval["pydsge_llike"],
                "fixed_R_pydsge_llike": fixed_eval["pydsge_llike"],
                "dynare_implied_likelihood": dyn_llike,
                "default_R_likelihood_residual": default_residual,
                "fixed_R_likelihood_residual": fixed_residual,
                "fixed_R_abs_likelihood_residual": abs(fixed_residual),
                "artifacts": {
                    "pydsge_accounting": rel(PYDSGE_TSV),
                    "covariance_source_table": rel(COV_TSV),
                    "comparison_table": rel(COMPARISON_TSV),
                    "phase_result": rel(PHASE_RESULT),
                    "gap_ledger": rel(GAP_LEDGER),
                    "senior_pi_readout": rel(READOUT),
                    "node_card": rel(NODE_CARD),
                },
                "hashes": {
                    "d170_csv_sha256": sha256(D170_CSV),
                    "d170_mode_sha256": sha256(D170_MODE),
                    "d170_mod_sha256": sha256(D170_MOD),
                },
                "next_frontier": next_frontier,
            }
        )
        return 0 if verdict.endswith("NOMINATED") else 1
    except Exception as exc:  # noqa: BLE001
        result["verdict"] = "D172_SYNTHETIC_FIXED_R_PARITY_BLOCKED_WITH_EXCEPTION"
        result["error_type"] = type(exc).__name__
        result["error"] = str(exc)
        result["next_frontier"] = "Repair D172 fixed-R parity script before any synthetic validation claim."
        return 1
    finally:
        result["wall_seconds"] = round(time.time() - started, 6)
        RESULT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True, default=json_default) + "\n", encoding="utf-8")
        write_text_artifacts(result)
        print(json.dumps(result, indent=2, sort_keys=True, default=json_default))


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""D401 bounded Appendix L finite-mechanics preflight."""

from __future__ import annotations

import csv
import json
import shutil
import sys
import time
import traceback
import types
from pathlib import Path

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[7]
CORPUS = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
D400 = CORPUS / "08_foundation_model/bgs_d400_appendix_l_hybrid_jump_companion_2026_07_04"
PKG = CORPUS / "08_foundation_model/bgs_d401_appendix_l_finite_mechanics_preflight_2026_07_04"
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
NODE_CARDS = PKG / "node_cards"

D400_BASE = D400 / "local_inputs/d400_baseline_bgs_rnk_exo.yaml"
D400_V2 = D400 / "local_inputs/d400_v2_forward_rp_qp.yaml"
D400_V5 = D400 / "local_inputs/d400_v5_forward_bbp.yaml"
D400_DATA = D400 / "local_inputs/BGS_est_data_d400.csv"

BASE = LOCAL / "d401_baseline_bgs_rnk_exo.yaml"
DATA = LOCAL / "BGS_est_data_d401.csv"

RESULT_JSON = RUN / "d401_appendix_l_finite_mechanics_preflight_result.json"
MECH_TABLE = RUN / "d401_finite_mechanics_table.tsv"
COMPAT_PATH = RUN / "d401_compatibility_shim_report.tsv"
PHASE_RESULT = PKG / "d401_phase_result.md"
READOUT = PKG / "senior_pi_readout_d401.md"
NODE_CARD = NODE_CARDS / "d401_node_001_finite_mechanics_preflight.md"

COMPAT_ROWS: list[dict[str, str]] = []


def write_tsv(path: Path, rows: list[dict[str, object]], fieldnames: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, delimiter="\t", fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow({key: row.get(key, "") for key in fieldnames})


def install_numba_cache_shim() -> None:
    try:
        import numba

        original_njit = numba.njit
        original_vectorize = numba.vectorize

        def njit_no_cache(*args, **kwargs):
            kwargs.pop("cache", None)
            return original_njit(*args, **kwargs)

        def vectorize_no_cache(*args, **kwargs):
            kwargs.pop("cache", None)
            return original_vectorize(*args, **kwargs)

        numba.njit = njit_no_cache
        numba.vectorize = vectorize_no_cache
        COMPAT_ROWS.append({"shim": "numba.cache_false_for_import_preflight", "status": "INSTALLED_IN_PROCESS", "reason": "historical pydsge/grgrlib import compatibility"})
    except Exception as exc:  # noqa: BLE001
        COMPAT_ROWS.append({"shim": "numba.cache_false_for_import_preflight", "status": f"ERROR:{type(exc).__name__}", "reason": str(exc)})


def install_compat_shims() -> None:
    try:
        import grgrlib.generic as generic

        core = types.ModuleType("grgrlib.core")
        for name in ["map2arr", "timeprint"]:
            if hasattr(generic, name):
                setattr(core, name, getattr(generic, name))
        sys.modules.setdefault("grgrlib.core", core)
        COMPAT_ROWS.append({"shim": "grgrlib.core", "status": "INSTALLED_IN_PROCESS", "reason": "historical pydsge import compatibility"})
    except Exception as exc:  # noqa: BLE001
        COMPAT_ROWS.append({"shim": "grgrlib.core", "status": f"ERROR:{type(exc).__name__}", "reason": str(exc)})

    try:
        import grgrlib.njitted as njitted
        import scipy.stats as ss

        if not hasattr(njitted, "mvn_logpdf"):

            def mvn_logpdf(x, mean, cov):
                return ss.multivariate_normal(mean=mean, cov=cov).logpdf(np.asarray(x))

            njitted.mvn_logpdf = mvn_logpdf
        COMPAT_ROWS.append({"shim": "grgrlib.njitted.mvn_logpdf", "status": "INSTALLED_OR_PRESENT", "reason": "emcwrap compatibility"})
    except Exception as exc:  # noqa: BLE001
        COMPAT_ROWS.append({"shim": "grgrlib.njitted.mvn_logpdf", "status": f"ERROR:{type(exc).__name__}", "reason": str(exc)})


def install_pydsge_symbol_shim() -> None:
    try:
        import pydsge.symbols as symbols

        def date(self):
            return self.assumptions0.get("date", getattr(self, "_assumptions", {}).get("date", 0))

        def exp_date(self):
            return self.assumptions0.get("exp_date", getattr(self, "_assumptions", {}).get("exp_date", 0))

        symbols.TSymbol.date = property(date)
        symbols.TSymbol.exp_date = property(exp_date)
        COMPAT_ROWS.append({"shim": "pydsge.symbols.TSymbol.date_defaults", "status": "INSTALLED_IN_PROCESS", "reason": "SymPy assumption compatibility"})
    except Exception as exc:  # noqa: BLE001
        COMPAT_ROWS.append({"shim": "pydsge.symbols.TSymbol.date_defaults", "status": f"ERROR:{type(exc).__name__}", "reason": str(exc)})


def write_compat_report() -> None:
    write_tsv(COMPAT_PATH, COMPAT_ROWS, ["shim", "status", "reason"])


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


def extract_observables(text: str) -> list[str]:
    obs: list[str] = []
    in_obs = False
    for line in text.splitlines():
        if line.strip() == "observables:":
            in_obs = True
            continue
        if in_obs and line.startswith("calibration:"):
            break
        if in_obs and ":" in line and not line.lstrip().startswith("#"):
            obs.append(line.split(":", 1)[0].strip())
    return obs


def finite_value(value) -> tuple[str, str]:
    try:
        arr = np.asarray(value, dtype=float)
        return ("pass" if np.all(np.isfinite(arr)) else "fail", repr(value)[:300])
    except Exception as exc:  # noqa: BLE001
        return ("fail", f"{type(exc).__name__}: {exc}")


def candidate_preflight(candidate: str, yaml_path: Path) -> dict[str, object]:
    from pydsge import DSGE

    row: dict[str, object] = {
        "candidate": candidate,
        "yaml": str(yaml_path.relative_to(ROOT)),
        "parse_status": "not_run",
        "data_status": "not_run",
        "setup_status": "not_run",
        "obs_cov_status": "not_run",
        "obs_cov_min_eig": "",
        "get_ll_status": "not_run",
        "get_ll_value": "",
        "get_log_prob_status": "not_run",
        "get_log_prob_value": "",
        "run_filter_status": "not_run",
        "run_filter_value": "",
        "nobs": "",
        "npara": "",
        "state_count": "",
        "seconds": "",
        "error_type": "",
        "error": "",
        "traceback_tail": "",
    }
    start = time.time()
    try:
        mod = DSGE.read(str(yaml_path))
        row["parse_status"] = "pass"
        zlb = float(mod.get_par("elb_level"))
        data = read_bgs_data(DATA)
        data = data.copy()
        data["FFR"] = np.maximum(data["FFR"], zlb)
        loaded = mod.load_data(data, start="1998Q1")
        row["data_status"] = "pass"
        try:
            row["nobs"] = len(loaded)
        except Exception:  # noqa: BLE001
            row["nobs"] = len(getattr(mod, "data", data))
        mod.prep_estim(N=350, seed=0, verbose=False, linear=True)
        row["setup_status"] = "pass"
        vv = getattr(mod, "vv", None)
        if vv is not None:
            try:
                row["state_count"] = len(vv)
            except TypeError:
                row["state_count"] = "unknown"
        row["npara"] = getattr(mod, "npara", "")
        obs_cov = mod.create_obs_cov(1e-1)
        for obs in ["FFR", "CB_Bonds_10Y", "CB_Loans", "CBL"]:
            if obs in mod.observables:
                idx = mod.observables.index(obs)
                obs_cov[idx, idx] /= 1e1
        eigvals = np.linalg.eigvalsh(np.asarray(obs_cov, dtype=float))
        row["obs_cov_min_eig"] = float(np.min(eigvals))
        row["obs_cov_status"] = "pass" if np.all(np.isfinite(eigvals)) and np.min(eigvals) > 0 else "fail"
        mod.filter.R = obs_cov

        for method_name in ["get_ll", "get_log_prob", "run_filter"]:
            try:
                method = getattr(mod, method_name)
                if method_name == "run_filter":
                    value = method()
                else:
                    value = method()
                status, value_repr = finite_value(value)
                row[f"{method_name}_status"] = status
                row[f"{method_name}_value"] = value_repr
            except Exception as exc:  # noqa: BLE001
                row[f"{method_name}_status"] = f"fail:{type(exc).__name__}"
                row[f"{method_name}_value"] = str(exc)[:300]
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


def main() -> int:
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    NODE_CARDS.mkdir(parents=True, exist_ok=True)
    shutil.copy2(D400_BASE, BASE)
    shutil.copy2(D400_DATA, DATA)
    candidates = {
        "baseline": BASE,
        "d401_v2_forward_rp_qp": LOCAL / "d401_v2_forward_rp_qp.yaml",
        "d401_v5_forward_bbp": LOCAL / "d401_v5_forward_bbp.yaml",
    }
    shutil.copy2(D400_V2, candidates["d401_v2_forward_rp_qp"])
    shutil.copy2(D400_V5, candidates["d401_v5_forward_bbp"])

    install_numba_cache_shim()
    install_compat_shims()
    from pydsge import DSGE  # noqa: F401
    install_pydsge_symbol_shim()
    write_compat_report()

    rows = [candidate_preflight(name, path) for name, path in candidates.items()]
    fields = [
        "candidate",
        "yaml",
        "parse_status",
        "data_status",
        "setup_status",
        "obs_cov_status",
        "obs_cov_min_eig",
        "get_ll_status",
        "get_ll_value",
        "get_log_prob_status",
        "get_log_prob_value",
        "run_filter_status",
        "run_filter_value",
        "nobs",
        "npara",
        "state_count",
        "seconds",
        "error_type",
        "error",
        "traceback_tail",
    ]
    write_tsv(MECH_TABLE, rows, fields)

    baseline_pass = any(row["candidate"] == "baseline" and row["setup_status"] == "pass" for row in rows)
    def mechanics_pass(row: dict[str, object]) -> bool:
        if not str(row["candidate"]).startswith("d401_"):
            return False
        if row["setup_status"] != "pass" or row["obs_cov_status"] != "pass":
            return False
        return row["get_ll_status"] == "pass" or row["get_log_prob_status"] == "pass" or row["run_filter_status"] == "pass"

    passing = [row["candidate"] for row in rows if mechanics_pass(row)]
    if not baseline_pass:
        verdict = "D401_BASELINE_RUNTIME_ENVIRONMENT_REGRESSED"
        next_frontier = "repair runtime environment before Appendix L mechanics claims"
    elif passing:
        verdict = "D401_APPENDIX_L_FINITE_MECHANICS_PASS_NOMINATED"
        next_frontier = "D402 compare the passing D401 candidates and decide source-preferred Appendix L mechanics candidate"
    else:
        verdict = "D401_APPENDIX_L_SETUP_PASS_BUT_FINITE_MECHANICS_BLOCKED"
        next_frontier = "localize first finite mechanics failure before mode/posterior work"

    result = {
        "verdict": verdict,
        "baseline_pass": baseline_pass,
        "passing_mechanics_candidates": passing,
        "next_frontier": next_frontier,
        "nonclaims": [
            "no posterior convergence claim",
            "no exact Appendix L replication",
            "no Table L or Figure L.21 replication",
            "no paper-error claim",
            "no final BGS completion",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2), encoding="utf-8")

    PHASE_RESULT.write_text(
        f"""# D401 Appendix L Finite-Mechanics Preflight Result

Date: 2026-07-04 HKT

Verdict:

```text
{verdict}
```

D401 replayed bounded setup and finite mechanics checks for the two D400
setup-passing Appendix L candidates. The diagnostics are in
`run/d401_finite_mechanics_table.tsv`.

Baseline setup status: {"pass" if baseline_pass else "fail"}.

Passing finite-mechanics candidates: {", ".join(map(str, passing)) if passing else "none"}.

Next frontier: {next_frontier}.

Nonclaims: D401 does not establish posterior convergence, exact Appendix L
code, Table L/Figure L.21 replication, paper error, or final BGS completion.
""",
        encoding="utf-8",
    )

    READOUT.write_text(
        f"""# Senior-PI Readout: D401 Appendix L

Verdict: `{verdict}`.

Passing finite-mechanics candidates: {", ".join(map(str, passing)) if passing else "none"}.

The next scientifically legitimate step is: {next_frontier}.

This is a phase result, not overall BGS goal completion.
""",
        encoding="utf-8",
    )

    NODE_CARD.write_text(
        f"""# D401 Node 001: Appendix L Finite-Mechanics Preflight

Hypothesis: D400 setup-passing Appendix L candidates are mechanically usable
for bounded filter/loglike diagnostics.

Result: `{verdict}`.

Evidence: `run/d401_finite_mechanics_table.tsv`.

Next frontier: {next_frontier}.
""",
        encoding="utf-8",
    )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

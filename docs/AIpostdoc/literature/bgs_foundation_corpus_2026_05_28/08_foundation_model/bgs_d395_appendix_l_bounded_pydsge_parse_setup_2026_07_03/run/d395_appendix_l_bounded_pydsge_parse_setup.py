#!/usr/bin/env python3
"""D395 bounded pydsge parse/setup diagnostics for Appendix L seed."""

from __future__ import annotations

import csv
import json
import os
import platform
import sys
import time
import traceback
import types
from pathlib import Path

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[7]
CORPUS = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
D394 = CORPUS / "08_foundation_model/bgs_d394_appendix_l_package_local_seed_authoring_2026_07_03"
D395 = CORPUS / "08_foundation_model/bgs_d395_appendix_l_bounded_pydsge_parse_setup_2026_07_03"
RUN = D395 / "run"
NODE_CARDS = D395 / "node_cards"

BASELINE_YAML = D394 / "local_inputs/d394_baseline_bgs_rnk_exo.yaml"
NODE_YAML = D394 / "local_inputs/d394_appendix_l_node001_baa_replace_small_stock.yaml"
DATA = D394 / "local_inputs/BGS_est_data_d394.csv"
COMPAT_PATH = RUN / "d395_compatibility_shim_report.tsv"

COMPAT_ROWS: list[dict[str, str]] = []


def write_tsv(path: Path, rows: list[dict[str, object]], fieldnames: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, delimiter="\t", fieldnames=fieldnames)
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
        COMPAT_ROWS.append({
            "shim": "numba.cache_false_for_import_preflight",
            "status": "INSTALLED_IN_PROCESS",
            "reason": "historical pydsge/grgrlib import compatibility",
        })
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
        import scipy.stats as ss
        import grgrlib.njitted as njitted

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
    parsed = pd.to_datetime(data["date"], dayfirst=True, errors="coerce")
    future_mask = parsed.dt.year > 2026
    if future_mask.any():
        parsed.loc[future_mask] = parsed.loc[future_mask] - pd.DateOffset(years=100)
    data = data.drop(columns=["date"])
    data.index = pd.PeriodIndex(parsed.dt.to_period("Q"), freq="Q").to_timestamp(how="start")
    data.index.name = "date"
    return data


def setup_candidate(label: str, yaml_path: Path, DSGE) -> dict[str, object]:
    row: dict[str, object] = {
        "candidate": label,
        "yaml": str(yaml_path.relative_to(D395.parent.parent.parent.parent.parent.parent.parent)) if yaml_path.exists() else str(yaml_path),
        "parse_status": "not_run",
        "data_status": "not_run",
        "setup_status": "not_run",
        "observables": "",
        "data_rows": "",
        "error_type": "",
        "error": "",
        "traceback_tail": "",
    }
    start = time.time()
    try:
        mod = DSGE.read(str(yaml_path))
        row["parse_status"] = "pass"
        row["observables"] = ",".join(getattr(mod, "observables", []))
    except Exception as exc:  # noqa: BLE001
        row["parse_status"] = "fail"
        row["error_type"] = type(exc).__name__
        row["error"] = str(exc)
        row["traceback_tail"] = "\n".join(traceback.format_exc().splitlines()[-25:])
        row["seconds"] = round(time.time() - start, 3)
        return row

    try:
        data = read_bgs_data(DATA)
        zlb = float(mod.get_par("elb_level"))
        data = data.copy()
        data["FFR"] = np.maximum(data["FFR"], zlb)
        loaded = mod.load_data(data, start="1998Q1")
        row["data_status"] = "pass"
        row["data_rows"] = getattr(loaded, "shape", data.shape)[0] if loaded is not None else data.shape[0]
    except Exception as exc:  # noqa: BLE001
        row["data_status"] = "fail"
        row["error_type"] = type(exc).__name__
        row["error"] = str(exc)
        row["traceback_tail"] = "\n".join(traceback.format_exc().splitlines()[-25:])
        row["seconds"] = round(time.time() - start, 3)
        return row

    try:
        mod.prep_estim(N=350, seed=0, verbose=False, linear=True)
        obs_cov = mod.create_obs_cov(1e-1)
        for obs in ["FFR", "CB_Bonds_10Y", "CB_Loans", "CBL"]:
            if obs in mod.observables:
                idx = mod.observables.index(obs)
                obs_cov[idx, idx] /= 1e1
        mod.filter.R = obs_cov
        row["setup_status"] = "pass"
        row["state_count"] = len(getattr(mod, "vv", []))
        row["prior_count"] = len(getattr(mod, "prior_names", [])) if hasattr(mod, "prior_names") else ""
    except Exception as exc:  # noqa: BLE001
        row["setup_status"] = "fail"
        row["error_type"] = type(exc).__name__
        row["error"] = str(exc)
        row["traceback_tail"] = "\n".join(traceback.format_exc().splitlines()[-25:])

    row["seconds"] = round(time.time() - start, 3)
    return row


def classify_result(rows: list[dict[str, object]], import_status: str) -> str:
    if import_status != "pass":
        return "D395_ENVIRONMENT_BLOCKED"
    baseline = next(row for row in rows if row["candidate"] == "baseline")
    node = next(row for row in rows if row["candidate"] == "appendix_l_node001")
    if baseline.get("setup_status") != "pass":
        return "D395_BASELINE_COMPARATOR_BLOCKED"
    if node.get("parse_status") != "pass":
        return "D395_APPENDIX_L_NODE001_BLOCKED_AT_PARSE"
    if node.get("data_status") != "pass" or node.get("setup_status") != "pass":
        return "D395_APPENDIX_L_NODE001_BLOCKED_AT_DATA_OR_SETUP"
    return "D395_APPENDIX_L_NODE001_PYDSGE_SETUP_READY_FOR_BOUNDED_LOGLIKE"


def main() -> None:
    RUN.mkdir(parents=True, exist_ok=True)
    NODE_CARDS.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("NUMBA_CACHE_DIR", "/tmp/bgs-d395-numba-cache")
    os.environ.setdefault("MPLCONFIGDIR", "/tmp/bgs-d395-mpl-cache")

    install_numba_cache_shim()
    install_compat_shims()
    import_status = "not_run"
    import_error = ""
    try:
        from pydsge import DSGE

        install_pydsge_symbol_shim()
        import_status = "pass"
    except Exception as exc:  # noqa: BLE001
        DSGE = None
        import_status = "fail"
        import_error = f"{type(exc).__name__}: {exc}"
    write_compat_report()

    rows: list[dict[str, object]] = []
    if import_status == "pass" and DSGE is not None:
        rows.append(setup_candidate("baseline", BASELINE_YAML, DSGE))
        rows.append(setup_candidate("appendix_l_node001", NODE_YAML, DSGE))
    else:
        for label, path in [("baseline", BASELINE_YAML), ("appendix_l_node001", NODE_YAML)]:
            rows.append({
                "candidate": label,
                "yaml": str(path),
                "parse_status": "not_run",
                "data_status": "not_run",
                "setup_status": "not_run",
                "observables": "",
                "data_rows": "",
                "error_type": "environment_import_failure",
                "error": import_error,
                "traceback_tail": "",
            })

    verdict = classify_result(rows, import_status)
    write_tsv(
        RUN / "d395_parse_setup_table.tsv",
        rows,
        [
            "candidate",
            "yaml",
            "parse_status",
            "data_status",
            "setup_status",
            "observables",
            "data_rows",
            "state_count",
            "prior_count",
            "seconds",
            "error_type",
            "error",
            "traceback_tail",
        ],
    )

    result = {
        "verdict": verdict,
        "python": sys.executable,
        "python_version": sys.version,
        "platform": platform.platform(),
        "import_status": import_status,
        "import_error": import_error,
        "baseline_status": rows[0],
        "node001_status": rows[1],
        "nonclaims": [
            "no posterior",
            "no MCMC",
            "no Appendix L exactness",
            "no Table L/Figure L.21 replication",
            "no paper-error claim",
        ],
    }
    (RUN / "d395_parse_setup_result.json").write_text(json.dumps(result, indent=2, default=str) + "\n", encoding="utf-8")

    if verdict == "D395_APPENDIX_L_NODE001_PYDSGE_SETUP_READY_FOR_BOUNDED_LOGLIKE":
        next_text = "D396 may run a bounded single-point prior/loglike diagnostic on baseline and Node 001."
    elif verdict == "D395_BASELINE_COMPARATOR_BLOCKED":
        next_text = "Repair environment/baseline setup before attributing anything to Appendix L."
    elif verdict == "D395_APPENDIX_L_NODE001_BLOCKED_AT_PARSE":
        next_text = "D396 should repair Node 001 pydsge syntax/equation declarations."
    elif verdict == "D395_APPENDIX_L_NODE001_BLOCKED_AT_DATA_OR_SETUP":
        next_text = "D396 should localize observable/data/parafunc/linearization failure and repair Node 001."
    else:
        next_text = "D396 should repair the historical pydsge environment or use a non-pydsge static/Dynare route."

    phase = f"""# D395 Appendix L Bounded pydsge Parse/Setup Result

Date: 2026-07-03 HKT

Verdict:

```text
{verdict}
```

## Interpretation

D395 ran only bounded parser/setup diagnostics. It used in-process compatibility
shims inherited from prior BGS pydsge phases and recorded them in
`run/d395_compatibility_shim_report.tsv`.

Next: {next_text}

## Nonclaims

D395 does not claim likelihood validity, posterior convergence, Appendix L
exactness, Table L or Figure L.21 replication, paper error, or final BGS
completion.
"""
    (D395 / "d395_phase_result.md").write_text(phase, encoding="utf-8")

    readout = f"""# Senior-PI Readout: D395 Appendix L Parse/Setup

Verdict: `{verdict}`.

{next_text}

This remains an approximation-node mechanics diagnostic only.
"""
    (D395 / "senior_pi_readout_d395.md").write_text(readout, encoding="utf-8")

    (NODE_CARDS / "d395_node_001_parse_setup.md").write_text(
        f"""# D395 Node 001 Parse/Setup

Verdict: `{verdict}`.

Next: {next_text}

Claim boundary: mechanics only, no posterior or exact Appendix L claim.
""",
        encoding="utf-8",
    )

    manifest = [
        {"artifact": "run/d395_compatibility_shim_report.tsv", "role": "compatibility_shims"},
        {"artifact": "run/d395_parse_setup_table.tsv", "role": "parse_setup_table"},
        {"artifact": "run/d395_parse_setup_result.json", "role": "machine_result"},
        {"artifact": "d395_phase_result.md", "role": "phase_result"},
        {"artifact": "senior_pi_readout_d395.md", "role": "senior_pi_readout"},
        {"artifact": "node_cards/d395_node_001_parse_setup.md", "role": "node_card"},
    ]
    write_tsv(RUN / "d395_artifact_manifest.tsv", manifest, ["artifact", "role"])


if __name__ == "__main__":
    main()

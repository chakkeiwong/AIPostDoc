#!/usr/bin/env python3
"""D396 bounded Appendix L BK timing/closure repair.

This script creates package-local variants from D394 Node 001 and runs bounded
pydsge parse/setup diagnostics. It is deliberately not a likelihood or
posterior script.
"""

from __future__ import annotations

import csv
import json
import platform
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
D394 = CORPUS / "08_foundation_model/bgs_d394_appendix_l_package_local_seed_authoring_2026_07_03"
PKG = CORPUS / "08_foundation_model/bgs_d396_appendix_l_bk_timing_closure_repair_2026_07_04"
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
NODE_CARDS = PKG / "node_cards"

D394_BASE = D394 / "local_inputs/d394_baseline_bgs_rnk_exo.yaml"
D394_NODE = D394 / "local_inputs/d394_appendix_l_node001_baa_replace_small_stock.yaml"
D394_DATA = D394 / "local_inputs/BGS_est_data_d394.csv"

BASE = LOCAL / "d396_baseline_bgs_rnk_exo.yaml"
DATA = LOCAL / "BGS_est_data_d396.csv"

RESULT_JSON = RUN / "d396_appendix_l_bk_timing_closure_repair_result.json"
SETUP_TABLE = RUN / "d396_parse_setup_table.tsv"
VARIANT_TABLE = RUN / "d396_variant_matrix.tsv"
COMPAT_PATH = RUN / "d396_compatibility_shim_report.tsv"
PHASE_RESULT = PKG / "d396_phase_result.md"
READOUT = PKG / "senior_pi_readout_d396.md"

COMPAT_ROWS: list[dict[str, str]] = []


def write_tsv(path: Path, rows: list[dict[str, object]], fieldnames: list[str]) -> None:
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


def replace_line(text: str, old: str, new: str) -> str:
    if old not in text:
        raise ValueError(f"line not found for replacement: {old}")
    return text.replace(old, new, 1)


def remove_line(text: str, old: str) -> str:
    if old not in text:
        raise ValueError(f"line not found for removal: {old}")
    return text.replace(old + "\n", "", 1)


def generate_variants() -> list[dict[str, str]]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    shutil.copy2(D394_BASE, BASE)
    shutil.copy2(D394_DATA, DATA)
    node_text = D394_NODE.read_text(encoding="utf-8")

    old_budget = "    ~ bm = bm(-1) + cm - wh - lm"
    static_budget = "    ~ QP*BMP_Y*(qp+bm) = (W*L/C)*(wh+lm) - cm # D396 V1 static Appendix L budget approximation"
    old_return = "    ~ RP*rp = kappa_p*qp - RP*qp(-1)"
    contemporaneous_return = "    ~ RP*rp = kappa_p*qp - RP*qp # D396 V2 contemporaneous-price diagnostic"
    forward_return = "    ~ RP*rp(+1) = kappa_p*qp(+1) - RP*qp # D396 V3 source-timing forward return diagnostic"
    old_mu_private = "    ~ mu = lamb_p_private/(lamb_p_private-NU_P)*nu_p"
    old_nup = "    ~ nu_p*NU_P = betabar*OM*((RP-R)*omeg(+1) + rp(+1)*RP - rd*R)"

    variants: list[dict[str, str]] = []
    specs = [
        {
            "variant_id": "d396_v0_node001_replay",
            "description": "D394 Node 001 replay; expected BK failure comparator.",
            "edits": "none",
            "text": node_text,
        },
        {
            "variant_id": "d396_v1_static_budget",
            "description": "Replace crude borrower debt stock law with static linearized Appendix L budget approximation.",
            "edits": "bm law -> static budget",
            "text": replace_line(node_text, old_budget, static_budget),
        },
        {
            "variant_id": "d396_v2_static_budget_contemporaneous_qp",
            "description": "V1 plus contemporaneous private-loan price return timing diagnostic.",
            "edits": "bm law -> static budget; return qp(-1)->qp",
            "text": replace_line(replace_line(node_text, old_budget, static_budget), old_return, contemporaneous_return),
        },
        {
            "variant_id": "d396_v3_static_budget_forward_rp",
            "description": "V1 plus forward private-loan return diagnostic matching source return paid next period.",
            "edits": "bm law -> static budget; return equation forward rp(+1), qp(+1)",
            "text": replace_line(replace_line(node_text, old_budget, static_budget), old_return, forward_return),
        },
        {
            "variant_id": "d396_v4_no_nup_static_budget",
            "description": "V1 plus remove separate nu_p jump coefficient, testing whether extra bank FOC creates BK imbalance.",
            "edits": "bm law -> static budget; remove mu-private and nu_p continuation rows; remove nu_p declaration",
            "text": remove_line(remove_line(replace_line(node_text, old_budget, static_budget).replace(", nu_p, excess_return_p", ", excess_return_p"), old_mu_private), old_nup),
        },
    ]
    for spec in specs:
        path = LOCAL / f"{spec['variant_id']}.yaml"
        path.write_text(spec["text"], encoding="utf-8")
        variants.append({
            "variant_id": spec["variant_id"],
            "path": str(path.relative_to(ROOT)),
            "description": spec["description"],
            "edits": spec["edits"],
            "claim_boundary": "Appendix L approximation timing/closure diagnostic only",
        })
    write_tsv(VARIANT_TABLE, variants, ["variant_id", "path", "description", "edits", "claim_boundary"])
    return variants


def setup_candidate(candidate: str, yaml_path: Path) -> dict[str, object]:
    from pydsge import DSGE

    row: dict[str, object] = {
        "candidate": candidate,
        "yaml": str(yaml_path.relative_to(ROOT)),
        "parse_status": "not_run",
        "data_status": "not_run",
        "setup_status": "not_run",
        "observables": "",
        "data_rows": "",
        "state_count": "",
        "prior_count": "",
        "seconds": "",
        "error_type": "",
        "error": "",
        "traceback_tail": "",
    }
    start = time.time()
    try:
        mod = DSGE.read(str(yaml_path))
        row["parse_status"] = "pass"
        row["observables"] = ",".join(getattr(mod, "observables", []) or extract_observables(yaml_path.read_text(encoding="utf-8")))
        prior_obj = getattr(mod, "p0", None)
        if prior_obj is not None and not callable(prior_obj):
            try:
                row["prior_count"] = len(prior_obj)
            except TypeError:
                row["prior_count"] = "unknown"
        else:
            row["prior_count"] = "unknown"
        zlb = float(mod.get_par("elb_level"))
        data = read_bgs_data(DATA)
        data = data.copy()
        data["FFR"] = np.maximum(data["FFR"], zlb)
        loaded = mod.load_data(data, start="1998Q1")
        row["data_status"] = "pass"
        try:
            row["data_rows"] = len(loaded)
        except Exception:  # noqa: BLE001
            row["data_rows"] = len(getattr(mod, "data", data))
        mod.prep_estim(N=350, seed=0, verbose=False, linear=True)
        obs_cov = mod.create_obs_cov(1e-1)
        for obs in ["FFR", "CB_Bonds_10Y", "CB_Loans", "CBL"]:
            if obs in mod.observables:
                idx = mod.observables.index(obs)
                obs_cov[idx, idx] /= 1e1
        mod.filter.R = obs_cov
        row["setup_status"] = "pass"
        vv = getattr(mod, "vv", None)
        if vv is None:
            row["state_count"] = "unknown"
        else:
            try:
                row["state_count"] = len(vv)
            except TypeError:
                row["state_count"] = "unknown"
    except Exception as exc:  # noqa: BLE001
        if row["parse_status"] == "not_run":
            row["parse_status"] = "fail"
        elif row["data_status"] == "not_run":
            row["data_status"] = "fail"
        else:
            row["setup_status"] = "fail"
        row["error_type"] = type(exc).__name__
        row["error"] = str(exc)
        row["traceback_tail"] = "\n".join(traceback.format_exc().splitlines()[-40:])
    finally:
        row["seconds"] = round(time.time() - start, 3)
    return row


def main() -> int:
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    NODE_CARDS.mkdir(parents=True, exist_ok=True)
    install_numba_cache_shim()
    install_compat_shims()
    from pydsge import DSGE  # noqa: F401
    install_pydsge_symbol_shim()
    write_compat_report()

    variants = generate_variants()
    setup_rows: list[dict[str, object]] = []
    setup_rows.append(setup_candidate("baseline", BASE))
    for variant in variants:
        setup_rows.append(setup_candidate(variant["variant_id"], ROOT / variant["path"]))

    fields = ["candidate", "yaml", "parse_status", "data_status", "setup_status", "observables", "data_rows", "state_count", "prior_count", "seconds", "error_type", "error", "traceback_tail"]
    write_tsv(SETUP_TABLE, setup_rows, fields)

    baseline_pass = any(row["candidate"] == "baseline" and row["setup_status"] == "pass" for row in setup_rows)
    passing = [row for row in setup_rows if str(row["candidate"]).startswith("d396_") and row["setup_status"] == "pass"]
    if not baseline_pass:
        verdict = "D396_BASELINE_RUNTIME_ENVIRONMENT_REGRESSED"
        next_frontier = "repair runtime environment before Appendix L claims"
    elif passing:
        verdict = "D396_APPENDIX_L_BK_REPAIR_SETUP_PASS_NOMINATED"
        next_frontier = "D397 bounded finite loglike/mechanics preflight for the first passing variant"
    else:
        verdict = "D396_APPENDIX_L_BK_REPAIR_REMAINS_BLOCKED_LOCALIZED"
        next_frontier = "inspect failed variant tracebacks and create next source-led timing/closure repair nodes"

    result = {
        "verdict": verdict,
        "baseline_pass": baseline_pass,
        "passing_variants": [row["candidate"] for row in passing],
        "next_frontier": next_frontier,
        "nonclaims": [
            "no exact Appendix L replication",
            "no likelihood validity claim",
            "no posterior or MCMC claim",
            "no Table L or Figure L.21 replication",
            "no paper-error claim",
            "no final BGS completion",
        ],
    }
    RESULT_JSON.write_text(json.dumps(result, indent=2), encoding="utf-8")

    PHASE_RESULT.write_text(
        f"""# D396 Appendix L BK Timing/Closure Repair Result

Date: 2026-07-04 HKT

Verdict:

```text
{verdict}
```

D396 reran the baseline comparator and a compact set of source-led Appendix L
timing/closure variants. The variant matrix is in
`run/d396_variant_matrix.tsv`; the bounded pydsge parse/setup diagnostics are
in `run/d396_parse_setup_table.tsv`.

Next frontier: {next_frontier}.

Nonclaims: D396 is parser/setup mechanics only. It does not establish exact
Appendix L code, likelihood validity, posterior convergence, Table L/Figure
L.21 replication, paper error, or final BGS completion.
""",
        encoding="utf-8",
    )
    READOUT.write_text(
        f"""# Senior-PI Readout: D396 Appendix L

Verdict: `{verdict}`.

Baseline setup status: {'pass' if baseline_pass else 'fail'}.
Passing repair variants: {', '.join(str(row['candidate']) for row in passing) if passing else 'none'}.

The next scientifically legitimate step is: {next_frontier}.
""",
        encoding="utf-8",
    )
    (NODE_CARDS / "d396_node_001_bk_timing_closure.md").write_text(
        f"""# D396 Node 001: Appendix L BK Timing/Closure

Hypothesis: the D394 Node 001 BK mismatch is caused by an approximation timing
or closure choice in borrower debt, private-loan price timing, or the extra
private-loan shadow-value row.

Result: `{verdict}`.

Evidence: `run/d396_parse_setup_table.tsv` and `run/d396_variant_matrix.tsv`.
""",
        encoding="utf-8",
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

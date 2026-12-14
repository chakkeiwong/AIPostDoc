#!/usr/bin/env python3
"""D398 bounded Appendix L single-root closure diagnostic."""

from __future__ import annotations

import csv
import json
import re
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
D397 = CORPUS / "08_foundation_model/bgs_d397_appendix_l_bk_source_closure_localizer_2026_07_04"
PKG = CORPUS / "08_foundation_model/bgs_d398_appendix_l_single_root_closure_2026_07_04"
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
NODE_CARDS = PKG / "node_cards"

D397_BASE = D397 / "local_inputs/d397_baseline_bgs_rnk_exo.yaml"
D397_V1 = D397 / "local_inputs/d397_v1_bank_stock_closure.yaml"
D397_V3 = D397 / "local_inputs/d397_v3_bank_stock_mu_scaling.yaml"
D397_V5 = D397 / "local_inputs/d397_v5_bank_stock_baa_over_long_bond.yaml"
D397_DATA = D397 / "local_inputs/BGS_est_data_d397.csv"

BASE = LOCAL / "d398_baseline_bgs_rnk_exo.yaml"
DATA = LOCAL / "BGS_est_data_d398.csv"

RESULT_JSON = RUN / "d398_appendix_l_single_root_closure_result.json"
SETUP_TABLE = RUN / "d398_parse_setup_table.tsv"
VARIANT_TABLE = RUN / "d398_variant_matrix.tsv"
CLOSURE_TABLE = RUN / "d398_borrower_stock_closure_table.tsv"
COMPAT_PATH = RUN / "d398_compatibility_shim_report.tsv"
PHASE_RESULT = PKG / "d398_phase_result.md"
READOUT = PKG / "senior_pi_readout_d398.md"
NODE_CARD = NODE_CARDS / "d398_node_001_single_root_closure.md"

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


def replace_once(text: str, old: str, new: str) -> str:
    if old not in text:
        raise ValueError(f"line not found for replacement: {old}")
    return text.replace(old, new, 1)


def remove_once(text: str, old: str) -> str:
    if old not in text:
        raise ValueError(f"line not found for removal: {old}")
    return text.replace(old + "\n", "", 1)


def insert_after(text: str, anchor: str, inserted: str) -> str:
    if anchor not in text:
        raise ValueError(f"anchor not found: {anchor}")
    return text.replace(anchor, anchor + "\n" + inserted, 1)


def write_closure_table() -> None:
    rows = [
        {
            "closure_id": "D398_CLOSURE_001",
            "source_anchor": "Appendix L.1",
            "hypothesis": "lagged debt service and current borrowing imply bm must remain a predetermined stock",
            "tested_as": "dynamic borrower stock law plus static budget variants",
        },
        {
            "closure_id": "D398_CLOSURE_002",
            "source_anchor": "Appendix L.7/L.8",
            "hypothesis": "bank private-loan asset bbp and borrower liability bm may have different timing",
            "tested_as": "bbp=bm, bbp=bm(-1), and bbp stock-law variants",
        },
        {
            "closure_id": "D398_CLOSURE_003",
            "source_anchor": "Appendix L.1 text after L.6",
            "hypothesis": "debt disutility supplies a local stabilizing stock closure",
            "tested_as": "small AR/stabilizer closure without changing parameter values",
        },
    ]
    write_tsv(CLOSURE_TABLE, rows, ["closure_id", "source_anchor", "hypothesis", "tested_as"])


def generate_variants() -> list[dict[str, str]]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    shutil.copy2(D397_BASE, BASE)
    shutil.copy2(D397_DATA, DATA)

    v1 = D397_V1.read_text(encoding="utf-8")
    v3 = D397_V3.read_text(encoding="utf-8")
    v5 = D397_V5.read_text(encoding="utf-8")

    old_budget = "    ~ QP*BMP_Y*(qp+bm) = (W*L/C)*(wh+lm) - cm # D396 V1 static Appendix L budget approximation"
    dyn_budget = "    ~ QP*BMP_Y*(qp+bm) = (W*L/C)*(wh+lm) - cm + RP*QP*BMP_Y*(rp+qp(-1)+bm(-1)) # D398 L.1 dynamic budget with lagged debt service"
    old_bbp = "    ~ bbp = bm"
    bbp_lag = "    ~ bbp = bm(-1) # D398 bank asset inherits beginning-of-period borrower debt"
    bbp_stock = "    ~ bbp = rho_bmp*bbp(-1) + (1-rho_bmp)*bm # D398 private-loan stock smoothing diagnostic"
    bm_stock_insert = "    ~ bm = rho_bmp*bm(-1) + (1-rho_bmp)*(cm - (W*L/C)*(wh+lm)) # D398 debt-disutility stock closure diagnostic"
    static_budget_identity = "    ~ QP*BMP_Y*(qp+bbp) = (W*L/C)*(wh+lm) - cm + RP*QP*BMP_Y*(rp+qp(-1)+bm(-1)) # D398 budget uses bank-held private-loan asset"
    old_n = "    ~ n*N_Y = theta/gamma*(RK*KB_Y*rk +(RK-R)*KB_Y*(q(-1) + kb(-1)) + RB*QB*BB_Y*rb + (RB-R)*QB*BB_Y*(qb(-1) + bb(-1)) + RP*QP*BBP_Y*rp + (RP-R)*QP*BBP_Y*(qp(-1) + bbp(-1)) + (R-RCBL)/Y*cbl(-1) - R*D_Y*rd(-1)+ n(-1)*R*N_Y) + nn*N_N # D397 L.8 private-loan net-worth closure"
    n_bm_lag = "    ~ n*N_Y = theta/gamma*(RK*KB_Y*rk +(RK-R)*KB_Y*(q(-1) + kb(-1)) + RB*QB*BB_Y*rb + (RB-R)*QB*BB_Y*(qb(-1) + bb(-1)) + RP*QP*BBP_Y*rp + (RP-R)*QP*BBP_Y*(qp(-1) + bm(-1)) + (R-RCBL)/Y*cbl(-1) - R*D_Y*rd(-1)+ n(-1)*R*N_Y) + nn*N_N # D398 L.8 borrower liability timing in net worth"
    old_nn = "    ~ nn*N_N = omega/gamma*(KB_Y*(q(-1)+k(-1)) + QB*BB_Y*(qb(-1)+b(-1)) + QP*BBP_Y*(qp(-1)+bbp(-1))) # D397 L.7 new-banker private-loan stock closure"
    nn_bm_lag = "    ~ nn*N_N = omega/gamma*(KB_Y*(q(-1)+k(-1)) + QB*BB_Y*(qb(-1)+b(-1)) + QP*BBP_Y*(qp(-1)+bm(-1))) # D398 L.7 borrower liability timing in new banker stock"
    old_params = "    kappa_p : 0.975 # D394 Appendix L private-loan decay"
    new_params = "    kappa_p : 0.975 # D394 Appendix L private-loan decay\n    rho_bmp : 0.95 # D398 local private-loan stock persistence diagnostic"
    old_prior_anchor = "    ppremium         : [gamma,0.1,0.03] # D394 Appendix L approximation"
    new_prior_anchor = "    ppremium         : [gamma,0.1,0.03] # D394 Appendix L approximation\n    rho_bmp          : [beta,0.5,0.2] # D398 diagnostic prior only if variant declares rho_bmp"

    def add_rho_param(text: str) -> str:
        if "rho_bmp" in text:
            return text
        return replace_once(replace_once(text, old_params, new_params), old_prior_anchor, new_prior_anchor)

    def borrower_dynamic(text: str) -> str:
        return replace_once(text, old_budget, dyn_budget)

    def borrower_stock_plus_budget(text: str) -> str:
        return insert_after(text, old_budget, bm_stock_insert)

    def bm_timing_in_bank(text: str) -> str:
        return replace_once(replace_once(text, old_n, n_bm_lag), old_nn, nn_bm_lag)

    specs = [
        {
            "variant_id": "d398_v0_d397_v1_replay",
            "base": "D397_V1",
            "closure_family": "comparator",
            "description": "D397 V1 replay: bank stock closure with static borrower budget.",
            "edits": "none",
            "text": v1,
        },
        {
            "variant_id": "d398_v1_dynamic_borrower_budget",
            "base": "D397_V1",
            "closure_family": "L.1_dynamic_budget",
            "description": "Replace static borrower budget with lagged debt-service budget.",
            "edits": "static budget -> dynamic L.1-style budget",
            "text": borrower_dynamic(v1),
        },
        {
            "variant_id": "d398_v2_bbp_lag_market_clearing",
            "base": "D397_V1",
            "closure_family": "L.7_private_loan_timing",
            "description": "Private-loan bank asset equals beginning-of-period borrower debt.",
            "edits": "bbp=bm -> bbp=bm(-1)",
            "text": replace_once(v1, old_bbp, bbp_lag),
        },
        {
            "variant_id": "d398_v3_dynamic_budget_bbp_lag",
            "base": "D397_V1",
            "closure_family": "L.1_plus_L.7_timing",
            "description": "Dynamic borrower budget plus lagged bank private-loan asset timing.",
            "edits": "dynamic budget; bbp=bm(-1)",
            "text": replace_once(borrower_dynamic(v1), old_bbp, bbp_lag),
        },
        {
            "variant_id": "d398_v4_bm_timing_in_bank_laws",
            "base": "D397_V1",
            "closure_family": "L.7_L.8_borrower_liability_timing",
            "description": "Use borrower debt lag rather than bank asset lag in bank net-worth stock terms.",
            "edits": "bank n/nn rows use bm(-1) in private-loan terms",
            "text": bm_timing_in_bank(v1),
        },
        {
            "variant_id": "d398_v5_dynamic_budget_bm_timing",
            "base": "D397_V1",
            "closure_family": "L.1_plus_L.8_borrower_liability_timing",
            "description": "Dynamic borrower budget with borrower-debt timing in bank net-worth terms.",
            "edits": "dynamic budget; bank n/nn rows use bm(-1)",
            "text": bm_timing_in_bank(borrower_dynamic(v1)),
        },
        {
            "variant_id": "d398_v6_borrower_stock_plus_static_budget",
            "base": "D397_V1",
            "closure_family": "debt_disutility_stock_closure",
            "description": "Add local borrower-debt stock closure beside the static budget.",
            "edits": "insert bm stock closure after static budget; add rho_bmp",
            "text": add_rho_param(borrower_stock_plus_budget(v1)),
        },
        {
            "variant_id": "d398_v7_bbp_stock_smoothing",
            "base": "D397_V1",
            "closure_family": "private_loan_stock_smoothing",
            "description": "Let bank private-loan asset stock smooth toward borrower debt.",
            "edits": "bbp=bm -> bbp=rho_bmp*bbp(-1)+(1-rho_bmp)*bm; add rho_bmp",
            "text": add_rho_param(replace_once(v1, old_bbp, bbp_stock)),
        },
        {
            "variant_id": "d398_v8_dynamic_budget_bbp_stock",
            "base": "D397_V1",
            "closure_family": "dynamic_budget_plus_private_asset_stock",
            "description": "Dynamic borrower budget plus bank private-loan asset stock smoothing.",
            "edits": "dynamic budget; bbp stock smoothing; add rho_bmp",
            "text": add_rho_param(replace_once(borrower_dynamic(v1), old_bbp, bbp_stock)),
        },
        {
            "variant_id": "d398_v9_asset_budget_identity",
            "base": "D397_V1",
            "closure_family": "asset_side_budget_identity",
            "description": "Budget uses bank-held private-loan asset rather than borrower liability in current issuance term.",
            "edits": "static budget -> asset-side budget identity",
            "text": replace_once(v1, old_budget, static_budget_identity),
        },
        {
            "variant_id": "d398_v10_mu_scaling_dynamic_budget",
            "base": "D397_V3",
            "closure_family": "D397_mu_scaling_plus_dynamic_budget",
            "description": "Best D397 mu-scaling variant plus dynamic borrower budget.",
            "edits": "dynamic borrower budget on D397 V3",
            "text": borrower_dynamic(v3),
        },
        {
            "variant_id": "d398_v11_baa_long_bond_dynamic_budget",
            "base": "D397_V5",
            "closure_family": "D397_measurement_plus_dynamic_budget",
            "description": "Best D397 BAA-over-long-bond measurement variant plus dynamic borrower budget.",
            "edits": "dynamic borrower budget on D397 V5",
            "text": borrower_dynamic(v5),
        },
    ]

    rows: list[dict[str, str]] = []
    for spec in specs:
        path = LOCAL / f"{spec['variant_id']}.yaml"
        path.write_text(spec["text"], encoding="utf-8")
        rows.append({
            "variant_id": spec["variant_id"],
            "path": str(path.relative_to(ROOT)),
            "base": spec["base"],
            "closure_family": spec["closure_family"],
            "description": spec["description"],
            "edits": spec["edits"],
            "claim_boundary": "Appendix L single-root mechanics diagnostic only",
        })
    write_tsv(VARIANT_TABLE, rows, ["variant_id", "path", "base", "closure_family", "description", "edits", "claim_boundary"])
    return rows


def parse_bk_gap(message: str) -> tuple[str, str, str]:
    match = re.search(r"B-K condition not satisfied: (\d+) states but (\d+) Evs inside the unit circle", message)
    if not match:
        return "", "", ""
    states = int(match.group(1))
    stable = int(match.group(2))
    return str(states), str(stable), str(stable - states)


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
        "stable_root_count": "",
        "bk_gap_stable_minus_states": "",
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
        if vv is not None:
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
        states, stable, gap = parse_bk_gap(str(exc))
        row["state_count"] = states
        row["stable_root_count"] = stable
        row["bk_gap_stable_minus_states"] = gap
        row["traceback_tail"] = "\n".join(traceback.format_exc().splitlines()[-35:])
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

    write_closure_table()
    variants = generate_variants()
    setup_rows: list[dict[str, object]] = [setup_candidate("baseline", BASE)]
    for variant in variants:
        setup_rows.append(setup_candidate(variant["variant_id"], ROOT / variant["path"]))

    fields = [
        "candidate",
        "yaml",
        "parse_status",
        "data_status",
        "setup_status",
        "observables",
        "data_rows",
        "state_count",
        "stable_root_count",
        "bk_gap_stable_minus_states",
        "prior_count",
        "seconds",
        "error_type",
        "error",
        "traceback_tail",
    ]
    write_tsv(SETUP_TABLE, setup_rows, fields)

    baseline_pass = any(row["candidate"] == "baseline" and row["setup_status"] == "pass" for row in setup_rows)
    passing = [row for row in setup_rows if str(row["candidate"]).startswith("d398_") and row["setup_status"] == "pass"]
    bk_rows = [row for row in setup_rows if row.get("error_type") == "ValueError" and row.get("bk_gap_stable_minus_states") != ""]
    best_gap = min((abs(int(row["bk_gap_stable_minus_states"])) for row in bk_rows), default=None)
    best_candidates = [
        row["candidate"]
        for row in bk_rows
        if best_gap is not None and abs(int(row["bk_gap_stable_minus_states"])) == best_gap
    ]

    if not baseline_pass:
        verdict = "D398_BASELINE_RUNTIME_ENVIRONMENT_REGRESSED"
        next_frontier = "repair runtime environment before Appendix L claims"
    elif passing:
        verdict = "D398_APPENDIX_L_SINGLE_ROOT_SETUP_PASS_NOMINATED"
        next_frontier = "D399 bounded finite loglike/mechanics preflight for first passing D398 variant"
    elif best_gap == 1:
        verdict = "D398_APPENDIX_L_SINGLE_ROOT_REMAINS_BLOCKED"
        next_frontier = "audit source/YAML lead-lag incidence and pydsge state classification before more variants"
    else:
        verdict = "D398_APPENDIX_L_CLOSURE_WORSENED_OR_PARSE_BLOCKED"
        next_frontier = "retreat to D397 one-root family and inspect failed D398 parse/data rows"

    result = {
        "verdict": verdict,
        "baseline_pass": baseline_pass,
        "passing_variants": [row["candidate"] for row in passing],
        "best_abs_bk_gap": best_gap,
        "best_bk_gap_candidates": best_candidates,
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
        f"""# D398 Appendix L Single-Root Closure Result

Date: 2026-07-04 HKT

Verdict:

```text
{verdict}
```

D398 tested borrower-debt/private-loan stock closures against the D397 one-root
Appendix L family. The closure table is in
`run/d398_borrower_stock_closure_table.tsv`, the variant matrix is in
`run/d398_variant_matrix.tsv`, and bounded pydsge parse/setup diagnostics are
in `run/d398_parse_setup_table.tsv`.

Baseline setup status: {"pass" if baseline_pass else "fail"}.

Passing repair variants: {", ".join(str(row["candidate"]) for row in passing) if passing else "none"}.

Best absolute BK gap: {best_gap if best_gap is not None else "N/A"}.

Best BK-gap candidates: {", ".join(map(str, best_candidates)) if best_candidates else "none"}.

Next frontier: {next_frontier}.

Nonclaims: D398 is parser/setup mechanics only. It does not establish exact
Appendix L code, likelihood validity, posterior convergence, Table L/Figure
L.21 replication, paper error, or final BGS completion.
""",
        encoding="utf-8",
    )

    READOUT.write_text(
        f"""# Senior-PI Readout: D398 Appendix L

Verdict: `{verdict}`.

Baseline setup status: {"pass" if baseline_pass else "fail"}.

Passing repair variants: {", ".join(str(row["candidate"]) for row in passing) if passing else "none"}.

Best absolute BK gap: {best_gap if best_gap is not None else "N/A"}.

The next scientifically legitimate step is: {next_frontier}.

This is a phase result, not overall BGS goal completion.
""",
        encoding="utf-8",
    )

    NODE_CARD.write_text(
        f"""# D398 Node 001: Appendix L Single-Root Closure

Hypothesis: D397's one-root BK gap is caused by a missing
borrower-debt/private-loan stock closure after the bank balance-sheet/net-worth
terms were repaired.

Result: `{verdict}`.

Evidence:

- `run/d398_borrower_stock_closure_table.tsv`
- `run/d398_variant_matrix.tsv`
- `run/d398_parse_setup_table.tsv`

Next frontier: {next_frontier}.

Claim boundary: parser/setup mechanics only; not exact Appendix L replication.
""",
        encoding="utf-8",
    )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

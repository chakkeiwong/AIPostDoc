#!/usr/bin/env python3
"""D397 bounded Appendix L source-closure localizer.

This is a parser/setup diagnostic only. It creates package-local YAML variants
from D396 and tests whether source-led closure repairs change the pydsge BK
gap. It does not run likelihood, posterior sampling, or counterfactuals.
"""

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
D396 = CORPUS / "08_foundation_model/bgs_d396_appendix_l_bk_timing_closure_repair_2026_07_04"
PKG = CORPUS / "08_foundation_model/bgs_d397_appendix_l_bk_source_closure_localizer_2026_07_04"
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
NODE_CARDS = PKG / "node_cards"

D396_BASE = D396 / "local_inputs/d396_baseline_bgs_rnk_exo.yaml"
D396_V1 = D396 / "local_inputs/d396_v1_static_budget.yaml"
D396_V2 = D396 / "local_inputs/d396_v2_static_budget_contemporaneous_qp.yaml"
D396_V3 = D396 / "local_inputs/d396_v3_static_budget_forward_rp.yaml"
D396_DATA = D396 / "local_inputs/BGS_est_data_d396.csv"

BASE = LOCAL / "d397_baseline_bgs_rnk_exo.yaml"
DATA = LOCAL / "BGS_est_data_d397.csv"

RESULT_JSON = RUN / "d397_appendix_l_bk_source_closure_localizer_result.json"
SETUP_TABLE = RUN / "d397_parse_setup_table.tsv"
VARIANT_TABLE = RUN / "d397_variant_matrix.tsv"
ANCHOR_TABLE = RUN / "d397_source_closure_anchor_table.tsv"
COMPAT_PATH = RUN / "d397_compatibility_shim_report.tsv"
PHASE_RESULT = PKG / "d397_phase_result.md"
READOUT = PKG / "senior_pi_readout_d397.md"
NODE_CARD = NODE_CARDS / "d397_node_001_source_closure_localizer.md"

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
        raise ValueError(f"anchor not found for insertion: {anchor}")
    return text.replace(anchor, anchor + "\n" + inserted, 1)


def replace_vars(text: str, old_vars: str, new_vars: str) -> str:
    if old_vars not in text:
        raise ValueError("variable declaration fragment not found")
    return text.replace(old_vars, new_vars, 1)


def write_anchor_table() -> None:
    rows = [
        {
            "anchor_id": "D397_ANCHOR_001",
            "source": "BGS Appendix L.7",
            "source_claim": "bank balance sheet includes QP*private-loan assets",
            "d396_status": "private loan added to leverage only, not baseline net-worth/new-banker stock",
            "d397_closure_family": "bank_balance_sheet_stock_closure",
        },
        {
            "anchor_id": "D397_ANCHOR_002",
            "source": "BGS Appendix L.8",
            "source_claim": "bank net worth includes private-loan return on lagged private-loan holdings",
            "d396_status": "private-loan return not added to net-worth law",
            "d397_closure_family": "net_worth_return_closure",
        },
        {
            "anchor_id": "D397_ANCHOR_003",
            "source": "BGS Appendix L.14/L.21",
            "source_claim": "nu_p is private-loan shadow value and continuation equation",
            "d396_status": "adds mu equation for private loans and nu_p continuation, potentially overwriting benchmark mu semantics",
            "d397_closure_family": "private_loan_shadow_value_closure",
        },
        {
            "anchor_id": "D397_ANCHOR_004",
            "source": "BGS Appendix L.2",
            "source_claim": "Moody's BAA spread is the loan-spread observable",
            "d396_status": "BAASpread mapped to excess_return_p = rp(+1)-rd",
            "d397_closure_family": "measurement_definition_closure",
        },
    ]
    write_tsv(ANCHOR_TABLE, rows, ["anchor_id", "source", "source_claim", "d396_status", "d397_closure_family"])


def generate_variants() -> list[dict[str, str]]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    shutil.copy2(D396_BASE, BASE)
    shutil.copy2(D396_DATA, DATA)

    v1 = D396_V1.read_text(encoding="utf-8")
    v2 = D396_V2.read_text(encoding="utf-8")
    v3 = D396_V3.read_text(encoding="utf-8")

    old_n = "    ~ n*N_Y = theta/gamma*(RK*KB_Y*rk +(RK-R)*KB_Y*(q(-1) + kb(-1)) + RB*QB*BB_Y*rb + (RB-R)*QB*BB_Y*(qb(-1) + bb(-1)) + (R-RCBL)/Y*cbl(-1) - R*D_Y*rd(-1)+ n(-1)*R*N_Y) + nn*N_N"
    new_n = "    ~ n*N_Y = theta/gamma*(RK*KB_Y*rk +(RK-R)*KB_Y*(q(-1) + kb(-1)) + RB*QB*BB_Y*rb + (RB-R)*QB*BB_Y*(qb(-1) + bb(-1)) + RP*QP*BBP_Y*rp + (RP-R)*QP*BBP_Y*(qp(-1) + bbp(-1)) + (R-RCBL)/Y*cbl(-1) - R*D_Y*rd(-1)+ n(-1)*R*N_Y) + nn*N_N # D397 L.8 private-loan net-worth closure"
    old_nn = "    ~ nn*N_N = omega/gamma*(KB_Y*(q(-1)+k(-1)) + QB*BB_Y*(qb(-1)+b(-1)))"
    new_nn = "    ~ nn*N_N = omega/gamma*(KB_Y*(q(-1)+k(-1)) + QB*BB_Y*(qb(-1)+b(-1)) + QP*BBP_Y*(qp(-1)+bbp(-1))) # D397 L.7 new-banker private-loan stock closure"
    old_ny = "    N_Y     : (KB_Y + QB*BB_Y)/LEV # banks' net worth"
    new_ny = "    N_Y     : (KB_Y + QB*BB_Y + QP*BBP_Y)/LEV # D397 L.7 private-loan balance-sheet net worth"
    old_dy = "    D_Y     : (KB_Y+QB*BB_Y)*(1-1/LEV) # banks' deposits  "
    new_dy = "    D_Y     : (KB_Y+QB*BB_Y+QP*BBP_Y)*(1-1/LEV) # D397 L.7 private-loan balance-sheet deposits  "
    old_no = "    N_O     : theta/gamma*(RK*KB_Y+RB*QB*BB_Y-R*D_Y) # net worth of old bankers"
    new_no = "    N_O     : theta/gamma*(RK*KB_Y+RB*QB*BB_Y+RP*QP*BBP_Y-R*D_Y) # D397 L.8 old banker net worth with private loans"
    old_nn_pf = "    N_N     : N_Y-N_O # net worth of new bankers"
    old_omega = "    omega   : N_N/(KB_Y/gamma+QB*BB_Y/gamma) # parameter for initial net worth for new bankers"
    new_omega = "    omega   : N_N/(KB_Y/gamma+QB*BB_Y/gamma+QP*BBP_Y/gamma) # D397 L.7 new banker private-loan stock"
    old_asset_growth = "    asset_growth : ((RK-R)*KB_Y+(RB-R)*QB*BB_Y+R*N_Y)/N_Y*gamma # growth rate of assets of old bankers"
    new_asset_growth = "    asset_growth : ((RK-R)*KB_Y+(RB-R)*QB*BB_Y+(RP-R)*QP*BBP_Y+R*N_Y)/N_Y*gamma # D397 L.8 private-loan asset growth"
    old_lamb_p = "    lamb_p_private : NU_P*(1+MU)/MU # D394 Appendix L approximation private-loan divertibility"
    source_lamb_p = "    lamb_p_private : (RB-R)/(RK-R)*LAMB_K + ((RP-RB)/(RK-R))*0.5*LAMB_K # D397 ordering-preserving lambda_b<lambda_p<lambda_k diagnostic"
    old_mu_private = "    ~ mu = lamb_p_private/(lamb_p_private-NU_P)*nu_p"
    nu_p_foc_identity = "    ~ nu_p = (NU_P/LAMB_K)*nu_k # D397 balanced L.14 diagnostic using benchmark mu-implied scaling"
    old_excess_p = "    ~ excess_return_p = rp(+1)-rd"
    excess_p_vs_b = "    ~ excess_return_p = rp(+1)-rb(+1) # D397 BAA spread over long government yield diagnostic"
    excess_p_current = "    ~ excess_return_p = rp-rd # D397 current-period BAA spread diagnostic"
    old_vars = ", cm, lm, bm, bbp, qp, rp, nu_p, excess_return_p]"
    vars_without_nup = ", cm, lm, bm, bbp, qp, rp, excess_return_p]"
    old_nup = "    ~ nu_p*NU_P = betabar*OM*((RP-R)*omeg(+1) + rp(+1)*RP - rd*R)"
    nup_as_def = "    ~ nu_p = rp(+1)-rd # D397 definition-style private-loan value diagnostic"
    old_return = "    ~ RP*rp = kappa_p*qp - RP*qp(-1)"
    current_return = "    ~ RP*rp = kappa_p*qp - RP*qp # D397 current private-loan price diagnostic"

    def bank_stock_closure(text: str) -> str:
        out = text
        for old, new in [
            (old_n, new_n),
            (old_nn, new_nn),
            (old_ny, new_ny),
            (old_dy, new_dy),
            (old_no, new_no),
            (old_omega, new_omega),
            (old_asset_growth, new_asset_growth),
        ]:
            out = replace_once(out, old, new)
        return out

    specs: list[dict[str, str]] = []

    specs.append({
        "variant_id": "d397_v0_d396_v1_replay",
        "base": "D396_V1",
        "closure_family": "comparator",
        "description": "D396 V1 replay: static borrower budget with original private-loan closure.",
        "edits": "none",
        "text": v1,
    })
    specs.append({
        "variant_id": "d397_v1_bank_stock_closure",
        "base": "D396_V1",
        "closure_family": "L.7_L.8_bank_stock_net_worth",
        "description": "Add private-loan stock/return to bank net-worth and steady-state balance-sheet quantities.",
        "edits": "n, nn, N_Y, D_Y, N_O, omega, asset_growth include QP*BBP_Y/RP terms",
        "text": bank_stock_closure(v1),
    })
    specs.append({
        "variant_id": "d397_v2_bank_stock_plus_lambda_order",
        "base": "D396_V1",
        "closure_family": "L.7_L.8_plus_L.14_lambda_order",
        "description": "V1 plus an ordering-preserving private-loan divertibility diagnostic between lambda_b and lambda_k.",
        "edits": "bank stock closure plus lamb_p_private ordering formula",
        "text": replace_once(bank_stock_closure(v1), old_lamb_p, source_lamb_p),
    })
    specs.append({
        "variant_id": "d397_v3_bank_stock_mu_scaling",
        "base": "D396_V1",
        "closure_family": "L.14_mu_semantics",
        "description": "V1 plus replace duplicate private-loan mu equation with balanced nu_p-nu_k scaling identity.",
        "edits": "bank stock closure; private-loan mu row replaced by nu_p scaling",
        "text": replace_once(bank_stock_closure(v1), old_mu_private, nu_p_foc_identity),
    })
    specs.append({
        "variant_id": "d397_v4_no_nup_use_rp_spread",
        "base": "D396_V1",
        "closure_family": "drop_separate_nu_p_with_balanced_spread_closure",
        "description": "Remove nu_p as a separate jump variable and use the private-loan spread definition as its closure replacement.",
        "edits": "remove nu_p declaration and rows; add no new equation count imbalance",
        "text": remove_once(remove_once(replace_vars(bank_stock_closure(v1), old_vars, vars_without_nup), old_mu_private), old_nup),
    })
    specs.append({
        "variant_id": "d397_v5_bank_stock_baa_over_long_bond",
        "base": "D396_V1",
        "closure_family": "measurement_definition",
        "description": "V1 plus BAA/private-loan spread measured over long government return rather than deposit return.",
        "edits": "bank stock closure; excess_return_p = rp(+1)-rb(+1)",
        "text": replace_once(bank_stock_closure(v1), old_excess_p, excess_p_vs_b),
    })
    specs.append({
        "variant_id": "d397_v6_current_spread_current_price",
        "base": "D396_V1",
        "closure_family": "current_timing_measurement",
        "description": "Current-period price and spread timing diagnostic.",
        "edits": "bank stock closure; return qp(-1)->qp; excess_return_p current",
        "text": replace_once(replace_once(bank_stock_closure(v1), old_return, current_return), old_excess_p, excess_p_current),
    })
    specs.append({
        "variant_id": "d397_v7_v2_bank_stock",
        "base": "D396_V2",
        "closure_family": "D396_price_timing_plus_bank_stock",
        "description": "D396 V2 contemporaneous price variant plus bank stock/net-worth closure.",
        "edits": "bank stock closure on V2",
        "text": bank_stock_closure(v2),
    })
    specs.append({
        "variant_id": "d397_v8_v3_bank_stock",
        "base": "D396_V3",
        "closure_family": "D396_forward_return_plus_bank_stock",
        "description": "D396 V3 forward return variant plus bank stock/net-worth closure.",
        "edits": "bank stock closure on V3",
        "text": bank_stock_closure(v3),
    })
    specs.append({
        "variant_id": "d397_v9_nup_definition",
        "base": "D396_V1",
        "closure_family": "nu_p_definition_diagnostic",
        "description": "Replace L.21-style nu_p continuation with a definition-style spread diagnostic.",
        "edits": "bank stock closure; nu_p continuation -> nu_p spread definition",
        "text": replace_once(bank_stock_closure(v1), old_nup, nup_as_def),
    })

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
            "claim_boundary": "Appendix L approximation closure diagnostic only",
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

    write_anchor_table()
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
    passing = [row for row in setup_rows if str(row["candidate"]).startswith("d397_") and row["setup_status"] == "pass"]
    bk_rows = [row for row in setup_rows if row.get("error_type") == "ValueError" and row.get("bk_gap_stable_minus_states") != ""]
    best_gap = min((abs(int(row["bk_gap_stable_minus_states"])) for row in bk_rows), default=None)
    best_candidates = [
        row["candidate"]
        for row in bk_rows
        if best_gap is not None and abs(int(row["bk_gap_stable_minus_states"])) == best_gap
    ]

    if not baseline_pass:
        verdict = "D397_BASELINE_RUNTIME_ENVIRONMENT_REGRESSED"
        next_frontier = "repair runtime environment before Appendix L claims"
    elif passing:
        verdict = "D397_APPENDIX_L_SOURCE_CLOSURE_SETUP_PASS_NOMINATED"
        next_frontier = "run bounded finite-loglike/mechanics preflight for the first passing D397 variant"
    elif best_gap == 1:
        verdict = "D397_APPENDIX_L_SOURCE_CLOSURE_REMAINS_ONE_ROOT_SHORT"
        next_frontier = "create D398 focused single-root closure node from best D397 variants"
    else:
        verdict = "D397_APPENDIX_L_SOURCE_CLOSURE_REMAINS_BLOCKED"
        next_frontier = "inspect non-BK parse/data failures and source-led closure families before more variants"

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
        f"""# D397 Appendix L BK Source-Closure Localizer Result

Date: 2026-07-04 HKT

Verdict:

```text
{verdict}
```

D397 reran the baseline comparator and source-led Appendix L closure variants.
The closure anchors are in `run/d397_source_closure_anchor_table.tsv`, the
variant matrix is in `run/d397_variant_matrix.tsv`, and bounded pydsge
parse/setup diagnostics are in `run/d397_parse_setup_table.tsv`.

Baseline setup status: {"pass" if baseline_pass else "fail"}.

Passing repair variants: {", ".join(str(row["candidate"]) for row in passing) if passing else "none"}.

Best absolute BK gap: {best_gap if best_gap is not None else "N/A"}.

Best BK-gap candidates: {", ".join(map(str, best_candidates)) if best_candidates else "none"}.

Next frontier: {next_frontier}.

Nonclaims: D397 is parser/setup mechanics only. It does not establish exact
Appendix L code, likelihood validity, posterior convergence, Table L/Figure
L.21 replication, paper error, or final BGS completion.
""",
        encoding="utf-8",
    )

    READOUT.write_text(
        f"""# Senior-PI Readout: D397 Appendix L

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
        f"""# D397 Node 001: Appendix L Source-Closure Localizer

Hypothesis: the D396 BK mismatch is caused by an incomplete source closure in
Appendix L's borrower/private-loan block, especially L.7--L.8 bank
balance-sheet/net-worth terms or L.14/L.21 private-loan shadow-value semantics.

Result: `{verdict}`.

Evidence:

- `run/d397_source_closure_anchor_table.tsv`
- `run/d397_variant_matrix.tsv`
- `run/d397_parse_setup_table.tsv`

Next frontier: {next_frontier}.

Claim boundary: parser/setup mechanics only; not exact Appendix L replication.
""",
        encoding="utf-8",
    )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""D400 bounded Appendix L hybrid jump-companion diagnostics."""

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
D398 = CORPUS / "08_foundation_model/bgs_d398_appendix_l_single_root_closure_2026_07_04"
PKG = CORPUS / "08_foundation_model/bgs_d400_appendix_l_hybrid_jump_companion_2026_07_04"
RUN = PKG / "run"
LOCAL = PKG / "local_inputs"
NODE_CARDS = PKG / "node_cards"

D398_BASE = D398 / "local_inputs/d398_baseline_bgs_rnk_exo.yaml"
D398_STATIC = D398 / "local_inputs/d398_v0_d397_v1_replay.yaml"
D398_DYNAMIC = D398 / "local_inputs/d398_v1_dynamic_borrower_budget.yaml"
D398_DATA = D398 / "local_inputs/BGS_est_data_d398.csv"

BASE = LOCAL / "d400_baseline_bgs_rnk_exo.yaml"
DATA = LOCAL / "BGS_est_data_d400.csv"

RESULT_JSON = RUN / "d400_appendix_l_hybrid_jump_companion_result.json"
SETUP_TABLE = RUN / "d400_parse_setup_table.tsv"
VARIANT_TABLE = RUN / "d400_variant_matrix.tsv"
COMPANION_TABLE = RUN / "d400_jump_companion_rationale.tsv"
COMPAT_PATH = RUN / "d400_compatibility_shim_report.tsv"
PHASE_RESULT = PKG / "d400_phase_result.md"
READOUT = PKG / "senior_pi_readout_d400.md"
NODE_CARD = NODE_CARDS / "d400_node_001_hybrid_jump_companion.md"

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


def insert_after(text: str, anchor: str, inserted: str) -> str:
    if anchor not in text:
        raise ValueError(f"anchor not found: {anchor}")
    return text.replace(anchor, anchor + "\n" + inserted, 1)


def write_companion_table() -> None:
    rows = [
        {"companion_id": "D400_COMP_001", "source_anchor": "private-loan price-yield relation after L.1", "tested_object": "qp(+1)", "rationale": "price/yield relation may need one forward price companion when bm is lagged"},
        {"companion_id": "D400_COMP_002", "source_anchor": "L.21 private-loan shadow value", "tested_object": "nu_p(+1)", "rationale": "bank value coefficient may be a continuation object rather than a static current object"},
        {"companion_id": "D400_COMP_003", "source_anchor": "L.7/L.8 private-loan assets", "tested_object": "bbp(+1)", "rationale": "bank asset stock timing may supply the missing jump/predetermined pairing"},
        {"companion_id": "D400_COMP_004", "source_anchor": "L.4/L.6 borrower Euler", "tested_object": "rp(+1) timing", "rationale": "borrower Euler already contains forward private-loan return; companion timing may need current-vs-forward split"},
    ]
    write_tsv(COMPANION_TABLE, rows, ["companion_id", "source_anchor", "tested_object", "rationale"])


def generate_variants() -> list[dict[str, str]]:
    LOCAL.mkdir(parents=True, exist_ok=True)
    shutil.copy2(D398_BASE, BASE)
    shutil.copy2(D398_DATA, DATA)
    static = D398_STATIC.read_text(encoding="utf-8")
    dynamic = D398_DYNAMIC.read_text(encoding="utf-8")

    old_return = "    ~ RP*rp = kappa_p*qp - RP*qp(-1)"
    forward_price_return = "    ~ RP*rp = kappa_p*qp(+1) - RP*qp(-1) # D400 forward private-loan price companion"
    forward_return_price = "    ~ RP*rp(+1) = kappa_p*qp(+1) - RP*qp # D400 forward return-price companion"
    old_nup = "    ~ nu_p*NU_P = betabar*OM*((RP-R)*omeg(+1) + rp(+1)*RP - rd*R)"
    nup_forward = "    ~ nu_p(+1)*NU_P = betabar*OM*((RP-R)*omeg(+1) + rp(+1)*RP - rd*R) # D400 forward nu_p companion diagnostic"
    nup_lag_current = "    ~ nu_p*NU_P = betabar*OM*((RP-R)*omeg(+1) + rp*RP - rd*R) # D400 current rp in nu_p continuation"
    old_bbp = "    ~ bbp = bm"
    bbp_forward = "    ~ bbp(+1) = bm # D400 forward bank private-loan asset companion"
    old_spread = "    ~ excess_return_p = rp(+1)-rd"
    spread_current = "    ~ excess_return_p = rp-rd # D400 current spread companion"
    spread_forward_bond = "    ~ excess_return_p = rp(+1)-rb(+1) # D400 private-loan over long-bond companion"
    old_cm = "    ~ cm = (h/gamma)/(1+h/gamma)*cm(-1) + (1/(1+h/gamma))*cm(1) + ((sig_c-1)*c_2/(sig_c*(1+h/gamma)))*(lm-lm(1)) - (1-h/gamma)/(sig_c*(1+h/gamma))*(rp(+1)-Pi(+1)+u) + theta_debt*gamma_debt*bm"
    cm_current_rp = "    ~ cm = (h/gamma)/(1+h/gamma)*cm(-1) + (1/(1+h/gamma))*cm(1) + ((sig_c-1)*c_2/(sig_c*(1+h/gamma)))*(lm-lm(1)) - (1-h/gamma)/(sig_c*(1+h/gamma))*(rp-Pi(+1)+u) + theta_debt*gamma_debt*bm # D400 current borrower loan return diagnostic"
    companion_qp_expect = "    ~ qp(+1) = qp # D400 explicit price expectation companion diagnostic"
    companion_nup_expect = "    ~ nu_p(+1) = nu_p # D400 explicit shadow-value expectation companion diagnostic"

    specs = [
        {
            "variant_id": "d400_v0_dynamic_replay",
            "base": "D398_DYNAMIC",
            "companion_family": "comparator",
            "description": "D398 dynamic borrower budget replay.",
            "edits": "none",
            "text": dynamic,
        },
        {
            "variant_id": "d400_v1_forward_qp_return",
            "base": "D398_DYNAMIC",
            "companion_family": "price_yield_relation",
            "description": "Forward private-loan price in return equation.",
            "edits": "qp -> qp(+1) in return numerator",
            "text": replace_once(dynamic, old_return, forward_price_return),
        },
        {
            "variant_id": "d400_v2_forward_rp_qp",
            "base": "D398_DYNAMIC",
            "companion_family": "price_yield_relation",
            "description": "Forward private-loan return and price companion.",
            "edits": "rp(+1), qp(+1), qp current in return equation",
            "text": replace_once(dynamic, old_return, forward_return_price),
        },
        {
            "variant_id": "d400_v3_forward_nup",
            "base": "D398_DYNAMIC",
            "companion_family": "L.21_shadow_value_timing",
            "description": "Forward private-loan shadow value in L.21-style row.",
            "edits": "nu_p -> nu_p(+1)",
            "text": replace_once(dynamic, old_nup, nup_forward),
        },
        {
            "variant_id": "d400_v4_current_rp_in_nup",
            "base": "D398_DYNAMIC",
            "companion_family": "L.21_return_timing",
            "description": "Current private-loan return in nu_p continuation.",
            "edits": "rp(+1) -> rp inside nu_p continuation",
            "text": replace_once(dynamic, old_nup, nup_lag_current),
        },
        {
            "variant_id": "d400_v5_forward_bbp",
            "base": "D398_DYNAMIC",
            "companion_family": "L.7_asset_timing",
            "description": "Forward bank private-loan asset market-clearing companion.",
            "edits": "bbp=bm -> bbp(+1)=bm",
            "text": replace_once(dynamic, old_bbp, bbp_forward),
        },
        {
            "variant_id": "d400_v6_current_spread",
            "base": "D398_DYNAMIC",
            "companion_family": "measurement_timing",
            "description": "Current private-loan spread measurement.",
            "edits": "excess_return_p = rp-rd",
            "text": replace_once(dynamic, old_spread, spread_current),
        },
        {
            "variant_id": "d400_v7_private_over_long_bond",
            "base": "D398_DYNAMIC",
            "companion_family": "measurement_timing",
            "description": "Private-loan spread over long government return.",
            "edits": "excess_return_p = rp(+1)-rb(+1)",
            "text": replace_once(dynamic, old_spread, spread_forward_bond),
        },
        {
            "variant_id": "d400_v8_current_rp_borrower_euler",
            "base": "D398_DYNAMIC",
            "companion_family": "borrower_euler_return_timing",
            "description": "Current private-loan return in borrower Euler.",
            "edits": "rp(+1) -> rp in borrower Euler only",
            "text": replace_once(dynamic, old_cm, cm_current_rp),
        },
        {
            "variant_id": "d400_v9_static_plus_qp_expect",
            "base": "D398_STATIC",
            "companion_family": "explicit_expectation_companion",
            "description": "Static budget plus explicit forward price expectation equation.",
            "edits": "insert qp(+1)=qp companion",
            "text": insert_after(static, old_return, companion_qp_expect),
        },
        {
            "variant_id": "d400_v10_static_plus_nup_expect",
            "base": "D398_STATIC",
            "companion_family": "explicit_expectation_companion",
            "description": "Static budget plus explicit forward shadow-value expectation equation.",
            "edits": "insert nu_p(+1)=nu_p companion",
            "text": insert_after(static, old_nup, companion_nup_expect),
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
            "companion_family": spec["companion_family"],
            "description": spec["description"],
            "edits": spec["edits"],
            "claim_boundary": "Appendix L hybrid jump-companion mechanics diagnostic only",
        })
    write_tsv(VARIANT_TABLE, rows, ["variant_id", "path", "base", "companion_family", "description", "edits", "claim_boundary"])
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

    write_companion_table()
    variants = generate_variants()
    setup_rows: list[dict[str, object]] = [setup_candidate("baseline", BASE)]
    for variant in variants:
        setup_rows.append(setup_candidate(variant["variant_id"], ROOT / variant["path"]))

    fields = ["candidate", "yaml", "parse_status", "data_status", "setup_status", "observables", "data_rows", "state_count", "stable_root_count", "bk_gap_stable_minus_states", "prior_count", "seconds", "error_type", "error", "traceback_tail"]
    write_tsv(SETUP_TABLE, setup_rows, fields)

    baseline_pass = any(row["candidate"] == "baseline" and row["setup_status"] == "pass" for row in setup_rows)
    passing = [row for row in setup_rows if str(row["candidate"]).startswith("d400_") and row["setup_status"] == "pass"]
    bk_rows = [row for row in setup_rows if row.get("error_type") == "ValueError" and row.get("bk_gap_stable_minus_states") != ""]
    best_gap = min((abs(int(row["bk_gap_stable_minus_states"])) for row in bk_rows), default=None)
    best_candidates = [row["candidate"] for row in bk_rows if best_gap is not None and abs(int(row["bk_gap_stable_minus_states"])) == best_gap]

    if not baseline_pass:
        verdict = "D400_BASELINE_RUNTIME_ENVIRONMENT_REGRESSED"
        next_frontier = "repair runtime environment before Appendix L claims"
    elif passing:
        verdict = "D400_APPENDIX_L_HYBRID_COMPANION_SETUP_PASS_NOMINATED"
        next_frontier = "D401 bounded finite loglike/mechanics preflight for first passing D400 variant"
    elif best_gap == 1:
        verdict = "D400_APPENDIX_L_HYBRID_COMPANION_REMAINS_ONE_ROOT_BLOCKED"
        next_frontier = "seek pydsge internal state-classification or external Appendix L code evidence; no more blind variants"
    else:
        verdict = "D400_APPENDIX_L_HYBRID_COMPANION_PARSE_OR_WORSE_BLOCKED"
        next_frontier = "inspect parse failures and retreat to D399 incidence audit"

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
        f"""# D400 Appendix L Hybrid Jump-Companion Result

Date: 2026-07-04 HKT

Verdict:

```text
{verdict}
```

D400 tested source-led hybrid jump companions after D399 localized the BK sign
flip to the introduction of `bm(-1)`. The companion rationale table is in
`run/d400_jump_companion_rationale.tsv`, the variant matrix is in
`run/d400_variant_matrix.tsv`, and bounded pydsge parse/setup diagnostics are
in `run/d400_parse_setup_table.tsv`.

Baseline setup status: {"pass" if baseline_pass else "fail"}.

Passing repair variants: {", ".join(str(row["candidate"]) for row in passing) if passing else "none"}.

Best absolute BK gap: {best_gap if best_gap is not None else "N/A"}.

Best BK-gap candidates: {", ".join(map(str, best_candidates)) if best_candidates else "none"}.

Next frontier: {next_frontier}.

Nonclaims: D400 is parser/setup mechanics only. It does not establish exact
Appendix L code, likelihood validity, posterior convergence, Table L/Figure
L.21 replication, paper error, or final BGS completion.
""",
        encoding="utf-8",
    )

    READOUT.write_text(
        f"""# Senior-PI Readout: D400 Appendix L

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
        f"""# D400 Node 001: Appendix L Hybrid Jump Companion

Hypothesis: Once `bm(-1)` is preserved in the borrower budget, pydsge needs one
source-led forward/private-loan jump companion to satisfy BK determinacy.

Result: `{verdict}`.

Evidence:

- `run/d400_jump_companion_rationale.tsv`
- `run/d400_variant_matrix.tsv`
- `run/d400_parse_setup_table.tsv`

Next frontier: {next_frontier}.
""",
        encoding="utf-8",
    )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

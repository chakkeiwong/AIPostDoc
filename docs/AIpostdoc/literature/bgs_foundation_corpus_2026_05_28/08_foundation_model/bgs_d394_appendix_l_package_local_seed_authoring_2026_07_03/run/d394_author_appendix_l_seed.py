#!/usr/bin/env python3
"""Author D394 package-local Appendix L approximation seed.

The captured pydsge model spec is not strict YAML: pydsge accepts model rows
such as ``~ x = ...`` that PyYAML treats as syntax.  D394 therefore performs a
text-preserving package-local delta and only static checks.  It does not import
pydsge or run a model.
"""

from __future__ import annotations

import csv
import json
import re
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parents[7]
CORPUS = ROOT / "docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28"
CODE = CORPUS / "03_code_and_replication_sources"
D394 = CORPUS / "08_foundation_model/bgs_d394_appendix_l_package_local_seed_authoring_2026_07_03"
RUN = D394 / "run"
LOCAL = D394 / "local_inputs"
NODE_CARDS = D394 / "node_cards"

BASE_YAML = CODE / "bgs_rnk_exo.yaml"
BASE_DATA = CODE / "BGS_est_data.csv"
OUT_BASE_YAML = LOCAL / "d394_baseline_bgs_rnk_exo.yaml"
OUT_NODE_YAML = LOCAL / "d394_appendix_l_node001_baa_replace_small_stock.yaml"
OUT_DATA = LOCAL / "BGS_est_data_d394.csv"

NEW_VARS = [
    "cm",
    "lm",
    "bm",
    "bbp",
    "qp",
    "rp",
    "nu_p",
    "excess_return_p",
]


def write_tsv(path: Path, rows: list[dict[str, str]], fieldnames: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, delimiter="\t", fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow({key: row.get(key, "") for key in fieldnames})


def data_header(path: Path) -> list[str]:
    with path.open(encoding="utf-8", errors="replace") as f:
        return f.readline().strip().split(";")


def variable_list(text: str) -> list[str]:
    match = re.search(r"variables:\s*\[(.*?)\]", text, flags=re.DOTALL)
    if not match:
        return []
    return [part.strip() for part in match.group(1).replace("\n", " ").split(",") if part.strip()]


def replace_variable_list(text: str, variables: list[str]) -> str:
    new_line = "    variables: [" + ", ".join(variables) + "]"
    return re.sub(r"    variables:\s*\[.*?\]", new_line, text, count=1, flags=re.DOTALL)


def count_model_equations(text: str) -> int:
    match = re.search(r"  model:\n(?P<model>.*?)(?:\n  constraint:)", text, flags=re.DOTALL)
    if not match:
        return 0
    return sum(1 for line in match.group("model").splitlines() if line.strip().startswith("~"))


def observables(text: str) -> list[str]:
    match = re.search(r"  observables:\n(?P<obs>.*?)(?:\n\ncalibration:)", text, flags=re.DOTALL)
    if not match:
        return []
    keys = []
    for line in match.group("obs").splitlines():
        stripped = line.strip()
        if stripped and ":" in stripped and not stripped.startswith("#"):
            keys.append(stripped.split(":", 1)[0].strip())
    return keys


def insert_after_line(text: str, anchor: str, insertion: str) -> str:
    if insertion.strip() in text:
        return text
    if anchor not in text:
        raise RuntimeError(f"anchor not found: {anchor}")
    return text.replace(anchor, anchor + insertion, 1)


def insert_before_line(text: str, anchor: str, insertion: str) -> str:
    if insertion.strip() in text:
        return text
    if anchor not in text:
        raise RuntimeError(f"anchor not found: {anchor}")
    return text.replace(anchor, insertion + anchor, 1)


def main() -> None:
    RUN.mkdir(parents=True, exist_ok=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    NODE_CARDS.mkdir(parents=True, exist_ok=True)

    shutil.copy2(BASE_YAML, OUT_BASE_YAML)
    shutil.copy2(BASE_DATA, OUT_DATA)

    base_text = BASE_YAML.read_text(encoding="utf-8")
    node_text = base_text

    vars_before = variable_list(node_text)
    vars_after = vars_before[:]
    for var in NEW_VARS:
        if var not in vars_after:
            vars_after.append(var)
    node_text = replace_variable_list(node_text, vars_after)

    # Node 001 replaces the benchmark aggregate c/l equations.  This is the
    # minimal borrower/patient aggregation hypothesis from D393.
    node_text = node_text.replace(
        "    ~ l     = lamda*l_h2m+(1-lamda)*l_r \n",
        "    ~ l     = (1-chi)*l_r + chi*lm # D394 Appendix L approximation aggregation\n",
        1,
    )
    node_text = node_text.replace(
        "    ~ c     = lamda*c_h2m+(1-lamda)*c_r \n",
        "    ~ c     = (1-chi)*c_r + chi*cm # D394 Appendix L approximation aggregation\n",
        1,
    )

    borrower_rows = """\
    ## D394 Appendix L approximation node 001: borrower/private-loan block
    ## Approximation only; not author-equivalent Appendix L code.
    ~ cm = (h/gamma)/(1+h/gamma)*cm(-1) + (1/(1+h/gamma))*cm(1) + ((sig_c-1)*c_2/(sig_c*(1+h/gamma)))*(lm-lm(1)) - (1-h/gamma)/(sig_c*(1+h/gamma))*(rp(+1)-Pi(+1)+u) + theta_debt*gamma_debt*bm
    ~ wh = 1/(1-h/gamma)*(cm-h/gamma*cm(-1)) + sig_l*lm
    ~ bm = bm(-1) + cm - wh - lm
    ~ RP*rp = kappa_p*qp - RP*qp(-1)
    ~ excess_return_p = rp(+1)-rd
    ~ mu = lamb_p_private/(lamb_p_private-NU_P)*nu_p
    ~ nu_p*NU_P = betabar*OM*((RP-R)*omeg(+1) + rp(+1)*RP - rd*R)
    ~ bbp = bm

"""
    node_text = insert_before_line(node_text, "    ## fiscal equations\n", borrower_rows)

    leverage_old = "    ~ LEV*N_Y*(lev+n) = KB_Y*(q+kb) + QB*BB_Y*(qb+bb) # Leverage\n"
    leverage_new = (
        "    ~ LEV*N_Y*(lev+n) = KB_Y*(q+kb) + QB*BB_Y*(qb+bb) "
        "+ QP*BBP_Y*(qp+bbp) # D394 Appendix L approximation leverage\n"
    )
    if leverage_old in node_text:
        node_text = node_text.replace(leverage_old, leverage_new, 1)
    else:
        raise RuntimeError("benchmark leverage row not found")

    node_text = node_text.replace(
        "    GZSpread  : mean_spread + excessreturnkb\n",
        "    BAASpread : mean_spread + excess_return_p # D394 Node 001 replaces GZSpread\n",
        1,
    )

    node_text = insert_after_line(
        node_text,
        "    RK      : RB + mean_spread/100 # real rate on capital assets/loans (motivated by AAA10T-spread and 10Y-2YTreasury spread)\n",
        "    RP      : RB + ppremium/100 # D394 Appendix L approximation: private-loan return\n"
        "    QP      : xi_p/(RP-kappa_p) # D394 Appendix L approximation: private-loan price\n",
    )
    node_text = insert_after_line(
        node_text,
        "    KB_Y    : K_Y*0.5\n",
        "    BBP_Y   : 0.10*(KB_Y+QB*BB_Y)/QP # D394 Node 001 small private-loan stock share\n"
        "    BMP_Y   : BBP_Y\n",
    )
    node_text = insert_after_line(
        node_text,
        "    NU_K    : betabar*OM*(RK-R) # shadow value of capital holdings\n",
        "    NU_P    : betabar*OM*(RP-R) # D394 Appendix L approximation private-loan shadow value\n"
        "    lamb_p_private : NU_P*(1+MU)/MU # D394 Appendix L approximation private-loan divertibility\n",
    )
    node_text = insert_after_line(
        node_text,
        "    r_c     : 0.04 # coupon on consols (gov.bonds)\n",
        "    xi_p    : 0.04 # D394 Appendix L private-loan coupon approximation\n"
        "    kappa_p : 0.975 # D394 Appendix L private-loan decay\n"
        "    theta_debt : 0.000001 # D394 local small debt-disutility weight\n"
        "    gamma_debt : 1.0 # D394 local debt-stability elasticity\n",
    )
    node_text = insert_after_line(
        node_text,
        "    mean_spread : 0.5739 # GZspread average: 1998Q1-2007Q4 \n",
        "    ppremium : 0.10 # D394 Appendix L prior mean approximation\n"
        "    chi : 0.30 # D394 Appendix L borrower-share prior mean approximation\n",
    )
    node_text = insert_after_line(
        node_text,
        "    mean_spread      : [normal,0.5,0.1]\n",
        "    ppremium         : [gamma,0.1,0.03] # D394 Appendix L approximation\n"
        "    chi              : [beta,0.3,0.1] # D394 Appendix L approximation\n",
    )
    node_text += """

# D394 node metadata:
# node_id: D393_NODE_001
# node_name: minimal_borrower_baa_replace_small_stock
# claim_boundary: approximation node, not author-equivalent Appendix L implementation.
# nonclaims: no posterior replication; no Table L/Figure L.21 replication; no paper-error claim.
"""

    OUT_NODE_YAML.write_text(node_text, encoding="utf-8")

    header = data_header(OUT_DATA)
    base_obs = observables(base_text)
    node_obs = observables(node_text)
    base_eqs = count_model_equations(base_text)
    node_eqs = count_model_equations(node_text)
    added_eqs = node_eqs - base_eqs
    added_vars = len(vars_after) - len(vars_before)

    preflight_rows = [
        {
            "check": "source files copied package-locally",
            "status": "pass" if OUT_BASE_YAML.exists() and OUT_NODE_YAML.exists() and OUT_DATA.exists() else "fail",
            "evidence": f"{OUT_BASE_YAML.name}; {OUT_NODE_YAML.name}; {OUT_DATA.name}",
            "implication": "D394 did not edit source YAML/data.",
        },
        {
            "check": "BAASpread data column present",
            "status": "pass" if "BAASpread" in header else "fail",
            "evidence": ",".join(header),
            "implication": "Node 001 measurement replacement has a raw data column.",
        },
        {
            "check": "GZSpread replaced by BAASpread",
            "status": "pass" if "GZSpread" not in node_obs and "BAASpread" in node_obs else "fail",
            "evidence": f"base_obs={base_obs}; node_obs={node_obs}",
            "implication": "This is a changed measurement object and cannot be compared as same-object posterior.",
        },
        {
            "check": "new Appendix L variables declared",
            "status": "pass" if all(var in vars_after for var in NEW_VARS) else "fail",
            "evidence": ",".join(var for var in NEW_VARS if var in vars_after),
            "implication": "Variable declaration layer contains borrower/private-loan objects.",
        },
        {
            "check": "equation-variable count heuristic",
            "status": "pass" if added_eqs == added_vars else "warn",
            "evidence": f"base_variables={len(vars_before)} base_equations={base_eqs}; node_variables={len(vars_after)} node_equations={node_eqs}; added_vars={added_vars}; added_equations={added_eqs}",
            "implication": "Heuristic only; D395 parser/setup must provide authoritative closure.",
        },
        {
            "check": "parafunc additions present",
            "status": "pass" if all(name in node_text for name in ["RP      :", "QP      :", "NU_P", "lamb_p_private", "BBP_Y"]) else "fail",
            "evidence": "RP,QP,NU_P,lamb_p_private,BBP_Y",
            "implication": "D391 steady-state bridge is represented in local spec.",
        },
        {
            "check": "exact Appendix L nonclaim metadata",
            "status": "pass" if "not author-equivalent" in node_text else "fail",
            "evidence": "D394 metadata appended to local spec",
            "implication": "D394 seed is labeled as approximation.",
        },
    ]

    failures = [row for row in preflight_rows if row["status"] == "fail"]
    result = {
        "verdict": "D394_APPENDIX_L_APPROXIMATION_SEED_STATIC_PREFLIGHT_READY"
        if not failures
        else "D394_APPENDIX_L_APPROXIMATION_SEED_BLOCKED_AT_STATIC_PREFLIGHT",
        "baseline_yaml": str(OUT_BASE_YAML.relative_to(D394)),
        "node_yaml": str(OUT_NODE_YAML.relative_to(D394)),
        "data_copy": str(OUT_DATA.relative_to(D394)),
        "base_variable_count": len(vars_before),
        "node_variable_count": len(vars_after),
        "base_equation_count": base_eqs,
        "node_equation_count": node_eqs,
        "added_variables": added_vars,
        "added_equations": added_eqs,
        "failures": failures,
        "d395_authorized_scope": "bounded pydsge/Dynare parse/setup/static/loglike diagnostics only if environment available",
        "nonclaims": [
            "not exact Appendix L",
            "not author-equivalent",
            "not posterior replication",
            "not Figure L.21 replication",
        ],
    }

    write_tsv(RUN / "d394_static_preflight.tsv", preflight_rows, ["check", "status", "evidence", "implication"])
    yaml_delta_rows = [
        {"delta": "variables_added", "value": ",".join(NEW_VARS), "claim_boundary": "approximation"},
        {"delta": "aggregate_rows_replaced", "value": "c,l benchmark rows replaced with mass-weighted borrower/patient rows", "claim_boundary": "D393 Node 001 aggregation hypothesis"},
        {"delta": "bank_leverage_row_replaced", "value": "private-loan stock term added", "claim_boundary": "D393 Node 001 stock-share hypothesis"},
        {"delta": "parafunc_added", "value": "RP,QP,NU_P,lamb_p_private,BBP_Y,BMP_Y", "claim_boundary": "D391 bridge plus D393 stock-share hypothesis"},
        {"delta": "parameters_added", "value": "chi,ppremium,xi_p,kappa_p,theta_debt,gamma_debt", "claim_boundary": "source/calibration mix with local hypotheses"},
        {"delta": "observable_replaced", "value": "GZSpread -> BAASpread", "claim_boundary": "D393 Node 001 measurement hypothesis"},
        {"delta": "equations_added", "value": str(added_eqs), "claim_boundary": "heuristic row count, parser not yet run"},
    ]
    write_tsv(RUN / "d394_yaml_delta_table.tsv", yaml_delta_rows, ["delta", "value", "claim_boundary"])
    (RUN / "d394_seed_authoring_result.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")

    phase = f"""# D394 Appendix L Package-Local Seed Authoring Result

Date: 2026-07-03 HKT

Verdict:

```text
{result["verdict"]}
```

## Artifacts

- Baseline copy: `{result["baseline_yaml"]}`
- Appendix L approximation seed: `{result["node_yaml"]}`
- Data copy: `{result["data_copy"]}`

## Interpretation

D394 created a package-local approximation seed for D393 Node 001. It did not
edit source YAML or data. The seed uses `BAASpread` in place of the benchmark
`GZSpread`, adds borrower/private-loan variables, and encodes the D391
steady-state bridge for `RP`, `QP`, `NU_P`, `lambda_p`, and `BBP_Y`.

The static gate is sufficient to authorize only a D395 bounded parser/setup
diagnostic. It is not evidence of model correctness, likelihood validity,
posterior replication, or Appendix L author equivalence.

## Next Frontier

D395 should run bounded parse/setup/static/loglike diagnostics if the pydsge or
Dynare environment is available. If parsing fails, D395 should localize the
failure to equation closure, timing syntax, parafunc evaluation, or observable
wiring before expanding nodes.

## Nonclaims

No exact Appendix L, Table L, Figure L.21, paper-error, structural QE effect,
or final BGS claim is made.
"""
    (D394 / "d394_phase_result.md").write_text(phase, encoding="utf-8")

    readout = f"""# Senior-PI Readout: D394 Appendix L Seed

Verdict: `{result["verdict"]}`.

D394 created the first package-local Appendix L approximation seed and a
baseline comparator copy. The seed is ready only for bounded D395 parse/setup
diagnostics. It is not an exact Appendix L implementation.

Key file: `local_inputs/{OUT_NODE_YAML.name}`.
"""
    (D394 / "senior_pi_readout_d394.md").write_text(readout, encoding="utf-8")

    (NODE_CARDS / "d394_node_001_minimal_borrower_baa_replace_small_stock.md").write_text(
        """# D394 Node 001

Name: minimal borrower BAA replace, small private-loan stock.

Status: package-local YAML seed authored; parser/setup not yet run.

Claim boundary: approximation only, not author-equivalent Appendix L.

Next: D395 bounded parse/setup/static/loglike diagnostics.
""",
        encoding="utf-8",
    )

    manifest = [
        {"artifact": f"local_inputs/{OUT_BASE_YAML.name}", "role": "baseline_yaml_copy"},
        {"artifact": f"local_inputs/{OUT_NODE_YAML.name}", "role": "appendix_l_approximation_seed"},
        {"artifact": f"local_inputs/{OUT_DATA.name}", "role": "data_copy"},
        {"artifact": "run/d394_static_preflight.tsv", "role": "static_preflight"},
        {"artifact": "run/d394_yaml_delta_table.tsv", "role": "yaml_delta_table"},
        {"artifact": "run/d394_seed_authoring_result.json", "role": "machine_result"},
        {"artifact": "d394_phase_result.md", "role": "phase_result"},
        {"artifact": "senior_pi_readout_d394.md", "role": "senior_pi_readout"},
    ]
    write_tsv(RUN / "d394_artifact_manifest.tsv", manifest, ["artifact", "role"])


if __name__ == "__main__":
    main()

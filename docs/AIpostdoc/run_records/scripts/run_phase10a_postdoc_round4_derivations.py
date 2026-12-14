#!/usr/bin/env python3
"""Phase 10a Round 4: derive candidate primitive packets.

Round 3 sharpened the queue. Round 4 performs the next safe research actions locally:

- turn the equation atlas seed into a status matrix;
- write household FOC derivation propositions;
- write real-side primitive derivation propositions;
- write banking C.71/C.76 decomposition propositions;
- write a data/observable contract seed.

All outputs remain research candidates. This script does not claim a corrected BGS model.
"""

from __future__ import annotations

import csv
import json
from datetime import datetime, timezone, timedelta
from pathlib import Path


ROOT = Path("docs/FullRealLifeCaseStudy")
ROUND3 = ROOT / "09_review_loops" / "phase10a_postdoc_round_03"
ROUND4 = ROOT / "09_review_loops" / "phase10a_postdoc_round_04"
CSV_PATH = ROOT / "00_sources" / "BGS_est_data.csv"
HK = timezone(timedelta(hours=5))
NOW = datetime.now(HK).replace(microsecond=0).isoformat()


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n", encoding="utf-8")


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def load_json(path: Path):
    return json.loads(read(path))


def write_atlas_status() -> None:
    atlas = load_json(ROUND3 / "equation_atlas_seed.json")
    rows = []
    data = []
    for item in atlas:
        label = item["label"]
        if label in {"C56", "C57", "C75", "C76", "C77", "C80"}:
            status = "local_proposition_or_semantics_packet_exists"
        elif label in {"C52", "C53", "C54", "C55"}:
            status = "household_round4_candidate_derivation_needed"
        elif label in {"C58", "C59", "C60", "C61", "C62", "C63", "C64", "C65", "C66", "C67", "C68"}:
            status = "real_side_round4_template_derivation_needed"
        elif label == "C71":
            status = "banking_incentive_constraint_page_and_derivation_needed"
        else:
            status = "atlas_seed_only"
        paper = "yes" if item["paper_text_witnesses"] else "no"
        yaml = "; ".join(f"L{r['line']}" for r in item["yaml_candidates"]) or "none"
        data.append({**item, "round4_status": status})
        rows.append(
            f"| `{label}` | {item['economic_object']} | {paper} | {yaml} | `{status}` |"
        )
    write(ROUND4 / "equation_atlas_status_matrix.json", json.dumps(data, indent=2))
    write(
        ROUND4 / "equation_atlas_status_matrix.md",
        f"""# Equation Atlas Status Matrix

Date: {NOW}
Status: Round 4 research matrix, not a complete model atlas.

| Equation | Economic object | Paper text witness | YAML candidates | Round 4 status |
| --- | --- | --- | --- | --- |
{chr(10).join(rows)}

## Interpretation

The atlas is now organized enough to drive research. Equations with local proposition packets are
separated from equations that need primitive derivation or page-level review. This is still not a
complete implementation atlas because page crops, all YAML mappings, and state-space closure are
not complete.
""",
    )


def write_household_packet() -> None:
    write(
        ROUND4 / "household_foc_derivation_packet.md",
        f"""# Household FOC Derivation Packet

Date: {NOW}
Dossier: `household_c52_c57`
Status: candidate primitive derivation packet; parent dossier remains blocked.

## Literature Template

Smets and Wouters (2007, American Economic Review, DOI `10.1257/aer.97.3.586`) is the standard
medium-scale DSGE template named by the BGS paper text for the non-financial block. Christiano,
Eichenbaum and Evans (2005, Journal of Political Economy, DOI `10.1086/426038`) is a standard
template for habit, variable utilization, investment adjustment, and nominal rigidities. These are
template witnesses only, not BGS truth witnesses.

## Candidate Household Problem

Let the household choose consumption `C_t`, labor `L_t`, deposits `D_t`, capital claims `K^h_t`,
and government bond claims `B^h_t`. A minimal growth-normalized objective is

```text
E_0 sum_t beta^t [ U(C_t - h C_{{t-1}}/Gamma) - V(L_t) ].
```

The budget constraint contains consumption, deposits, asset purchases, wages, deposit returns,
capital returns, bond returns, transfers, and quadratic adjustment costs:

```text
budget_residual_t =
  C_t + D_t + Q^k_t K^h_t + Q^b_t B^h_t
  + (kappa_K/2) (K^h_t/KH - 1)^2 KH
  + (kappa_B/2) (B^h_t/BH - 1)^2 BH
  - W_t L_t - R^d_t D_{{t-1}}/Pi_t
  - R^k_t Q^k_{{t-1}} K^h_{{t-1}}/Pi_t
  - R^b_t Q^b_{{t-1}} B^h_{{t-1}}/Pi_t
  - transfers_t = 0.
```

## Proposition H1: Deposit Euler Implies The SDF Deposit-Return Identity

If deposits are locally risk-free and enter the household budget with Lagrange multiplier
`lambda_t`, the deposit FOC has generic form

```text
lambda_t = beta E_t[lambda_{{t+1}} R^d_{{t+1}} / Pi_{{t+1}}].
```

Under the local one-period log-linear convention used in the banker SDF packet, this gives a
product identity of the form

```text
X_t R^d_t = 1,
```

where `X_t` is the household intertemporal marginal-rate-of-substitution component. Therefore

```text
hat X_t + r^d_t = 0,
hat X_t = - r^d_t.
```

This independently supports the C.75 negative deposit-return contribution as a household-side
primitive candidate.

## Proposition H2: Quadratic Portfolio Costs Generate C.56-Type Spread Conditions

For a bond adjustment cost

```text
(kappa_B/2) (B^h_t/BH - 1)^2 BH,
```

the linearized derivative with respect to the normalized bond deviation is

```text
kappa_B * BH * bh_t.
```

The asset FOC equates this marginal adjustment wedge to the appropriately discounted excess return
between the government bond and deposit. Under the recorded mapping, this has the C.56/YAML form

```text
pac * BH * bh_t = (RB/R) * (rb_{{t+1}} - rd_t).
```

This upgrades C.56 from a string mapping to a primitive-compatible candidate derivation. It still
requires page/timing review before becoming a final BGS derivation.

## Proposition H3: C.57 Habit/Growth Ambiguity Is Structurally Important

The marginal utility term depends on the normalized habit object. If the primitive is
`C_t - h C_{{t-1}}/Gamma`, the first-order expansion contains an `h/Gamma` convention. If the
primitive is written in a differently normalized variable, an `h*Gamma` object may appear. The two
readings are not generically equivalent because

```text
h*Gamma - h/Gamma = h*(Gamma^2 - 1)/Gamma.
```

Therefore C.57 cannot be closed by notation preference. It needs a page witness plus a primitive
normalization decision.

## Dossier Decision

The household dossier remains blocked, but Round 4 admits stronger local subclaims:

- the C.75 household-side sign route is primitive-compatible;
- C.56 is primitive-compatible under quadratic portfolio costs;
- C.57 is a true normalization branch, not a cosmetic typo.
""",
    )


def write_real_side_packet() -> None:
    write(
        ROUND4 / "real_side_derivation_packet.md",
        f"""# Real-Side Primitive Derivation Packet

Date: {NOW}
Dossier: `real_side_c58_c68`
Status: candidate primitive derivations; parent dossier remains blocked.

## Proposition R1: Investment Adjustment Costs Generate A Tobin-Q Forward Equation

A standard investment adjustment cost can be written as

```text
K_t = (1-delta)K_{{t-1}} + [1 - S(I_t/I_{{t-1}})] I_t.
```

The investment FOC equates the marginal cost of investment today to expected future marginal value
through Tobin's `q`. Linearizing around `S(1)=S'(1)=0` gives a forward-looking relation involving
`i_t`, `i_{{t-1}}`, `E_t i_{{t+1}}`, and `q_t`, matching the qualitative C.58 object found in the
paper text witness. This is a template derivation, not yet a coefficient-level BGS proof.

## Proposition R2: Variable Utilization Separates Physical Capital And Effective Capital

If production uses effective capital

```text
K^eff_t = u_t K_{{t-1}},
```

then the log-linear effective-capital relation is

```text
k^eff_t = u_t + k_{{t-1}}.
```

This explains why branch variables `k`, `keff`, and `u` must not be silently conflated. It also
supports the Round 2 notation node that separates physical and effective-capital worlds.

## Proposition R3: Cobb-Douglas Production Gives Factor-Pricing Targets

For

```text
Y_t = A_t (K^eff_t)^alpha L_t^(1-alpha),
```

linearization gives

```text
y_t = a_t + alpha*k^eff_t + (1-alpha)*l_t.
```

Cost minimization gives marginal product and marginal-cost relations for `rk`, `w`, `mpk`, and
`mc`. These are the right primitive targets for the branch variables observed in iterations 6 and 7.

## Proposition R4: Calvo Price And Wage Equations Require Separate Proof Packets

Standard Calvo price and wage equations produce forward-looking Phillips-curve objects with
expected future inflation/wage inflation, lag/indexation terms, and marginal-cost or wage-markup
driving terms. The BGS real-side packet can use Smets-Wouters and CEE as templates, but coefficient
matches must be tested against paper/YAML witnesses before admission.

## Dossier Decision

Round 4 moves the real-side block from "diagnostic branch exists" to four primitive derivation
targets with local mathematical content. It still does not close C.58-C.68 because coefficient-level
paper/YAML comparison and page witnesses are absent.
""",
    )


def write_banking_packet() -> None:
    write(
        ROUND4 / "banking_c71_c76_decomposition_packet.md",
        f"""# Banking C.71/C.76 Decomposition Packet

Date: {NOW}
Dossier: `banking_c71_c75_c76_c77`
Status: candidate derivation decomposition; parent dossier remains blocked.

## Literature Template

Gertler and Karadi (2011, Journal of Monetary Economics, DOI `10.1016/j.jmoneco.2010.10.004`)
provides the relevant financial-intermediary template family: banker net worth, continuation
values, incentive constraints, survival, and unconventional policy balance-sheet channels. This is
not a BGS truth witness.

## Proposition B1: C.71 Is An Incentive-Constraint/Leverage Object

A generic intermediary incentive constraint is

```text
V_t >= lambda_t * A_t,
```

where `V_t` is banker continuation value, `A_t` is divertible assets, and `lambda_t` is a
divertibility/friction parameter. Linearization and aggregation usually produce a relation among
continuation-value components, net worth, asset prices, and leverage/spread terms.

Therefore C.71 should not be treated as an ordinary accounting equation. It must be derived from
the banker incentive constraint and page-reviewed before being used in a corrected model.

## Proposition B2: C.76 Old-Banker Net Worth Has Five Term Classes

The old-banker law should decompose into:

1. capital asset valuation on lagged bank-held capital;
2. bond asset valuation on lagged bank-held bonds;
3. return shocks on capital and bonds;
4. deposit repayment or liability-cost terms;
5. survival and growth normalization, plus new-banker aggregation.

The YAML line 66 witness has exactly these classes:

```text
theta/gamma * [
  RK*KB_Y*rk
  +(RK-R)*KB_Y*(q(-1)+kb(-1))
  +RB*QB*BB_Y*rb
  +(RB-R)*QB*BB_Y*(qb(-1)+bb(-1))
  +(R-RCBL)/Y*cbl(-1)
  -R*D_Y*rd(-1)
  +n(-1)*R*N_Y
] + nn*N_N
```

This term-class decomposition is stronger than the earlier leading-factor-only check. It suggests
YAML line 66 is structurally compatible with a survival/growth-normalized old-banker net-worth law.

## What Remains Blocked

The decomposition is not a full proof because it does not yet:

- derive every term from a banker balance sheet;
- verify the page-image expression for every C.76 term;
- prove timing for `q(-1)`, `kb(-1)`, `qb(-1)`, `bb(-1)`, `rd(-1)`, and `n(-1)`;
- reconcile paper text that may still show extraction artifacts.

## Dossier Decision

C.76 has moved from "leading-factor subclaim only" to "structurally compatible term-class
candidate." C.71 remains a high-priority page/primitive derivation task.
""",
    )


def write_data_contract() -> None:
    with CSV_PATH.open(newline="", encoding="utf-8") as fh:
        reader = csv.reader(fh)
        header = next(reader)
        rows = list(reader)
    first = rows[0][0] if rows else ""
    last = rows[-1][0] if rows else ""
    table_rows = "\n".join(
        f"| `{idx}` | `{col}` | observable_mapping_pending | units_scaling_pending |"
        for idx, col in enumerate(header)
    )
    write(
        ROUND4 / "observable_contract_seed.md",
        f"""# Observable Contract Seed

Date: {NOW}
Dossier: `measurement_data_likelihood`
Status: final CSV contract extended to observable-order seed; production data remains blocked.

## Final CSV Facts

- Rows excluding header: {len(rows)}
- First date: `{first}`
- Last date: `{last}`
- Columns: {len(header)}

## Observable Order Seed

| Index | CSV column | Appendix A/state mapping | Units/scaling status |
| ---: | --- | --- | --- |
{table_rows}

## Decision

This seed is useful for TFP/state-space planning because it fixes observed column order. It does
not supply Appendix A formula mapping, raw-source transform parity, measurement covariance, or
missingness policy. Production likelihood readiness remains blocked.
""",
    )


def write_report() -> None:
    write(
        ROUND4 / "postdoc_round4_report.md",
        f"""# Phase 10a Post-Doc Research Round 4

Date: {NOW}

## Work Completed

- Created an equation atlas status matrix from Round 3 witnesses.
- Derived candidate household FOC propositions for deposit Euler, C.56 portfolio costs, and C.57
  habit/growth ambiguity.
- Derived candidate real-side primitive propositions for investment/Q, effective capital,
  production/factor pricing, and Calvo targets.
- Decomposed C.76 old-banker net worth into term classes and sharpened C.71 as an
  incentive-constraint target.
- Extended the final CSV evidence into an observable-order seed.

## Status Change

The final report remains `blocked_thesis_dossier`, but Round 4 adds material derivation/evidence
content. The next safe action is to ask an independent critic whether any local subclaim can be
promoted and whether Phase 10 should be regenerated.
""",
    )


def main() -> None:
    write_atlas_status()
    write_household_packet()
    write_real_side_packet()
    write_banking_packet()
    write_data_contract()
    write_report()


if __name__ == "__main__":
    main()

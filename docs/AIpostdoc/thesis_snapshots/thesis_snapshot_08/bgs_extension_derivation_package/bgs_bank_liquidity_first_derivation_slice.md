# BGS Bank-Liquidity First Derivation Slice

Date: 2026-06-06

Scope:

```text
BGS-EXT-GAP-05 and BGS-EXT-GAP-06 first primitive slice:
BGS Appendix C bank balance sheet, liquidity injection, incentive constraint, and FOC algebra.
```

This is the first bounded BGS extension derivation slice after the Snapshot 08 textbook/page-window
verification pass. It is intentionally not a full BGS derivation package, not a linearization close,
and not a runtime validation.

## Evidence Contract

Question:

```text
Can the separate BGS extension package answer the first two bank-extension questions without
promoting textbook background or static YAML alignment to full BGS closure?
```

Baseline:

```text
GK2013 bank block: SEQ-GK2013-007 through SEQ-GK2013-019.
BGS target extension: SEQ-BGS-003, Appendix C.22-C.38 lines 2671-2853.
Static code witness: bgs_rnk_exo.yaml lines 51-68.
```

Primary criterion:

```text
source_led_partial_derivation_of_balance_sheet_and_incentive_constraint
```

Veto diagnostics:

- BGS is promoted to the primary foundation instead of a target extension;
- the liquidity term is treated as empirically validated;
- the YAML rows are treated as runtime semantics;
- the slice claims C.34-C.38 or C.72-C.77 linearization closure;
- textbook KKT/envelope anchors replace BGS source equations.

Result:

```text
BGS_BANK_LIQUIDITY_FIRST_SLICE_PARTIAL_PASS
NO_FULL_BGS_EXTENSION_DERIVATION_CLOSURE
NO_EXECUTABLE_OR_EMPIRICAL_VALIDATION
```

## Source Anchors

| anchor | source location | role |
| --- | --- | --- |
| `SEQ-GK2013-007` | GK2013 eq. (7) | baseline bank balance-sheet template |
| `SEQ-GK2013-010` | GK2013 eq. (10) | baseline incentive-constraint template |
| `SEQ-BGS-003` | BGS Appendix C.22-C.38, text lines 2671-2853 | controlling target extension source |
| `BGS-CODE-ALIGN-005` | `bgs_rnk_exo.yaml` lines 51-68 | static linearized bank-block witness |
| `BGS-CODE-ALIGN-006` | `bgs_rnk_exo.yaml` lines 51-56 | static witness for multiplier and loan-supply relation |
| `TB-ANCH-003`; `TB-ANCH-004` | Ireland KKT/envelope page windows | background only for multiplier/envelope discipline |

## Derivation Slice A: Balance Sheet Difference

GK2013's individual intermediary balance sheet has the structure:

```text
market value of private securities + market value of long bonds = net worth + deposits.
```

BGS keeps that constrained-intermediary structure but adds central-bank liquidity as a funding
source. In BGS notation, Appendix C.22 states:

```text
Q_t K_{b,t} + Q^b_t B_{b,t} = N_t + D_t + L^q_t.
```

The source-led extension difference is therefore:

```text
GK-style assets = own net worth + private deposits
BGS assets      = own net worth + private deposits + emergency liquidity injection
```

This answers `BGS-Q-05` at the accounting-mechanism level: `L^q_t` expands the liabilities/funding
side that can support bank holdings of capital claims and government bonds. It does not by itself
show the general-equilibrium effect or the empirical sign of QE. Those require the shadow-value,
linearized, policy, and runtime layers.

Code/static check:

```text
bgs_rnk_exo.yaml lines 65-68 contain net-worth and new-banker equations.
bgs_rnk_exo.yaml line 66 includes a lagged `cbl(-1)` liquidity contribution in the net-worth law.
```

This static witness is consistent with BGS C.24-C.26 and the liquidity return term. It is not a run.

## Derivation Slice B: Incentive Constraint With Liquidity Relaxation

The BGS incentive constraint, C.27, is:

```text
V_t >= lambda_{k,t} Q_t K_{b,t} + lambda_b Q^b_t B_{b,t} - lambda_cbl L^q_t.
```

Compared with the GK2013 incentive constraint, the right-hand side has a new negative term. The
source interpretation is direct: liquidity injections reduce the diversion temptation or relax the
pledgeability constraint, so a given continuation value can support more bank asset holdings.

Let the source value-function guess be C.28:

```text
V_t = nu_{k,t} Q_t K_{b,t}
    + nu_{b,t} Q^b_t B_{b,t}
    + nu_{n,t} N_t
    + nu_{L,t} L^q_t.
```

When the incentive constraint binds, combine the value guess with C.27:

```text
nu_{k,t} Q_t K_{b,t}
+ nu_{b,t} Q^b_t B_{b,t}
+ nu_{n,t} N_t
+ nu_{L,t} L^q_t
= lambda_{k,t} Q_t K_{b,t}
+ lambda_b Q^b_t B_{b,t}
- lambda_cbl L^q_t.
```

Move terms so the asset-demand terms are on the right and net worth/liquidity terms are on the
left:

```text
nu_{n,t} N_t + (nu_{L,t} + lambda_cbl) L^q_t
= (lambda_{k,t} - nu_{k,t}) Q_t K_{b,t}
 + (lambda_b - nu_{b,t}) Q^b_t B_{b,t}.
```

This is the source equation C.31 up to notation normalization. Solving for bank capital claims gives:

```text
Q_t K_{b,t}
= [(nu_{b,t} - lambda_b) / (lambda_{k,t} - nu_{k,t})] Q^b_t B_{b,t}
 + [(nu_{L,t} + lambda_cbl) / (lambda_{k,t} - nu_{k,t})] L^q_t
 + [nu_{n,t} / (lambda_{k,t} - nu_{k,t})] N_t.
```

This is the source equation C.32 in explanatory form. The key sign logic is that liquidity enters
the solved demand equation through `nu_L + lambda_cbl`. Under the local source interpretation, the
negative term in the incentive constraint relaxes the constraint and therefore supports capital-claim
demand, holding the relevant coefficients fixed.

Code/static check:

```text
bgs_rnk_exo.yaml lines 51-56 contain the multiplier, arbitrage, and loan-supply relations.
line 56 includes `(lamb_cbl+NU_CBL)*cbl`, matching the C.32 liquidity-support term.
```

This answers `BGS-Q-06` at the source-algebra level. It does not derive the full shadow-value
system, the log-linearized equations, or the runtime behavior.

## What Remains Blocked

| blocker | reason |
| --- | --- |
| C.34-C.38 shadow-value close | requires value-recursion substitution and expectations/SDF timing audit |
| C.72-C.77 linearization close | requires source-to-linearized transformation and YAML scaling row by row |
| ZLB/OBC semantics | requires separate executable/OBC plan and run |
| BGS disinflationary QE claim | requires primitive derivations plus executable/posterior/counterfactual evidence |
| borrower-household Appendix L | remains scope-blocked |

## Narrow Verdict

```text
BGS_Q05_ANSWERED_AT_BALANCE_SHEET_DIFFERENCE_LEVEL
BGS_Q06_ANSWERED_AT_BINDING_CONSTRAINT_ALGEBRA_LEVEL
BGS_EXT_DER_005_PARTIAL_PASS_SOURCE_ALGEBRA
BGS_EXT_DER_006_PARTIAL_PASS_SOURCE_ALGEBRA
BGS_EXT_DER_007_STILL_BLOCKED_PENDING_SHADOW_VALUE_AND_LINEARIZATION_DERIVATION
NO_FULL_BGS_EXTENSION_DERIVATION_CLOSURE
NO_EXECUTABLE_OR_EMPIRICAL_VALIDATION
```

# SDF Dependency Source Sequence

Date: 2026-06-12

## Purpose

This file records the source-led sequence that controls the L64A dependency propagation. It uses
BGS source locations, YAML/static witnesses, and the existing NRP row IDs. It is not a model file.

## Source And Witness Anchors

| anchor_id | location | role in this package |
| --- | --- | --- |
| `BGS-C24` | `04_text_extracts/bgs_qe_primary_pdftotext.txt:2714-2727` | old-bank net worth uses predetermined deposits raised in `t-1`; supports lagged repayment timing |
| `BGS-C34` | `04_text_extracts/bgs_qe_primary_pdftotext.txt:2810-2818` | defines current banker SDF as household one-period SDF times continuation bracket |
| `BGS-C35` | same extract around C.35 | capital shadow value uses next-period banker SDF and current-period deposit return |
| `BGS-C36` | same extract around C.36 | bond shadow value uses next-period banker SDF and current-period deposit return |
| `BGS-C37` | `04_text_extracts/bgs_qe_primary_pdftotext.txt:2831-2846` | net-worth shadow value uses next-period banker SDF and current deposit return |
| `BGS-C75` | `04_text_extracts/bgs_qe_primary_pdftotext.txt:3199-3206` | target linearized SDF row; printed/extracted sign remains hazardous |
| `BGS-C76` | same C.75/C.76 region and row-level planning table | old-bank law of motion linearization; checks lagged deposit repayment in adjacent row |
| `YAML-L58` | `03_code_and_replication_sources/bgs_rnk_exo.yaml:58` | capital shadow-value code witness |
| `YAML-L60` | same file line 60 | bond shadow-value code witness |
| `YAML-L62` | same file line 62 | net-worth shadow-value code witness |
| `YAML-L64` | same file line 64 | official/local code witness for negative lagged deposit term |
| `YAML-L66` | same file line 66 | old-bank net-worth code witness with lagged deposit repayment |

## Row Sequence

| row_id | source equation family | YAML witness | L64 dependency |
| --- | --- | --- | --- |
| `NRP-012` | C.35 shadow value of capital assets | line 58: forward `omeg(+1)`, risky return, current `rd` | depends on next-period banker SDF; if L64A is chosen, `omeg(+1)` inherits the negative deposit-rate convention one period ahead |
| `NRP-013` | C.36 shadow value of long bonds | line 60: forward `omeg(+1)`, bond return, current `rd` | same dependency as NRP-012 |
| `NRP-014` | C.37 shadow value of net worth | line 62: `nu_n = omeg(+1) + rd` | checks that current `rd_t` in a forward FOC is compatible with lagged `rd_{t-1}` inside current `Omega_t` |
| `NRP-015A` | C.34/C.75 banker SDF, negative branch | line 64: `omeg*OM = -rd(-1)*OM + ...` | selected first-expansion branch, official-code-supported but not source-certified |
| `NRP-016` | C.24/C.76 old-bank net-worth law | line 66: old-bank law contains `rd(-1)` repayment | adjacent timing check for deposits raised in the prior period |

## Timing Logic

The source sequence distinguishes two one-period objects:

```text
current Omega_t:
  prices/discounts payoff interval t-1 to t
  household-SDF piece maps to rd_{t-1}

current shadow values nu_{k,t}, nu_{b,t}, nu_{n,t}:
  use Omega_{t+1}
  price payoff interval t to t+1
  current FOC contains rd_t
```

Therefore the following YAML timing pattern is internally coherent as a no-runtime hypothesis:

```text
line 58 / NRP-012: current rd with omeg(+1)
line 60 / NRP-013: current rd with omeg(+1)
line 62 / NRP-014: current rd with omeg(+1)
line 64 / NRP-015A: lagged rd(-1) with current omeg
line 66 / NRP-016: lagged rd(-1) in old-bank repayment
```

## Sequence Verdict

```text
SOURCE_SEQUENCE_SUPPORTS_L64A_AS_COHERENT_NO_RUNTIME_PLANNING_BRANCH
C75_PRINTED_POSITIVE_WITNESS_STILL_BLOCKS_SOURCE_CERTIFICATION
NRP_012_TO_NRP_016_REMAIN_BRANCH_ANNOTATED
NO_MODEL_FILE_OR_RUNTIME_AUTHORIZED
```

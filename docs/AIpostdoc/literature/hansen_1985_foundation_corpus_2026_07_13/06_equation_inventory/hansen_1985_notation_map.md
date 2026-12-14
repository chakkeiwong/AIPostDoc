# Hansen (1985) Source-Grounded Notation Map

Date: 2026-07-13

Status: PHASE02_ACCEPTED_NOTATION_SUBSTRATE_PENDING_REVIEW

Primary source: H85-PAPER-PRIMARY

## Timing Contract

Paper timing:

    state (k[t], lambda[t]) -> controls (c[t], i[t], h[t]) -> k[t+1].

Pinned Dynare timing:

    code k[t]   = paper k[t+1]
    code k[t-1] = paper k[t].

No moment row may align capital without this transform.

## Stable Notation Rows

| notation_id | Paper symbol | Meaning/timing | Source | Code symbol | Status |
| --- | --- | --- | --- | --- | --- |
| H85-N-001 | t | quarterly index | Sections 3-5 | simulation index | exact concept |
| H85-N-002 | k[t] | production capital, chosen t-1 | eqs. (1),(3) | k(-1) | timing transform |
| H85-N-003 | k[t+1] | capital chosen at t | eq. (3) | k | timing transform |
| H85-N-004 | i[t] | gross investment | eqs. (2)-(3) | invest | exact |
| H85-N-005 | c[t] | consumption | eqs. (2),(5) | c | exact |
| H85-N-006 | y[t] | output | eqs. (1)-(2) | y | exact |
| H85-N-007 | h[t] | per-capita hours | Sections 3.1-3.2 | h | exact aggregate |
| H85-N-008 | l[t]=1-h[t] | leisure | eq. (5), before (14) | none | algebraic |
| H85-N-009 | lambda[t] | technology level | eqs. (1),(4) | lambda | law differs |
| H85-N-010 | epsilon[t+1] | positive level innovation, mean 1-gamma | eq. (4) | eps_a | local analogue |
| H85-N-011 | beta | discount factor | eq. (5), Section 4 | beta | exact |
| H85-N-012 | delta | depreciation | eq. (3), Section 4 | delta | exact |
| H85-N-013 | theta | capital share | eq. (1), Section 4 | theta | exact |
| H85-N-014 | gamma | technology persistence | eq. (4), Section 4 | gamma | coefficient exact |
| H85-N-015 | A | individual leisure weight | eq. (5) | A | exact |
| H85-N-016 | h0 | fixed hours conditional on work | Section 3.2 | h_0 | rounded |
| H85-N-017 | alpha[t] | probability/fraction working | eqs. (9)-(10) | h/h_0 | eliminated |
| H85-N-018 | B=-A*log(1-h0)/h0 | aggregate leisure coefficient | eq. (14) | B | exact |
| H85-N-019 | w[t] | real wage/MPL | before eq. (6) | w | equation exact |
| H85-N-020 | r[t] | capital rental/MPK | before eq. (6) | r | equation exact |
| H85-N-021 | V(k,lambda) | value function | eq. (8) | implicit | not explicit |
| H85-N-022 | F | innovation distribution | eq. (4), Sections 3-4 | Gaussian implicit | differs |
| H85-N-023 | sigma_epsilon | innovation SD | Section 4 | sigma_eps | local scale |
| H85-N-024 | p=1/beta-1 | steady net interest notation | footnote 15 | none | derived |
| H85-N-025 | q=1/beta-(1-delta)=p+delta | steady rental | footnote 15 | steady r | alias |
| H85-N-026 | LAMBDA | HP penalty | footnote 18 | 1600 | exact value |
| H85-N-027 | s[t] | HP trend | footnote 18 | trend | intended |
| H85-N-028 | d[t]=x[t]-s[t] | HP cycle | footnote 18 | cycle | intended |
| H85-N-029 | productivity | y[t]/h[t] | Table 1 | productivity | exact |
| H85-N-030 | MC SD | SD across 100 sample statistics | Table 1 note | outer std | intended |

## Ambiguity And Non-Claims

- OCR often misrenders Greek symbols; the PDF image controls.
- Equation (14) is aggregate, not individual, utility.
- Section 3 bounded support and Section 4 lognormal support conflict.
- Code price equations are correct but adjacent comments are reversed.
- This map is static alignment, not runtime or replication evidence.


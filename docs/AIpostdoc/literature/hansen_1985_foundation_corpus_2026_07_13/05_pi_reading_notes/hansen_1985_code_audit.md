# Pinned Hansen Dynare Code Audit

Date: 2026-07-13

Code source IDs: H85-CODE-PFEIFER, H85-CODE-HELPER

Documentation source ID: H85-CODE-DYNARE71-MANUAL

Status: STATIC_AUDIT_COMPLETE_NOT_EXECUTED

## Scope And Authority

The audit covers all 176 lines of Hansen_1985.mod and all 41 lines of
get_simul_replications.m, pinned at repository commit
26c21f79e4c6a6b19b18e6330edc5b23489907a4.

The code is third-party replication evidence, not author code. Its comments
and header claims have no authority over the paper.

## Executable Structure

| code_block_id | Lines | Function | Static verdict |
| --- | ---: | --- | --- |
| H85-CB-001 | mod 43-49 | branch and title | one economy per pass; default indivisible |
| H85-CB-002 | mod 51-71 | variables, shock, parameters | complete nine-equation model |
| H85-CB-003 | mod 73-80 | calibration | literals match paper; h0 rounded |
| H85-CB-004 | mod 82-105 | equilibrium equations | core FOCs align after timing transform; shock law differs |
| H85-CB-005 | mod 107-123 | analytic steady state | formulas align; branch hours differ slightly |
| H85-CB-006 | mod 125-135 | checks and stoch_simul | order 1 differs from paper; 100x115 and HP 1600 match |
| H85-CB-007 | mod 137-145 | binary read and HP filter | intended log/filter sequence; runtime check needed |
| H85-CB-008 | mod 147-157 | variable positions | six Table 1 series; current k has wrong paper timing |
| H85-CB-009 | mod 159-170 | within-sample moments | SD and correlations correctly structured |
| H85-CB-010 | mod 172-176 | aggregate table | mean and sample SD across replications |
| H85-CB-011 | helper 31-41 | binary reader | pre/post Dynare 5 paths and expected array shape |

## Equation Audit

Euler:

    1/c = beta * E((r(+1) + 1-delta) / c(+1)).

The code's r is capital rental, not the gross return.

Labor branches:

    indivisible: (1-theta) * y/h = B*c
    divisible:   (1-theta) * y/h = A*c/(1-h).

These match the source-led derivations. B is computed from equation (14).

Accounting and timing:

    c = y + (1-delta)*k(-1) - k
    k = (1-delta)*k(-1) + invest.

Together they imply c + invest = y. Production uses k(-1), so current code k
is end-of-period paper k[t+1]. Official current Dynare documentation says this
default timing controls simulated output. Selecting current k creates a
material Table 1 timing mismatch.

Factor-price equations are economically correct:

- r = theta*y/k(-1): capital rental;
- w = (1-theta)*y/h: real wage.

Adjacent comments say the reverse. The long name for r is also imprecise.
These are documentation defects, not equation defects.

Technology:

    log(lambda[t]) = gamma*log(lambda[t-1]) + eps_a[t]
    eps_a[t] is simulated as centered Gaussian under standard Dynare use.

Hansen prints a level AR(1) with positive innovations of mean 1-gamma. The
code law is a defensible centered first-order analogue near lambda=1, but not
the same stochastic law or distribution.

## Steady-State Audit

At printed calibration:

| Quantity | Static value |
| --- | ---: |
| q = 1/beta - (1-delta) | 0.0351010101 |
| B = -A*log(1-h0)/h0 | 2.8491418275 |
| divisible h | 0.3008658009 |
| indivisible h | 0.3020843351 |
| steady-hours gap | 0.0012185342 |
| exact equal-hours h0 | 0.5343241705 |

The paper's h0=0.53 is plausibly rounded. Phase 03 must use the printed value
as primary and exact equal-hours h0 as explanatory sensitivity.

## Simulation And Measurement Audit

- order=1 is a local perturbation, not Hansen's finite-neighborhood method.
- Current Dynare documents that loglinear stores simulated log-linear
  variables, consistent with Hansen's log-then-filter sequence.
- simul_replic=100 and periods=115 match Table 1.
- The helper reshapes binary data as variable x period x replication.
- Each sample is separately HP filtered at 1600.
- std(...,0,2)*100 is sample SD over time in percent log deviations.
- corr computes within-sample Pearson correlation.
- Final std reports sample dispersion across 100 replications.

Runtime checks still needed:

- verify the binary file contains unfiltered logged simulations;
- record Dynare and Octave versions;
- determine initialization and presample handling;
- set and record explicit seed batches;
- verify helper path/format behavior.

## Defect And Divergence Ledger

| issue_id | Class | Evidence | Severity | Required action |
| --- | --- | --- | --- | --- |
| H85-MIS-001 | documentation | title misspellings | cosmetic | fix generated report only |
| H85-MIS-002 | documentation | price comments reversed | semantic hazard | report economic meanings |
| H85-MIS-003 | timing | helper selects end-of-period k | material veto | compute k(-1) and k correlations |
| H85-MIS-004 | stochastic law | level/positive vs log/Gaussian | exactness limit | separate sensitivity |
| H85-MIS-005 | solution method | finite-neighborhood vs order=1 | exactness limit | label reconstruction |
| H85-MIS-006 | calibration | rounded h0 leaves small gap | explanatory | printed plus exact-root rows |
| H85-MIS-007 | reproducibility | no explicit seed | material gap | deterministic seed batches |
| H85-MIS-008 | initialization | burn-in not specified | protocol ambiguity | declared sensitivity |
| H85-MIS-009 | HP storage | static docs do not prove binary path | runtime veto | raw/manual cross-check |
| H85-MIS-010 | branch operation | macro defaults to one branch | operational | generated branch copies |

## Static Verdict

The candidate code is close enough in equilibrium structure and measurement
intent for a bounded Phase 03 run. It is not close enough for an exact
replication label. The highest-value first diagnostic is dual capital timing;
the paper-typo hypothesis is not promoted.


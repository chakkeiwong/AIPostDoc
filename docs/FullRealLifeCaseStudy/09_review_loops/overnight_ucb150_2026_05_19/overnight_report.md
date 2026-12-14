# Overnight UCB150 Report

Date: 2026-05-19
Run label: `overnight_ucb150_2026_05_19`
Final artifact label: `partial_thesis_candidate`

## Executive Result

The UCB150 redo corrected the UCB100 thin-synthesis failure. The counted budget is now 150 explicit
BGS substantive artifact-producing ticks: six BGS primary nodes, 25 packet-backed rows each.

Claude initially rejected the run because tool-orchestration rows were counted as BGS research. The
run was patched by adding a real-side BGS node and moving the tool packet to supplemental
process/tool-design output. Claude Round 2 accepted the patched result.

## Substantive Progress

| Area | Progress | Remaining block |
| --- | --- | --- |
| Dynare portfolio | badge statuses separated; lead branch remains diagnostic | steady state, determinacy, OBC runtime, data, likelihood |
| Banking | C.75/C.76/C.77 worlds refined; C.77 generic alias rejected | C.71 and full C.76 primitive derivations |
| Household | RANK/H2M/aggregate worlds and SDF dependency clarified | Euler, labor, and C.57 source/primitive proof |
| Real side | investment/Calvo/capital proof debt split into child nodes | coefficient-level derivations and normalization proof |
| OBC | typed contract and fixture ranking sharpened | runtime inspector and inequalities |
| Data | semicolon CSV, 187 rows, 11 included YAML observables, auxiliary policy | covariance, state order, raw-source parity |

## Tool Design Progress

The supplemental tool packet produced executable requirements for:

- valid tick ledger schema;
- artifact path validator;
- `.mod` badge schema;
- typed OBC contract;
- MathDevMCP assumption rewrite;
- data contract schema;
- chapter package validator;
- thin synthesis detector.

These are not counted as BGS substantive ticks but are preserved as tool-design output.

## Claude Review Results

| Round | Verdict | Result |
| --- | --- | --- |
| 1 | REJECT | Tool rows were incorrectly counted as BGS research. |
| 2 | ACCEPT | Counted ledger now has 150 BGS substantive rows and honest labels. |

## Exact Commands And Tool Calls

Representative commands:

```text
sed -n ... governing plans and frontier artifacts
find ... candidate .mod files and prior reports
rg ... YAML/data/real-side/banking/OBC witnesses
awk -F',' and awk -F';' BGS_est_data.csv
wc -l BGS_est_data.csv bgs_rnk_exo.yaml projectlib_qe_bgs_load_data.m
claude -p --model claude-opus-4-7 --effort max '<review prompt>'
```

MathDevMCP checks:

```text
check_equality(gamma*(h*gamma - h/gamma), h*(gamma^2 - 1), gamma != 0) -> inconclusive
check_equality(theta/gamma*A, gamma*theta*A, gamma != 0) -> unverified with nonzero residual
check_equality(C.77 aggregate residual, 0, gamma != 0) -> unverified with nonzero residual
check_equality((r-xbar)*(r-rn), 0, r=xbar) -> unverified due assumption rewrite
check_equality((r-xbar)*(r-rn), 0, r=rn) -> unverified due assumption rewrite
```

## Recommended Next Prompt

Continue from `docs/FullRealLifeCaseStudy/09_review_loops/overnight_ucb150_2026_05_19/stop_certificate.md`.
Run the next artifact-producing batch on the highest-value child nodes:
`CH-DYN-SS-01a-PARAMFUNC-PARITY`, `CH-BANK-C71-PROOF-01`,
`CH-BANK-C76-OLD-BANKER-01`, `CH-HH-EULER-01`, `CH-HH-SDF-01`,
`CH-REAL-INVESTMENT-FOC-01`, `CH-REAL-CALVO-PRICE-01`, `CH-OBC-INSPECTOR-01`,
and `CH-DATA-COV-IMPLEMENT-01`. Keep tool-design rows supplemental unless the target is explicitly
tool/process progress.


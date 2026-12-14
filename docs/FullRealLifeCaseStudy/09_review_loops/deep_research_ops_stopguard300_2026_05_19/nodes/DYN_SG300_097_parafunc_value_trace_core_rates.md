# DYN-SG300-097: Parafunc Value Trace Core Rates

Date: 2026-05-19
Operation id: `OP-097`
Selected node: `CH-DYN-SOURCE-VALUE-TRACE-EMISSION-03`
Primary node: `DYN-SG300-ITER07B`
Target chapter: Dynare diagnostic portfolio
Review target: `mod_candidate_promotion`

## Research Question

What calibrated YAML source values differ from iter07-b placeholders for core rate objects?

## Manual Trace

Using YAML baseline values:

```text
gamma = 1.004123
beta = 0.9975062344139651
PI = 1.005475
betabar = 0.9913687987616909
R = 1.00870634747542
RB = 1.0106813474754202
RK = 1.01642034747542
RCBL = 0.9945548124020986
k_1 = 0.02900341890385949
```

The iter07-b diagnostic branch uses placeholders such as:

```text
gamma=1.0, betabar=1.0, R=1.0, RB=1.005, RK=1.01, RCBL=1.0, k_1=0.1.
```

## Claim Delta

The manual trace proves that the iter07-b placeholders are not source-calibrated for core rate and
capital-share objects. This blocks source-calibrated steady vector promotion.

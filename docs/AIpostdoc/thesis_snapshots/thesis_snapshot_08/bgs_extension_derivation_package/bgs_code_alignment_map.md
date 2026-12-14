# BGS Code Alignment Map

Date: 2026-06-06

Authority boundary:

```text
Static code alignment only. No pydsge, Dynare, OccBin, likelihood, posterior, MCMC, HMC,
simulation, counterfactual, or empirical validation is run or certified.
```

## Static Alignment Rows

| bgs_code_alignment_id | package gap | code witness | source equation family | static mapping | no-run / limitation |
| --- | --- | --- | --- | --- | --- |
| `BGS-CODE-ALIGN-001` | `BGS-EXT-GAP-01` | YAML declaration lines 1-10 | BGS composition rows `SEQ-BGS-001`; `SEQ-BGS-002` | file declares BGS RANK exogenous QE model with constrained rate | project variation witness, not GK2013 canonical code |
| `BGS-CODE-ALIGN-002` | `BGS-EXT-GAP-02` | YAML lines 26-32 | BGS C.52; SW consumption Euler | consumption equations include habit, expected consumption, labor terms, real rate, and risk-premium shock structure | primitive utility-to-linearization derivation not shown |
| `BGS-CODE-ALIGN-003` | `BGS-EXT-GAP-03` | YAML lines 14-25, 44-45, 88-104 | BGS C.58-C.64; SW investment/capital/utilization | q, investment, capital accumulation, utilization, marginal cost, and return blocks present | parameter and scaling derivation not closed |
| `BGS-CODE-ALIGN-004` | `BGS-EXT-GAP-04` | YAML lines 40-43 | BGS C.67-C.68 | price and wage Phillips-curve equations present | SW/Kimball/Calvo derivation and parameter mapping not fully shown |
| `BGS-CODE-ALIGN-005` | `BGS-EXT-GAP-05` | YAML lines 51-68 | BGS C.22-C.26, C.72-C.77 | bank multiplier, asset FOCs, net worth, banker SDF, and new-bankers equations present; C.76 scaling advanced in `bgs_bank_scaling_and_runtime_readiness_bundle.md` | static linearized witness only; line 68 candidate total-vs-bank-holdings mismatch recorded |
| `BGS-CODE-ALIGN-006` | `BGS-EXT-GAP-06` | YAML lines 51-56 | BGS C.27-C.33 and C.71 | multiplier, loan-supply/constraint FOC, `cbl`, and steady-state ratios mapped through C.29-C.33 and C.71 scaling | static/source derivation advanced; no parser/runtime validation |
| `BGS-CODE-ALIGN-007` | `BGS-EXT-GAP-08` | YAML lines 133, 155, 168, 203-204, 230, 274, 293, 307 | BGS C.41, C.81, C.96 | `cbl` process, observable, zero nominal rate, `NU_CBL`, `lamb_cbl`, persistence, shock scale, and covariance witness present | liquidity not validated as empirical channel |
| `BGS-CODE-ALIGN-008` | `BGS-EXT-GAP-09` | YAML lines 75-77, 131-136, 140-141, 146-157 | BGS C.42-C.43, C.82-C.85, C.94-C.95, Appendix I | QE market clearing, GDP scaling, aggregate QE, endogenous QE rule, and observables present | no runtime or counterfactual validation |
| `BGS-CODE-ALIGN-009` | `BGS-EXT-GAP-10` | YAML declaration `constrained: [r]`, constraint block lines 143-144, policy rule lines 138-139 | BGS C.39-C.40, C.80 | notional rate and constrained-rate hook statically present | OBC/pydsge semantics require authorized run |
| `BGS-CODE-ALIGN-010` | `BGS-EXT-GAP-11` | YAML lines 122-157 and calibration/covariance blocks | BGS C.84-C.96 | shock processes and observables present | no likelihood, posterior, or shock-decomposition claim |
| `BGS-CODE-ALIGN-011` | `BGS-EXT-GAP-13` | `projectlib_bgs_estimation_script_raw.py`; `projectlib_qe_bgs_readme.md` | method/posterior path | script/readme witness data load, estimation prep, posterior/MCMC, and shock extraction path | blocked by `NO_RUN_BGS_MS02_2026_05_30` |
| `BGS-CODE-ALIGN-012` | `BGS-EXT-GAP-05`; `BGS-EXT-GAP-07` | YAML line 68 and calibration lines 186-204 | BGS C.25-C.26 and C.77 | calibration formulas for `QB`, `KB_Y`, `BB_Y`, `N_Y`, `D_Y`, `N_N`, `omega`, `OM`, `NU_*`, `MU`, and `NU_CBL` recorded; C.77 source scaling derived | candidate mismatch: source C.77 uses bank holdings `kb/bb`, while YAML line 68 uses total `k/b`; requires separate runtime or author-code check |

## No-Run Certificate

| field | value |
| --- | --- |
| certificate_id | `NO_RUN_BGS_EXTENSION_PACKAGE_2026_06_06` |
| reason no execution was attempted | The user requested derivation/source package work, not a pydsge or posterior run. Existing project rules also require a separate authorized executable plan for pydsge/OBC/likelihood/posterior paths. |
| local code inspected | `bgs_rnk_exo.yaml`, existing code registry, existing no-run certificate, and projectlib script/readme witness rows |
| forbidden conclusions | no solution, simulation, counterfactual, likelihood, posterior, MCMC/HMC, shock-decomposition, fit, or empirical sign/magnitude claim |
| next unblocker | separate PI-authorized executable replication plan with environment, data, package, runtime, and veto-diagnostic contract |

Code-alignment verdict:

```text
BGS_STATIC_CODE_ALIGNMENT_RECORDED
BGS_BANK_SCALING_RUNTIME_READINESS_BUNDLE_PARTIAL_PASS
CANDIDATE_YAML_LINE_68_SOURCE_CODE_MISMATCH_RECORDED
NO_RUN_CERTIFICATE_ACTIVE
```

# D48-A Activated QE pydsge Preflight Result

Date: 2026-06-19

Plan:
`docs/plans/bgs_d48_policy_qe_cbl_validation_after_d47_plan_2026_06_19.md`

Verdict:

```text
CLOSED_PASS_WITH_LIMITS_D48A_ACTIVATED_QE_PYDSGE_PREFLIGHT
```

## What Ran

D48-A created package-local pydsge YAML/data copies for four lanes:

| lane | L68 branch | `phi_qeb` | `phi_qek` |
| --- | --- | ---: | ---: |
| `l68b_benchmark` | official YAML L68-B | 0.0 | 0.0 |
| `l68a_benchmark` | package-local L68-A | 0.0 | 0.0 |
| `l68b_activated` | official YAML L68-B | 0.5 | 0.5 |
| `l68a_activated` | package-local L68-A | 0.5 | 0.5 |

The activated variants are non-benchmark diagnostic variants, inherited from
the D35 activated-feedback scenario. Source YAML and data were not edited.

## Main Result

All four variants loaded under pydsge with the same setup contract:

```text
54 dimensions
11 observables
same observable list
```

The likelihood smoke collected 64 starts finite across all four variants after
83 attempts.

| lane | finite likelihoods | median log probability |
| --- | ---: | ---: |
| `l68a_activated` | 64 / 83 | -45008.3698670929 |
| `l68a_benchmark` | 64 / 83 | -47766.87332330097 |
| `l68b_activated` | 82 / 83 | -46706.6294804389 |
| `l68b_benchmark` | 82 / 83 | -48830.7222460657 |

## Node Repair

The first run produced `contract_pass = false` because the runner's declared
diff checker expected alternating delete/add lines for adjacent parameters,
while unified diff grouped adjacent deletions before adjacent additions. Node
card `D48A-NODE-001` classified this as `EXPAND_NOW`; the checker was patched
to validate exact declared change-line sets with matching cardinality. The
rerun passed.

## Interpretation

D48-A connects D35 and D47 in a narrow executable-semantics sense:

```text
The activated-QE-feedback diagnostic can be represented as package-local pydsge
variants for both L68 branches, and those variants pass setup/loglike smoke.
```

This does not validate benchmark endogenous QE feedback because the benchmark
has `phi_qeb = phi_qek = 0`. It also does not validate QE transmission,
posterior behavior, counterfactuals, or headline QE effects.

## Next Frontier

The next safe rung, if continuing this lane, is:

```text
BGS_D48B_ACTIVATED_QE_PYDSGE_BOUNDED_RUNTIME_PROTOCOL
```

D48B must be a new evidence contract before runtime. It should decide whether
to run a 3-step or 5-step activated-variant mechanics pilot, which lanes to
include, what backend checks veto, and how to preserve the non-benchmark
boundary.

## Non-Claims

```text
NO_SOURCE_EDIT
NO_MCMC_IN_D48A
NO_POSTERIOR_VALIDITY
NO_CONVERGENCE
NO_COUNTERFACTUAL
NO_SHOCK_EXTRACTION
NO_BENCHMARK_ENDOGENOUS_QE_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_PYDSGE_DYNARE_EQUIVALENCE
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_HEADLINE_QE_CLAIM
```

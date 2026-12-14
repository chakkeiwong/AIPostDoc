# D46 Close Record

Date: 2026-06-19

Work order ID: `BGS-D46-SUPERVISED-7H-L68A-PYDSGE-DEBUG`

Supervisor: Codex

Worker: Codex local bounded worker

Time box: 7 hours authorized

Actual elapsed: bounded local run; first gate plus supervised repair completed inside time box

## Verdict

```text
CLOSED_PASS_WITH_LIMITS_D46_L68A_PYDSGE_EXECUTABLE_MECHANICS
```

## Objective Status

Partially achieved toward final BGS debugging. D46 successfully created a
package-local pydsge L68-A variant and showed it can pass setup, finite-start,
and bounded short sampler mechanics. D46 does not finalize the BGS model.

## Artifact Manifest

| artifact | role | status |
| --- | --- | --- |
| `work_order.md` | supervised timed worker contract | present |
| `docs/plans/bgs_d46_supervised_7h_l68a_debug_plan_2026_06_19.md` | D46 plan/evidence contract | present |
| `local_inputs/bgs_rnk_exo_l68b_official_copy.yaml` | official L68-B comparator copy | present |
| `local_inputs/bgs_rnk_exo_l68a_variant.yaml` | package-local L68-A variant | present |
| `local_inputs/BGS_est_data_copy.csv` | package-local data copy | present |
| `source_copy_hash_audit.tsv` | source/local hash audit | present |
| `l68a_variant_diff.md` | exact YAML variant diff | present |
| `run/d46_l68a_setup_loglike_and_short_mcmc.py` | bounded runner | present |
| `run/d46_setup_loglike_short_mcmc_result.json` | result manifest | accepted |
| `run/d46_prior_start_logprob_comparison.tsv` | L68-A vs L68-B same-start loglike table | present |
| `node_cards/node_d46_001_l68a_shared_start_finite_fraction.md` | supervised node-card repair | accepted |
| `run/output/d46_l68a_5step_sampler.h5` | L68-A short mechanics backend | accepted |
| `run/d46_l68a_step_logprob_summary.tsv` | short backend log-prob summary | present |
| `supervisor_review.md` | supervisor review | present |
| `senior_pi_readout.md` | PI readout | present |
| `close_record.md` | close record | present |

## Decision Table

| decision | primary criterion status | veto diagnostic status | main uncertainty | next justified action | not concluded |
| --- | --- | --- | --- | --- | --- |
| accept L68-A package-local pydsge executable lane | PASS_WITH_LIMITS | PASS: no source edit; one-row local variant; setup same contract; finite-start 108/108; 5-step backend accepted | L68-A has lower shared-start finite likelihood fraction than L68-B, and branch truth remains source/evidence question | D47 L68-A/L68-B executable branch synthesis and final-model gate | no posterior validity, convergence, parameter estimate, pydsge-Dynare equivalence, branch truth, final BGS model, shock/counterfactual/QE claim |

## Key Diagnostics

| diagnostic | L68-B official YAML | L68-A package-local variant |
| --- | --- | --- |
| branch vector | `L64-A/L68-B/EQ8-A` | `L64-A/L68-A/EQ8-A` |
| line-68 row | `k(-1), b(-1)` | `kb(-1), bb(-1)` |
| source/data edit | none | none |
| setup dimensions | 54 | 54 |
| observables | 11 | 11 |
| shared-start finite likelihoods | 107/108 | 87/108 |
| finite-start filtering for mechanics | not rerun in D46 | 108 finite starts after 108 attempts |
| short backend | D43 prior evidence exists | D46 5-step backend, shape `5 x 108 x 54` |
| short backend finite log-probs | N/A in D46 | 540/540 |
| accepted moves | N/A in D46 | 98 |

## Node Discovery Summary

| node proposal ID | title | supervisor disposition | next state |
| --- | --- | --- | --- |
| `D46-NODE-001` | L68-A has lower finite likelihood fraction on same prior starts | `APPROVE_EXPAND_NOW` | repaired through finite-start filtering; retained as branch diagnostic |

## Boundary And Non-Claim Check

| item | status |
| --- | --- |
| source/model edits avoided or authorized | PASS: source YAML/data hashes unchanged |
| external disclosure avoided or authorized | PASS: no external call |
| runtime/posterior boundaries respected | PASS: bounded setup/loglike/5-step mechanics only |
| branch truth/final-model claims avoided | PASS |
| endpoint drift avoided | PASS: D46 stayed on L68-A pydsge lane |

## Senior-PI Readout

D46 removes a major executable-evidence gap. Before D46, the runnable pydsge
evidence was for official YAML L68-B, while the planning-leading Dynare
candidate used L68-A. After D46, the L68-A pydsge lane exists as a package-local
variant and passes a bounded mechanics check.

The main caution is that L68-A is less forgiving on the same prior draws than
L68-B. That matters for branch synthesis, but it is not an immediate executable
blocker.

## Exact Next Frontier

```text
BGS_D47_L68A_L68B_EXECUTABLE_BRANCH_SYNTHESIS_AND_FINAL_MODEL_GATE
```

D47 should decide whether current evidence is enough to promote
`L64-A/L68-A/EQ8-A` as a final candidate with limits, retain a finite executable
family, or run a matched bounded L68-A/L68-B comparator before any final report.

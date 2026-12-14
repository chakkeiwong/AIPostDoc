# BGS Branch-Stress Residual Sensitivity Portfolio Gate Plan

Date: 2026-06-13

Objective:

```text
BGS_BRANCH_STRESS_RESIDUAL_SENSITIVITY_PORTFOLIO_GATE
```

Master-program row:

```text
0.859BB
```

## Authorization

The user authorized continuing from the 0.859BA decision package on 2026-06-13. The selected next
frontier was:

```text
AUTHORIZE_BGS_BRANCH_STRESS_RESIDUAL_SENSITIVITY_PORTFOLIO_GATE
```

## Objective Classification

```text
RUNTIME_BOUNDARY_OBJECTIVE_BLOCK_RESIDUAL_ONLY
```

This package may create isolated comparator `.mod` copies from the parser/residual-accepted
`BASE-A` file, edit only documented L64/L68/EQ8 comparator rows, run Dynare preprocessor checks,
run `resid(1);` through Octave/Dynare, and run small explicit nonzero initval probes that remain
residual-only.

It must not run `steady`, `check`, solver, simulation, estimation, likelihood, posterior,
MCMC/HMC, empirical code, YAML edits, or branch-truth promotion.

## Evidence Contract

| field | value |
| --- | --- |
| question | Are the retained L64/L68/EQ8 branch alternatives mechanically distinguishable under parser and residual-only diagnostics, and where do their branch-sensitive residual signatures concentrate? |
| exact baseline | `BASE-A` from `bgs_first_residual_only_runtime_entry_2026_06_13/run/bgs_resid.mod`: `L64-A`, `L68-A`, `EQ8-A`. |
| comparators | `L64-B_PRINTED_C75_POSITIVE_RD_LAG`, `L68-B_YAML_TOTAL_K_B`, `EQ8-B_SW_PFEIFER_NO_FACTOR`; `L64-C` only if a safe single equation exists. |
| primary criterion | Each safely authorable comparator has parser evidence, residual-only zero/probe evidence, and branch-sensitive residual signatures classified; each unauthorable comparator is closed with a precise source-equation blocker. |
| veto diagnostics | Any `steady`, `check`, solver, simulation, estimation, likelihood/posterior, MCMC/HMC, empirical code, YAML edit, undocumented branch edit, branch truth claim, BGS correctness claim, executable-readiness claim, or runtime-readiness claim. |
| explanatory diagnostics | Parser exit status, Dynare equation count, zero-init residual status, nonzero probe residual signatures for target rows, generated-code branch row tags, unchanged guard signatures. |
| artifact preserving result | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_branch_stress_residual_sensitivity_portfolio_gate_2026_06_13/` |
| not concluded | No branch truth, BGS correctness, singleton/corrected model, steady-state validity, determinacy, simulation validity, empirical replication, executable readiness, runtime readiness, thesis progress, product capability, or unsupervised-autonomy certification. |

## Default And Assumption Audit

| assumption | provenance | status | failure mode | early diagnostic |
| --- | --- | --- | --- | --- |
| `BASE-A` is the right comparator baseline | 0.859AY residual-accepted short file and 0.859BA interpretation | baseline | comparing against a stale draft gives irrelevant signatures | copy from `bgs_resid.mod` and record source hash |
| L64-B can be authored by flipping the line-64 SDF sign | L64B V3 surface and BGS node source anchor card | hypothesis/comparator | sign edit overstates source truth | label as printed-source stress branch only and compare target row residual sign |
| L64-C is not a single authored Dynare equation unless a finite sign choice is made | L64C fallback boundary uses `s64 in {-1,+1}` | reviewed boundary | fake comparator duplicates L64A/L64B or hides the unresolved source boundary | close as `BRANCH_COMPARATOR_BLOCKED_PENDING_SOURCE_PRECISE_EQUATION` if no safe single equation exists |
| L68-B can be authored by replacing bank-held `kb(-1),bb(-1)` with total `k(-1),b(-1)` | YAML line 68 and line-68 diagnostic package | comparator | accidental market-clearing reinterpretation | classify NRP-017 residual under L68 probe only |
| EQ8-B can be authored by omitting `(1+betabar*gamma)` in both capital-law rows | SW/Pfeifer code witness package | comparator | treating SW executable witness as BGS truth | classify NRP-009 sticky/flex residual coefficient difference only |
| nonzero initval probes are residual signatures, not states or data | 0.859BA zero-residual explanation | hypothesis only | probe residuals misread as failure/success of model economics | label probes as artificial row-targeted diagnostics and forbid promotion claims |
| static `resid(1)` collapses timing | Dynare static residual semantics | reviewed limitation | lag/current timing branches appear less distinguishable than dynamic equations | record that signatures are static-residual evidence only |

## Skeptical Plan Audit

| risk checked | verdict |
| --- | --- |
| wrong baseline | `PASS`: starts from 0.859AY byte-identical short residual file, not an older failed candidate. |
| proxy metrics | `PASS_WITH_LIMITS`: residual signatures only classify mechanical distinctions; they do not rank branch truth. |
| missing stop condition | `PASS`: close after all authorable comparators have parser/residual evidence or named source blockers. |
| unfair comparison | `PASS`: all authorable comparators use the same zero and probe initval families. |
| hidden assumptions | `PASS_WITH_LIMITS`: branch row edits and probe semantics are explicit hypotheses with non-claims. |
| stale context | `PASS`: carries L64/L68/EQ8 branches plus CBL/OBC/QE/YAML guards from 0.859BA. |
| environment mismatch | `PASS_WITH_LIMITS`: uses the same Octave/Dynare 5.0 residual-only route as 0.859AY. |
| artifact mismatch | `PASS`: parser/residual/probe logs directly answer branch mechanical distinguishability. |

Audit verdict:

```text
PASS_TO_EXECUTE_BGS_BRANCH_STRESS_RESIDUAL_SENSITIVITY_PORTFOLIO_GATE_WITH_LIMITS
```

## Comparator Portfolio

| comparator | branch vector | authoring action |
| --- | --- | --- |
| `BASE-A` | L64-A, L68-A, EQ8-A | copied unchanged from 0.859AY runtime file |
| `L64-B` | L64-B, L68-A, EQ8-A | flip NRP-015 banker SDF `rd(-1)` sign and relabel row |
| `L64-C` | unresolved sign/timing fallback | do not author unless a precise single source equation is available; otherwise close as source blocker |
| `L68-B` | L64-A, L68-B, EQ8-A | replace NRP-017 bank-held `kb(-1),bb(-1)` with total `k(-1),b(-1)` and relabel row |
| `EQ8-B` | L64-A, L68-A, EQ8-B | remove `(1+betabar*gamma)` factor from sticky/flex capital-law shock coefficients and relabel rows |

## Probe Families

| probe | explicit nonzero values | target |
| --- | --- | --- |
| `zero` | inherited all-zero initvals | parser/runtime entry parity |
| `probe_l64` | `rd = 0.01` | NRP-015 line-64 SDF sign residual |
| `probe_l68` | `k = 0.01`, `b = 0.02`, `kb = 0`, `bb = 0` | NRP-017 entrant net-worth asset base residual |
| `probe_eq8` | `eps_i = 0.01` | NRP-009 sticky/flex capital-law coefficient residuals |
| `probe_guard` | `eps_qe_b = 0.01`, `eps_qe_k = 0.02`, `cbl = 0.03` | guard/QE/CBL row sensitivity without empirical claims |

## Required Artifacts

```text
runbook.md
input_manifest.md
comparator_authoring_manifest.md
parser_result_matrix.md
residual_run_matrix.md
residual_signature_matrix.md
l64c_source_blocker_record.md
branch_stress_verdict.md
local_review.md
senior_pi_readout.md
close_record.md
```

## Hard Stops

```text
NO_STEADY
NO_CHECK
NO_STOCH_SIMUL
NO_PERFECT_FORESIGHT
NO_SOLVER
NO_SIMULATION
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_MCMC_OR_HMC
NO_EMPIRICAL_CODE
NO_YAML_EDIT
NO_UNDOCUMENTED_BRANCH_EDIT
NO_BRANCH_TRUTH_CERTIFIED
NO_BGS_CORRECTNESS_CLAIM
NO_EXECUTABLE_READINESS_CLAIM
NO_RUNTIME_READINESS_CLAIM
```

# D88 Phase Close Record

Date: 2026-06-24

## Verdict

```text
D88_FINITE_BUT_POSTERIOR_GEOMETRY_REMAINS_BLOCKED
```

D88 repaired the sampler-option syntax question and ran bounded H2/H3
diagnostics for the syntax-passing sampler families. It did not establish
posterior convergence, H2/H3 model choice, economic comparison readiness, or
overall BGS completion.

## What Changed

D88 separated parser support from posterior geometry. Dynare accepts the
manual quoted option-list form:

```text
posterior_sampler_options=('name', value, ...)
```

Bare-key forms fail in the preprocessor. The repaired runner created fresh
package-local `.mod`, data, mode, chain, log, TSV, JSON, and node-card
artifacts under the D88 package. No source YAML, source data, source model, or
installed Dynare source was edited.

After the completed run, the D88 runner was repaired package-locally to:

```text
fix preprocessor log-field propagation
short-circuit a sampler family after a Stage-A runtime-cost timeout
```

The repair preserves the completed result artifacts; it only improves future
D88-style reruns.

## Main Evidence

| artifact | role |
| --- | --- |
| `run/d88_staged_sampler_protocol_debug.py` | package-local staged parser/runtime/diagnostic runner |
| `run/d88_staged_sampler_protocol_debug_result.json` | final D88 result manifest |
| `run/d88_stage_a0_preprocessor_syntax_summary.tsv` | preprocessor-only sampler syntax evidence |
| `run/d88_stage_a_syntax_probe_summary.tsv` | bounded Stage-A runtime evidence |
| `run/d88_stage_b_bounded_diagnostic_summary.tsv` | bounded Stage-B posterior-geometry evidence |
| `run/d88_top_offenders.tsv` | leading raw split-Rhat offenders |
| `run/d88_top_whitened_eigendirections.tsv` | leading whitened eigendirection offenders |
| `node_cards/d88_node_001_sampler_protocol_debug.md` | compact node-card summary |

Final run tag:

```text
220351
```

Elapsed runtime:

```text
3143.061 seconds
```

## Syntax Result

| family | variant | H2 parse | H3 parse | D88 disposition |
| --- | --- | --- | --- | --- |
| RWMH Student | `rwmh_student_manual_quoted` | pass | pass | ran Stage A/B |
| RWMH Student bare-key | `rwmh_student_manual_bare_keys` | fail | fail | parser-blocked |
| TaRB quoted | `tarb_manual_quoted` | pass | pass | runtime-cost blocked |
| TaRB defaults | `tarb_default_opt` | pass | pass | runtime-cost blocked by earlier TaRB attempt |
| rotated slice quoted | `rotated_slice_manual_quoted` | pass | pass | Stage-A H2 timeout; H3 finite but blocked |
| rotated slice bare-key | `rotated_slice_manual_bare_keys` | fail | fail | parser-blocked |
| IMH Student | `imh_student_manual_quoted` | pass | pass | ran Stage A/B, geometry worse |
| normal RWMH four-block | `rwmh_normal_4block` | pass | pass | ran Stage A/B control |

## Stage-B Diagnostics

| family | candidate | finite | raw max Rhat | raw >1.1 | whitened max Rhat | whitened >1.1 | acceptance |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| RWMH Student | H2 | yes | `2.0026` | `40/45` | `1.7177` | `13/45` | `0.405-0.446` |
| RWMH Student | H3 | yes | `2.6308` | `35/45` | `1.4325` | `15/45` | `0.405-0.428` |
| IMH Student | H2 | yes | `4.4921` | `45/45` | `2.7509` | `23/45` | `0.0008-0.0033` |
| IMH Student | H3 | yes | `4.4904` | `45/45` | `4.0292` | `16/45` | `0.0008-0.0033` |
| normal RWMH four-block | H2 | yes | `2.6307` | `43/45` | `1.6480` | `12/45` | `0.423-0.480` |
| normal RWMH four-block | H3 | yes | `1.6938` | `42/45` | `1.5253` | `13/45` | `0.408-0.475` |

No Stage-B family met the D88 nomination criterion. No Stage-C run was
authorized by the evidence.

## Interpretation

D88 rules out the simplest sampler-option explanation for the D86/D87 block.
The problem is not that Dynare could not parse better sampler options, and it
is not solved by simply moving from two-chain RWMH to heavy-tailed RWMH,
independent MH, or four-block normal RWMH. The posterior geometry remains
broadly blocked across raw and covariance-whitened diagnostics.

TaRB and rotated slice remain informative but not ready as plug-in fixes:
TaRB is runtime-cost blocked at tiny chain length, and rotated slice consumed
large Stage-A time with one H2 timeout and no symmetric finite H2/H3 gate.

The strongest surviving implication is that the next phase should investigate
model/prior/identification geometry and the paper-zero H2/H3 construction
itself, rather than running another blind sampler ladder.

## Required Next Frontier

```text
D89_POSTERIOR_GEOMETRY_SOURCE_MODEL_IDENTIFICATION_REPAIR_GATE
```

D89 should work backward from posterior/economic comparison readiness and ask
whether the H2/H3 paper-zero candidates have a source/model/prior
identification problem that sampler changes cannot repair. The first checks
should compare D88 offender families against D86/D87, D75-D positive-anchor
evidence, source paper priors, and code parameter mappings before any new
longer MCMC.

## Nonclaims

```text
No posterior convergence.
No posterior validity.
No H2/H3 model selection.
No economic comparison.
No full active 54-row BGS model.
No pydsge-Dynare equivalence.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline replication.
No final unique BGS truth claim.
No final code/doc gate pass.
No overall project completion claim.
```

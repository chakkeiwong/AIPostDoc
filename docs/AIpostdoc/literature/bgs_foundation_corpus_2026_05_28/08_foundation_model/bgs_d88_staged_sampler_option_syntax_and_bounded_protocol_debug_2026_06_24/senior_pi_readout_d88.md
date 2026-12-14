# Senior PI Readout: D88

Date: 2026-06-24

## Bottom Line

D88 solved the sampler syntax problem, but not the posterior geometry problem.
The H2/H3 paper-zero candidates can run bounded finite diagnostics under
several Dynare sampler variants, yet every Stage-B branch still fails the
convergence gate. This is not ready for model choice or economic analysis.

## Key Result

| family | H2 raw / white max Rhat | H3 raw / white max Rhat | decision |
| --- | ---: | ---: | --- |
| RWMH Student | `2.0026 / 1.7177` | `2.6308 / 1.4325` | finite, blocked |
| IMH Student | `4.4921 / 2.7509` | `4.4904 / 4.0292` | reject as rescue path |
| normal RWMH four-block | `2.6307 / 1.6480` | `1.6938 / 1.5253` | finite control, blocked |

TaRB parsed but is runtime-cost blocked. Rotated slice parsed, but H2 timed out
at Stage A and H3 still failed the geometry gate.

## Recommendation

Do not run another blind sampler ladder. The next useful phase is D89:

```text
D89_POSTERIOR_GEOMETRY_SOURCE_MODEL_IDENTIFICATION_REPAIR_GATE
```

D89 should inspect whether the H2/H3 paper-zero candidates have a
source/model/prior/identification problem that sampler changes cannot repair.
The first comparison should be D88 offenders versus D86/D87 geometry, the
D75-D positive-anchor candidate, source-paper priors, and code parameter
mappings.

## Current Best Paths

| role | path |
| --- | --- |
| D88 plan | `docs/plans/bgs_d88_staged_sampler_option_syntax_and_bounded_protocol_debug_plan_2026_06_24.md` |
| D88 package | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d88_staged_sampler_option_syntax_and_bounded_protocol_debug_2026_06_24/` |
| D88 result JSON | `run/d88_staged_sampler_protocol_debug_result.json` |
| D88 node card | `node_cards/d88_node_001_sampler_protocol_debug.md` |
| D88 close | `d88_phase_close_record.md` |

## Nonclaims

D88 is not posterior convergence, not H2/H3 model choice, not economic
analysis, not final BGS truth, and not final code/doc completion. It is a
useful debugging result because it moves the blocker from sampler syntax to
posterior geometry and source/model identification.

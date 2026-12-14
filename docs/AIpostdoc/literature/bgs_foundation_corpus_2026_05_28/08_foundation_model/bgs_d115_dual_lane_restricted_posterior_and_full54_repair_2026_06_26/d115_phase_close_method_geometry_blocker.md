# D115 Phase Close: Dual-Lane Debugging Method-Geometry Blocker

Date: 2026-06-26

## Verdict

```text
D115_DUAL_LANE_CLOSED_WITH_POSTERIOR_METHOD_GEOMETRY_BLOCKER
```

D115 did not produce final BGS code or a final BGS document. It did produce a
cleaner diagnosis: both the restricted posterior lane and the active/full-54
repair lane are finite and runnable under package-local pydsge/DIME mechanics,
but they remain blocked by posterior/method geometry. The remaining failure is
not explained by a missing source-backed scalar parameter update or by the
sorted-root transform accounting.

## Lane A Result

Lane A tested the D75-D/D76/D110 current-best restricted candidate under a
bounded author-style DIME posterior diagnostic.

| item | result |
| --- | --- |
| finite log probabilities | `49152 / 49152` |
| accepted moves | `12964` |
| rough min ESS | `508.7580575234856` |
| max split R-hat | `1.3949441646499776` |
| primary gate | failed: max split R-hat above `1.20` |
| follow-up A2 | failed: post-burn and source-coordinate windows still show persistent geometry |

Lane A therefore remains:

```text
D115_LANE_A_POSTERIOR_MIXING_BLOCKED_BY_PERSISTENT_GEOMETRY
```

## Lane B Result

Lane B pursued active `lamb_cbl` and full-54 restoration through source-backed
nodes, not blind scalar branching.

| node | result |
| --- | --- |
| B6b `lamb_cbl` under shock update | best at boundary `1e-6`; active `lamb_cbl` remains boundary/nonidentified |
| B8 `phi_y=0`, `rho_lk=0.95` | finite/moving, max R-hat `1.3882287417397507` |
| B11 add `phiss=8.0` | finite/moving, better local log kernel, worse max R-hat `1.4576975126168563` |
| B16 recenter at B11 best sampled point | finite/moving, best log probability `-1029.8973765246585`, max R-hat `1.4101998942246547` |
| B17 sorted-root audit | round-trip gap is expected sorted-root quotient geometry, not a transform-accounting bug |

The best runnable D115 artifact is diagnostic, not final:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d115_dual_lane_restricted_posterior_and_full54_repair_2026_06_26/run/d115_lane_b16_b11_best_recenter_sensitivity_probe.py
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d115_dual_lane_restricted_posterior_and_full54_repair_2026_06_26/run/output/d115_lane_b16_b11_best_recenter_dime_64w256.h5
```

## Remaining Blockers

| blocker | current evidence | consequence |
| --- | --- | --- |
| posterior/method geometry | all tested finite DIME variants have max split R-hat above `1.20`; B16 still has `44 / 45` parameters above `1.20` | cannot claim posterior validity or final code readiness |
| active `lamb_cbl` | conditional profiles repeatedly prefer boundary/near-zero values | full-54 active restoration remains unresolved |
| full BGS model truth | restricted candidates remain diagnostics; active/full-54 surface not accepted | no final BGS truth, shock extraction, or counterfactual readiness |
| method choice | DIME mechanics are runnable but not mixing-accepted | next phase needs a sampler/method protocol or return to Dynare/pydsge matching |

## Decision Table

| decision | status |
| --- | --- |
| Is Lane A posterior-valid? | No |
| Is Lane B active/full-54 model repaired? | No |
| Is the B16 round-trip anomaly a transform bug? | No; B17 shows expected sorted-root quotient geometry |
| Is there a final code candidate? | No |
| Is there a final report/doc candidate? | No; only a phase blocker report |
| What is the next justified action? | Start a new method-geometry phase or return to Dynare/pydsge matching/model-design decisions |

## Nonclaims

This close record does not claim posterior convergence, final BGS code, final
BGS document, active `lamb_cbl` repair, full-54 BGS truth, shock extraction, or
counterfactual readiness.

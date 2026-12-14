# BGS D89 Posterior Geometry Source/Model Identification Repair Gate Plan

Date: 2026-06-25

## Phase Objective

D89 works backward from the failed D88 sampler/proposal protocol. The objective
is to decide whether the H2/H3 paper-zero posterior-geometry block is caused by
a source/model/prior/identification problem rather than by sampler syntax or
ordinary RWMH tuning.

The phase closes with exactly one of:

```text
D89_SOURCE_BACKED_REPAIR_CANDIDATE_READY_FOR_BOUNDED_POSTERIOR_PREFLIGHT
D89_H2_H3_WEAK_IDENTIFICATION_OR_NONIDENTIFICATION_REPORTED_WITH_EVIDENCE
D89_RETURN_TO_D75D_RESTRICTED_POSTERIOR_PROTOCOL_RECOMMENDED
D89_BLOCKED_PENDING_SPECIFIC_SOURCE_OR_CODE_EVIDENCE
```

D89 is not overall BGS completion.

## Entry Conditions

| prerequisite | status |
| --- | --- |
| D75-D positive-anchor restricted candidate | finite/PD 45-row mode; `lamb_cbl=0.149` fixed |
| D76 pydsge/Dynare mapping | 45-row restricted surface documented |
| D86 H2/H3 posterior preflight | finite MH4000 but broad Rhat blocked |
| D87 geometry audit | whitening still shows low-dimensional blocked directions |
| D88 sampler syntax/protocol debug | syntax repaired; finite Stage-B branches still blocked |
| final posterior/economic/model-choice readiness | blocked |

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the D88 H2/H3 geometry failure point to a source/model/prior/identification defect in the paper-zero candidates, and what is the next source-backed repair path? |
| baseline/comparator | D75-D positive-anchor restricted candidate with fixed `lamb_cbl=0.149`, D86/D87 H2/H3 RWMH geometry, and D88 sampler/proposal diagnostics |
| primary pass criterion | A source/code/prior-backed explanation that maps persistent offenders to a concrete model/prior/mapping hypothesis, plus either a small bounded diagnostic that supports it or a justified no-runtime repair recommendation |
| diagnostics that can veto | unsupported source claims; treating Rhat proxy improvements as posterior validity; stale artifacts; hidden YAML/source-model edits; blind sampler ladder; final model/economic claims; missing D75-D comparator |
| explanatory diagnostics | offender overlap tables, prior/support/proximity tables, D75-D vs H2/H3 fixed-row delta, source/code line anchors for CBL/NU_CBL/financial block, covariance/eigendirection overlap, finite/log-posterior mechanics |
| nonclaims | no posterior validity, no H2/H3 model choice, no economic comparison, no final BGS truth, no full 54-row model, no shock/counterfactual readiness, no final code/doc gate |
| preserving artifacts | D89 plan, D89 analysis script, TSV/JSON tables, node card, close record, gap ledger, senior-PI readout, and master-program update |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| D75-D as positive anchor | D75-D/D76/D77/D80 reports | nearest finite/PD restricted candidate with same 45-row surface except CBL paper-zero changes | D75-D may itself not be posterior-converged | use as code/geometry comparator, not truth or posterior validity | reviewed baseline |
| D86/D87/D88 offender tables | completed phase artifacts | direct evidence of persistent H2/H3 geometry block | stale or cross-run field mismatch | read result JSON/TSV directly and record paths | reviewed evidence |
| No new long MCMC before source/model hypothesis | D88 verdict | sampler variants failed; blind lengthening would not answer the cause | may miss a pure chain-length solution | D86/D87/D88 already veto blind length; D89 first runs read-only mapping | reviewed stop rule |
| Prior proximity and support diagnostics | standard posterior-geometry debugging | offenders near bounds, weak priors, or broad supports can explain ridges | prior diagnostics do not prove identification failure | use as explanatory evidence only | diagnostic |
| H2/H3 paper-zero interpretation | D83-D86 source/code repair | current source-backed variants under comparison | paper-zero text may still have another interpretation | keep branch labels and do not claim unique BGS truth | hypothesis |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D89 compares H2/H3 to D75-D positive anchor, not to a random failed candidate. |
| proxy metric promoted | PASS: offender overlap and prior proximity can nominate hypotheses only; they do not certify posterior validity. |
| missing stop condition | PASS: close labels distinguish repair-ready, weak-identification report, D75-D return recommendation, and source/code blocker. |
| unfair comparison | PASS: D89 records candidate role, fixed-row deltas, and nonclaims before any runtime. |
| hidden assumption | PASS: all material defaults are recorded; H2/H3 paper-zero remains a hypothesis, not a truth claim. |
| stale context | PASS: D89 reads current D76/D86/D87/D88 files directly and writes fresh D89 artifacts. |
| artifacts would not answer question | PASS: first artifact is a cross-phase offender/source/prior/mapping table; this directly tests whether sampler-blocked directions align with model/prior/identification changes. |

Plan verdict:

```text
D89_PLAN_AUDITED_AUTHORIZED_FOR_SOURCE_MODEL_IDENTIFICATION_DEBUG
```

## Execution Ladder

1. Build D89 cross-phase offender and prior/mapping table from D76, D86, D87,
   and D88 artifacts.
2. Compare H2/H3 `.mod` files against D75-D for fixed-row, prior, and model
   equation deltas, especially `lamb_cbl`, `NU_CBL`, lagged CBL cashflow,
   leverage, policy, shock, and measurement blocks.
3. Inspect whether persistent D86-D88 offenders are:
   - near bounds or prior tails;
   - broadly supported/weakly regularized;
   - tied to CBL/financial equations changed by paper-zero;
   - also problematic in the D75-D anchor.
4. Create explicit hypothesis nodes:
   - source-backed model-delta repair;
   - prior/support/identification repair;
   - weak-identification/nonidentification report;
   - return-to-D75-D posterior protocol.
5. Run a bounded diagnostic only if a source-backed hypothesis says what the
   diagnostic should answer. Otherwise, close with the justified no-runtime
   phase verdict.
6. Write D89 close record, gap ledger, senior-PI readout, node card, and master
   program update.

## Forbidden Actions

- Editing source YAML, source data, source model files, or installed Dynare.
- Unbounded posterior/MCMC.
- Shock extraction, historical decomposition, or counterfactual runtime.
- H2/H3 model choice from failed or partial convergence diagnostics.
- Economic analysis before posterior diagnostics pass.
- Treating D75-D as final truth.
- Treating D89 mapping tables as posterior validity.

## Close Conditions

```text
D89_SOURCE_BACKED_REPAIR_CANDIDATE_READY_FOR_BOUNDED_POSTERIOR_PREFLIGHT
D89_H2_H3_WEAK_IDENTIFICATION_OR_NONIDENTIFICATION_REPORTED_WITH_EVIDENCE
D89_RETURN_TO_D75D_RESTRICTED_POSTERIOR_PROTOCOL_RECOMMENDED
D89_BLOCKED_PENDING_SPECIFIC_SOURCE_OR_CODE_EVIDENCE
```

## Execution Result

D89 executed on 2026-06-25 and closed as:

```text
D89_H2_H3_WEAK_IDENTIFICATION_OR_NONIDENTIFICATION_REPORTED_WITH_EVIDENCE
D89_RETURN_TO_D75D_RESTRICTED_POSTERIOR_PROTOCOL_RECOMMENDED
D89_PHASE_CLOSE_NOT_OVERALL_BGS_COMPLETION
```

The phase produced two read-only diagnostics:

| diagnostic | result |
| --- | --- |
| `run/d89_source_model_identification_audit.py` | joined D76/D86/D87/D88 evidence and recommended returning to D75-D restricted protocol unless a new source-backed paper-zero repair appears |
| `run/d89_cbl_zero_algebra_and_covariance_delta.py` | showed that H2/H3 zero bank-effect rows while leaving an active CBL empirical process; H2 also retains lagged CBL cashflow |

No new posterior runtime was launched because D89 did not nominate a source-backed
runtime branch. The required next frontier is:

```text
D90_D75D_RESTRICTED_POSTERIOR_PROTOCOL_OR_CBL_OBSERVATION_STATE_REPAIR_DECISION
```

The phase close artifacts are:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d89_posterior_geometry_source_model_identification_repair_gate_2026_06_25/d89_phase_close_record.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d89_posterior_geometry_source_model_identification_repair_gate_2026_06_25/d89_gap_ledger.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d89_posterior_geometry_source_model_identification_repair_gate_2026_06_25/senior_pi_readout_d89.md
```

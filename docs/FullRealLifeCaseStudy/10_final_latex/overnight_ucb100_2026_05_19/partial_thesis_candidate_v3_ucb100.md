# Partial Thesis Candidate V3: UCB100 Chapter-MCTS Addendum

Date: 2026-05-19
Artifact label: `partial_thesis_candidate`
Review target required: `final_thesis_artifact`

## Executive Academic Summary

This addendum reports the UCB100 chapter-completion MCTS run. It is a research-salvage and
tool-design artifact. It is not a corrected BGS model, not an implementation-ready Dynare model,
not a production likelihood or TFP artifact, and not a thesis-grade final monograph.

The run executed 100 controller ticks as 20 selected nodes with 5 rounds each. Its main improvement
over the previous partial candidate is not final closure; it is sharper chapter substance and a
more disciplined frontier:

- the Dynare diagnostic portfolio now has a branch-specific steady-state blocker and badge update;
- the household chapter has a fuller primitive family, RANK/H2M mapping, and certified generic
  C.57 non-equivalence;
- the banking chapter has sharper C.75 settlement, C.77 source/runtime, C.71 coefficient, and C.76
  timing/scale packets;
- the real-side chapter has investment, Calvo price, Calvo wage, and utilization/capital
  normalization packets;
- the data chapter has extra-column, covariance-policy, and state-observable order contracts;
- the OBC chapter has a typed complementarity contract and translation alternatives;
- tool-design requirements now include a frontier scorecard schema.

The correct final label remains `partial_thesis_candidate` because several model chapters are still
partial and every implementation/data/runtime/likelihood gate remains below production readiness.

## Method: UCB-Style Chapter-Completion Search

The controller used the canonical score:

```text
raw_value =
  thesis_value
+ chapter_completion_impact
+ dependency_unlock
+ mod_candidate_unlock
+ uncertainty_reduction
+ exploration_bonus_capped
+ evidence_availability
- expected_cost
- overclaim_risk
- local_completion_risk
```

and added a UCB-like visit-count bonus. Each selected node recorded a scorecard and one-sentence
justification. The run enforced anti-drilling: no family exceeded 40 percent of the budget, and 70
percent of selected nodes were exploration-oriented.

The stop status is budget exhaustion with frontier open, not research completion.

## Dynare Diagnostic Portfolio

The portfolio remains a diagnostic instrument. Static inventory confirmed 17 branch reports and 14
diagnostic `.mod` files. The lead broad branch, `bgs-branch-iter07-b`, remains useful because it has
source/equation-count/timing evidence, but it does not have an admitted steady state. Its `.mod`
file explicitly uses placeholder parameter assignments and zero initvals for diagnostic parsing and
optional residual experiments, not paper/YAML calibration.

Therefore the `steady_state`, `determinacy`, `OBC_runtime`, `data_contract`, and
`likelihood_readiness` badges remain blocked. No candidate is implementation-ready.

## Household Block

The run improved the household chapter in three ways.

First, it made the primitive family explicit: growth-normalized habit utility, separable labor
disutility, a Ricardian Euler/SDF route, H2M budget-like consumption rule, type aggregation, and
quadratic portfolio adjustment costs for household capital/bond holdings.

Second, it clarified that the YAML RANK/H2M split is a model-variant representation, not a literal
copy of the compact paper equations. The paper witness is compact; YAML carries `c_r`, `c_h2m`,
`l_r`, and `l_h2m`.

Third, MathDevMCP certified the generic non-equivalence route:

```text
gamma*(h*gamma - h/gamma) = h*(gamma**2 - 1)
```

Thus `h gamma` and `h/gamma` are not interchangeable under the same variable normalization unless
additional restrictions hold. This strengthens the C.57 normalization fork but does not justify a
final typo claim because source-layer and alternate-normalization worlds remain.

## Banking Block

The run sharpened the banking chapter without closing it.

For C.75, the negative deposit-return contribution in YAML is primitive-compatible under a
settlement route where lagged deposit repayment is a cost in intermediary net-worth valuation. The
positive paper/OCR reading remains source-review debt. No final error claim is made.

For C.77, paper bank-held assets and YAML aggregate assets are not generically equivalent without
extra market-clearing/substitution assumptions. The correct tree therefore preserves bank-held,
aggregate-shortcut, market-clearing-substituted, and source-generation/bug worlds.

For C.71 and C.76, the run strengthened term-class and timing/scale packets. C.71 is tied to the
binding incentive-constraint FOC; C.76 uses beginning-of-period assets and deposits, current
returns, survival, and growth scaling. Coefficient-level global proof remains open.

## Real-Side Block

The real-side chapter now has four clearer proof packets:

- investment adjustment costs generate the Tobin-Q forward investment equation qualitatively
  matching C.58/YAML;
- Calvo price setting with indexation and Kimball curvature generates the price Phillips curve
  structure;
- Calvo wage setting with indexation generates the wage Phillips curve structure and links to the
  wage MRS object;
- effective capital must remain distinct from physical capital, with utilization entering
  `keff = k(-1) + cap`.

These are thesis-useful primitive packets, not coefficient-level admission of C.58-C.68.

## Measurement And Data

The final CSV has 17 columns including date and 187 data rows. YAML declares 11 observables. The
extra CSV columns are not silently usable by the baseline likelihood. They must be classified as
excluded, auxiliary, variant observables, or source-only witnesses.

The script and paper support a measurement-error policy candidate: small measurement errors with
variance tied to time-series variance and a special smaller FFR error. This is a contract witness,
not an implemented covariance matrix.

The baseline state-observable order should follow the YAML observable order until a named variant
contract says otherwise. Production likelihood remains blocked because there is no solved state
vector, no instantiated covariance, no missingness policy, and no reference likelihood target.

## OBC/Lower-Bound Semantics

The OBC chapter remains mathematically accepted and runtime-blocked. The run added a typed contract:
constrained variable, shadow variable, lower bound, inequalities, complementarity expression,
source context, and runtime validation flag. Product-zero alone remains insufficient because it
does not encode the inequalities. Literal `max` remains fail-closed diagnostic behavior. YAML
`r=rn` remains a source-placeholder/runtime-context candidate, not an ordinary unconstrained Taylor
rule claim.

MathDevMCP did not certify a substitution-style OBC identity under `r=xbar`; this is recorded as a
tool limitation in assumption rewriting, not as evidence against the hand complementarity proof.

## Tool-Design Lessons

The run produced a stronger tool-design agenda:

- a `frontier_scorecard` schema for ordinal scores, justifications, visits, UCB bonus,
  concentration share, exploration picks, and stop class;
- a DynareMCP `mod_candidate_badges` schema;
- a typed OBC contract shared by DynareMCP and MathDevMCP;
- a data-contract schema separating final CSV, static script, raw parity, observable policy,
  covariance, and likelihood readiness;
- DSGE primitive-derivation templates in MathDevMCP;
- assumption-substitution and inequality reasoning support in MathDevMCP.

## Forbidden Claims

This artifact does not claim:

- final corrected BGS model;
- definitive paper typo or code bug;
- implementation-ready `.mod`;
- production Dynare readiness;
- OBC runtime validation;
- raw-source data parity;
- production likelihood/filter readiness;
- TFP readiness;
- posterior/HMC readiness;
- thesis-grade final monograph.

## Remaining Frontier

Highest-value next frontier:

1. `CH-DYN-SS-01a-PARAMFUNC-PARITY`;
2. `CH-DYN-SS-01b-BOUNDARY-DRIVER-STEADY-STATES`;
3. `CH-BANK-C75-SOURCE-01`;
4. `CH-BANK-C77-RUNTIME-01`;
5. `CH-BANK-C71-C76-PROOF-01`;
6. `CH-REAL-COEFF-01`;
7. `CH-REAL-KIMBALL-01`;
8. `CH-HH-FULL-CHAPTER-01`;
9. `CH-HH-SDF-01`;
10. `CH-DATA-RAW-01`;
11. `CH-DATA-COV-IMPLEMENT-01`;
12. `CH-OBC-RUNTIME-01`;
13. `TOOL-FRONTIER-SCHEMA-01`;
14. `TOOL-MOD-BADGE-SCHEMA-01`.

## Label Decision

```text
label: partial_thesis_candidate
reason: materially stronger scholarly partial synthesis, but several substantive chapters remain
partial and implementation/runtime/data/likelihood/TFP gates remain blocked.
```


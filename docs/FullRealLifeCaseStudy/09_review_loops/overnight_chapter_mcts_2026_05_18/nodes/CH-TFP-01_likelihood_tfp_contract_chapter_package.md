# CH-TFP-01 Likelihood And TFP Readiness Contract

Date: 2026-05-18
Target class: `chapter_package`
Objective class: `research_salvage` and `tool_design`

## Controller Header

```text
node_id: CH-TFP-01
parent_id: CH-DATA-01
target_chapter: State-space, likelihood, and TFP readiness contract
chapter_completion_impact: converts likelihood/TFP blockers into a contract-only chapter section
chapter_package_requirements_advanced: model background; readiness ladder; forbidden claims;
  implementation implications; next tests
chapter_package_requirements_missing: solved transition object; state ordering; covariance;
  reference likelihood parity target; synthetic/real-data diagnostic split
chapter_readiness_before: candidate_contract_only
chapter_readiness_after: chapter_package_accepted_contract_only_production_readiness_blocked
depth: 2
max_depth: 4
local_round_budget: 5
parent_chapter_gap: likelihood/TFP blockers needed to become reader-facing contract rather than
  an undifferentiated stop
selection_score: 14
rounds_used: 5
disposition: chapter_package_accepted_contract_only_with_production_gates_blocked
```

## Round 1: Evidence And Hypotheses

Primary witnesses:

- `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_tfp_likelihood_contract/chapter_package_candidate.md`;
- `docs/FullRealLifeCaseStudy/03_research_dossiers/tfp_likelihood_readiness/chapter_dossier.tex`;
- `docs/plans/dynaremcp_bgs_real_test_phase_7_state_space_likelihood_readiness_2026-05-14.md`;
- `docs/plans/dynaremcp_bgs_real_test_phase_8_tfp_porting_plan_2026-05-14.md`;
- measurement/data node `CH-DATA-01`;
- diagnostic portfolio node `CH-DYN-01`;
- existing TFP/readiness dossier.

Hypothesis worlds:

| World | Statement | Status |
| --- | --- | --- |
| `TFP-CH-W1-CONTRACT-ONLY` | a readiness contract chapter can be accepted without code generation | admitted |
| `TFP-CH-W2-SYNTHETIC-SHAPE-SMOKE` | future exploratory shape checks may be useful | future child |
| `TFP-CH-W3-FIXED-PARAMETER-FILTER` | fixed-parameter real-data filter is ready now | blocked |
| `TFP-CH-W4-POSTERIOR-HMC` | HMC/posterior work can begin now | rejected/out of scope |

## Chapter Model Background

The TFP chapter is the bridge between a reconstructed DSGE branch and a statistical state-space
object. The economic model supplies transition equations, shocks, parameters, and measurement
equations. The data contract supplies observables, dates, transformations, missingness, and
measurement covariance. Only when both sides are explicit can TensorFlow Probability evaluate a
likelihood or posterior kernel.

The BGS case study is not at that stage. It has diagnostic `.mod` candidates, partial data
contracts, and several local mathematical subclaims. It does not have a solved transition object,
a complete state vector, an admitted observation function, a covariance policy, or a reference
likelihood target. The thesis-useful contribution of this chapter is therefore a gate ladder: it
explains what would have to exist before implementation can safely begin.

## Round 2: Derivations And Gate Logic

Proposition 1: production likelihood readiness is not admitted.

Proof. A likelihood/filter requires:

```text
x_t = f_theta(x_{t-1}, epsilon_t)
y_t = h_theta(x_t, eta_t)
```

plus an ordered state vector, shock vector, observable vector, measurement covariance or zero-error
policy, missingness policy, parameter vector, and reference likelihood target. The Trial-2 TFP
candidate records that the pilot lacks an admitted solved transition object, ordered state vector,
observation function, covariance, missingness policy, fixed parameter vector, and reference target
(`phase10a_trial2_tfp_likelihood_contract/chapter_package_candidate.md`, lines 45-68). Therefore
production likelihood readiness is blocked.

Proposition 2: contract-only planning is safe and thesis-useful.

Proof. A contract-only chapter states what objects are required before code generation. It does
not execute code, infer likelihood values, or claim posterior validity. It converts the blocker into
a checklist and prevents premature TFP/HMC execution.

### Competing-World Synthesis

`TFP-CH-W1-CONTRACT-ONLY` is admitted because it is a documentation and governance object. It
states requirements without pretending those requirements are met.

`TFP-CH-W2-SYNTHETIC-SHAPE-SMOKE` is a future child world. It may be useful for checking array
shapes, masking conventions, and API wiring, but it would still be diagnostic-only and could not
validate real-data likelihood values.

`TFP-CH-W3-FIXED-PARAMETER-FILTER` is blocked until a branch has a solved state transition,
observable map, covariance policy, parameter vector, and reference target.

`TFP-CH-W4-POSTERIOR-HMC` is rejected as a current path. HMC would test a posterior kernel whose
likelihood component is not yet trusted; it would confound model, data, likelihood, and sampler
errors.

## Round 3: Provisional Disposition And Children

Admitted local subclaims:

1. Production likelihood/filter readiness is not admitted.
2. Contract-only TFP planning is safe and useful.
3. Posterior/HMC work is out of scope until fixed-parameter likelihood parity is defined.

Expanded child nodes:

| Child node | Reason |
| --- | --- |
| `CH-TFP-01a-SYNTHETIC-SHAPE-SKELETON` | future exploratory shape-only skeleton, not production |
| `CH-TFP-01b-FIXED-PARAM-PARITY-TARGET` | define reference likelihood target after state/data gates |
| `CH-TFP-01c-STATE-SPACE-SCHEMA` | map accepted branch variables to state/observation schema |

### Next Tests

| Test | Pass condition | Fail/block condition |
| --- | --- | --- |
| State-space schema draft | states, shocks, parameters, and observables are listed for one named branch | any object is implicit or branch-ambiguous |
| Measurement covariance policy | covariance or zero-error policy is explicit for every observable | covariance omitted or inferred from CSV existence |
| Fixed-parameter parity target | reference backend, parameter vector, data slice, and comparison metric are defined | no reference target or missing model/data gates |
| Synthetic shape smoke | shape-only model runs with declared fake data and no real-data claim | used as production evidence |
| Real-data likelihood gate | all previous gates pass and the run is explicitly allowed | any previous gate blocked |

## Round 4: Chapter Integration And `.mod` Implications

Chapter-package status:

```text
chapter_package_accepted_contract_only
```

Scope of acceptance:

- accepted as a readiness-contract chapter package;
- not accepted as TFP implementation;
- not accepted as real-data likelihood readiness;
- not accepted as posterior/HMC readiness.

`.mod` implications:

- no `.mod` candidate is created by this node;
- future `.mod` promotion to likelihood-related use requires the `data_contract` and
  `likelihood_readiness` badges to pass;
- synthetic smoke tests, if later allowed, must be labelled shape-only.

## Round 5: Review, Codex Response, And Backpropagation

Claude review target: `chapter_package`.

Expected review question:

> Does this node admit a contract-only likelihood/TFP chapter package while blocking production
> likelihood, TFP implementation, posterior, and HMC claims?

Backpropagation:

```text
chapter_readiness_before: candidate_contract_only
chapter_readiness_after: chapter_package_accepted_contract_only_production_readiness_blocked
remaining_gap: solved transition, state order, covariance, reference likelihood parity target
next_selected_child: CH-CROSS-01
```

Tool-design requirement:

```text
original_failure: agents were tempted to treat finite likelihood or diagnostic .mod files as TFP
  readiness
attempted_remedy: readiness contract chapter separates contract-only planning from production
  implementation
result_of_remedy: TFP chapter can be accepted as contract-only without code execution
remaining_failure: no schema forces state/data/reference target completeness before TFP generation
owner_mcp_or_skill: future TfpPortMCP or DynareMCP TFP-readiness bridge
schema_or_api_need: state_space_readiness_contract with states, shocks, observables, covariance,
  parameters, reference target, and allowed diagnostic level
motivating_case_artifact: phase10a_trial2_tfp_likelihood_contract/chapter_package_candidate.md
proposed_acceptance_test: TFP code generation refuses production mode unless every readiness field
  is pass or justified not_applicable
```

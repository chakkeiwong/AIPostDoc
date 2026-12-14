# AI-PostDoc Supervised PI-Facing Workbench Pilot Preflight

Date: 2026-06-10
Status: execution plan

## Objective

Prepare, but do not execute, the next master-program frontier:

```text
SUPERVISED_PI_FACING_WORKBENCH_PILOT_PLAN
```

The preflight block must select one active research artifact, write the PI decision contract, define the
supervision-loss metric, prepare review/checklist templates, and close with a ready/not-ready verdict.
It must stop before modifying or running Workbench on the selected research artifact.

## Antecedents

Trial C close:

```text
docs/AIpostdoc/reviews/trial_c_adoption_case_dossier_slice_2026_06_10/close_record.md
```

Master-program gate:

```text
MS10P-C6 supervised_pi_facing_workbench_pilot_gate
```

## Evidence Contract

Question:

```text
Which active research artifact is best suited for the first supervised PI-facing Workbench pilot, and
what exact decision contract should govern that pilot?
```

Baseline/comparator:

```text
Candidate artifacts are live BGS/Snapshot research artifacts with known wrong-next-action risk. The
pilot should not choose the easiest artifact; it should choose the artifact where supervision-loss is
real, bounded, and measurable.
```

Primary selection criterion:

```text
Select the artifact that gives the clearest PI approve/reject decision, strongest wrong-next-action
risk, and highest chance of teaching whether Workbench reduces objective-memory loss.
```

Veto diagnostics:

- selected artifact is archival or already resolved;
- selected artifact would require scientific/model editing during preflight;
- selected artifact's next action is too broad or not PI-decision-shaped;
- candidate scoring hides uncertainty or picks an artifact for convenience;
- preflight executes the pilot, edits the artifact, runs runtime/model code, or claims product
  capability.

Explanatory diagnostics:

- candidate scoring table;
- PI decision contract;
- supervision-loss metric;
- pilot execution plan;
- review/checklist templates;
- ready/not-ready verdict.

Non-claims:

```text
no pilot execution
no product capability
no implementation readiness
no funding or panel readiness
no thesis progress
no BGS correctness
no executable validation
no unsupervised autonomy
```

## Skeptical Plan Audit

Wrong baseline:

```text
Do not compare the selected artifact to an empty pilot. Compare candidate artifacts by live PI
decision value and wrong-next-action risk.
```

Proxy metric risk:

```text
More artifacts, longer plans, or more elaborate templates do not pass. The output must make one pilot
artifact and one PI decision clear.
```

Missing stop condition:

```text
Stop before editing the selected research artifact or running the pilot. The output is a preflight
package and a pilot execution plan only.
```

Unfair comparison:

```text
Do not penalize an artifact for being scientifically unresolved; unresolved but bounded decision risk is
exactly what makes a pilot useful. Penalize artifacts whose decision is too broad or already settled.
```

Hidden assumption:

```text
The BGS/Snapshot lane is the best candidate pool because it contains active research artifacts with
real supervision-loss risk and already has Workbench restart-boundary history.
```

Environment mismatch:

```text
No LaTeX build, pydsge, Dynare, GPU, network, or scientific runtime is required for preflight.
```

Audit verdict:

```text
PASS_TO_EXECUTE_PREFLIGHT_ONLY
```

## Planned Outputs

Preflight directory:

```text
docs/AIpostdoc/reviews/supervised_pi_facing_workbench_pilot_preflight_2026_06_10/
```

Required files:

```text
candidate_artifact_scorecard.md
selected_artifact_decision_contract.md
supervision_loss_metric.md
pilot_execution_plan.md
review_templates.md
preflight_readiness_verdict.md
```

## Stop Condition

Stop after the preflight package and verification. Do not execute the pilot without user approval.

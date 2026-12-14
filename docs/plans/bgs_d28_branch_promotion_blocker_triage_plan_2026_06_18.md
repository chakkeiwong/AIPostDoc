# BGS D28 Branch Promotion Blocker Triage Plan

Date: 2026-06-18

Master-program row: `0.859DP`

## Objective

Work backward from the final BGS model endpoint and classify each remaining D27
promotion blocker by the evidence needed to move it:

```text
source-resolvable
diagnostic-resolvable
code-alignment-resolvable
validation-contract-resolvable
external-source/human-blocked
```

D28 should choose the next discriminating work block. It must not claim branch
truth or start a broad runtime ladder.

## Scientific / Engineering Question

Which blocker is now the highest-value next target for moving from a documented
planning-leading finite-family report toward either a final BGS model or an
honest non-identifiability endpoint?

## Output Package

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d28_branch_promotion_blocker_triage_2026_06_18/
```

Required artifacts:

```text
input_manifest.md
blocker_triage_matrix.tsv
endpoint_backward_decision.md
next_discriminating_action.md
d28_local_check_record.md
d28_close_record.md
senior_pi_readout.md
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Which remaining blocker should be attacked next, and by what evidence type? |
| exact baseline/comparator | D27 final debug report package, D26 promotion requirements, and existing L64/L68/EQ8/source-witness artifacts. |
| primary criterion | A triage matrix that covers L64, L64-C, L68, EQ8, OBC/policy semantics, QE/CBL transmission, and final implementation alignment, with each row naming evidence status, smallest next discriminating action, and stop/human-help condition. |
| veto diagnostics | new runtime; source `.mod` edit; YAML edit; candidate pruning; branch-truth wording; final-model wording; broad governance-only next step; next step that does not connect to final-model promotion requirements. |
| explanatory diagnostics | source witness packages, D17-D24 runtime map, D26 promotion requirements, D27 blocker list. |
| not concluded | no branch truth, no final BGS model, no policy IRF validation, no QE/CBL validation, no pydsge validation, no empirical/measurement validation, no BGS correctness. |
| preserving artifact | this plan plus D28 package files above. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| no new runtime in D28 | D27 recommended blocker triage | D28 decides evidence route; runtime only follows if selected as discriminating evidence | accidental small-step report with no action | next action must be exact and endpoint-linked | reviewed boundary |
| source authority is the likely bottleneck for L64/L68/EQ8 | D26/D27 and witness packages | runtime showed behavior but not truth; source branch selection remains unresolved | ignores possible code/runtime alignment gap | include implementation-alignment row separately | hypothesis |
| OBC/QE/CBL are validation-contract blockers | D21/D23/D24 limits | direct shocks and threshold patterns do not validate policy/transmission semantics | another broad ladder could be mistaken for validation | classify validation target before runtime | reviewed default |
| L64-C cannot be authored as a finite candidate | D18/D26/D27 and L64C boundary package | no precise source equation contract exists | fake ninth candidate | require L64-C stop condition | reviewed boundary |

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | CONTROLLED: D28 starts from D27 final debug report and D26 promotion requirements. |
| proxy metric risk | CONTROLLED: D17-D24 runtime remains diagnostic evidence only. |
| missing stop condition | CONTROLLED: every blocker row must name a stop/human-help condition. |
| unfair comparison risk | CONTROLLED: all eight candidates and L64-C remain visible. |
| hidden assumption risk | RECORDED: source-resolvable is a hypothesis, not a conclusion until artifacts are inspected. |
| stale context risk | LOW: current D17-D27 artifacts and existing witness packages are local. |
| artifact-answer mismatch | PASS: triage matrix and next action directly answer what to do next. |

Execution may proceed after this audit.

## Required Checks

Local checks must verify:

```text
blocker_triage_matrix.tsv has rows for L64, L64-C, L68, EQ8, OBC/policy, QE/CBL, final implementation alignment
endpoint_backward_decision.md names a single next discriminating action
next_discriminating_action.md names D29 or a precise blocker
NO_FINAL_BGS_MODEL appears
NO_BRANCH_TRUTH appears
NO_CANDIDATE_FAMILY_PRUNING appears
NO_NEW_RUNTIME_IN_D28 appears
```

## Forbidden Actions

```text
NO_NEW_RUNTIME_IN_D28
NO_SOURCE_MOD_EDIT
NO_YAML_EDIT
NO_CANDIDATE_FAMILY_PRUNING
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_CBL_POLICY_VALIDATION
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_MCMC_OR_HMC
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```

# First Runtime Authorization Packet

Date: 2026-06-13

## Recommended Next Human Decision

```text
AUTHORIZE_BGS_FIRST_RESIDUAL_ONLY_RUNTIME_ENTRY_GATE
```

This is a runtime boundary. It should be separately authorized before execution.

## Proposed Objective

```text
BGS_FIRST_RESIDUAL_ONLY_RUNTIME_ENTRY_GATE
```

Run one narrow residual-only diagnostic on an isolated runtime copy of the parser-accepted branch
preserving `.mod` draft with explicit zero initvals and zero shocks.

## Proposed Exact Candidate Artifact

Input:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_parser_preprocessor_entry_2026_06_13/run/bgs_first_branch_preserving_l64a_l68a_eq8a_first_draft_no_run.mod
```

Runtime copy to create only if authorized:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_first_residual_only_runtime_entry_2026_06_13/run/bgs_first_branch_preserving_l64a_l68a_eq8a_first_draft_resid_only.mod
```

## Allowed Commands If Authorized

The first runtime gate should be limited to:

```text
tool/environment confirmation
create isolated runtime copy
add explicit zero initval and zero shocks to the isolated copy
run Dynare/Octave only far enough to execute `resid(1);`
capture logs
classify residual rows by equation family and guard/branch sensitivity
write close record
```

## Forbidden Commands Even If First Runtime Gate Is Authorized

```text
steady
check
stoch_simul
perfect_foresight
estimation
likelihood
posterior
MCMC/HMC
empirical data/code
YAML edit
source-branch rewriting
scientific branch-choice promotion
```

## Primary Criterion

The first runtime gate should close when one of these is true:

```text
residual command executes and residuals are classified with non-claims
runtime command fails and the failure is named as a mechanical environment/command/package blocker
residual attempt exposes a fixable source-neutral runtime packaging issue and the same package repairs it
```

Residual zero is not required for the first gate to be useful. The first gate is an entry and
classification gate, not a correctness gate.

## Veto Diagnostics

Stop and do not interpret residuals if:

```text
the command runs `steady`, `check`, solver, simulation, estimation, likelihood, posterior, MCMC/HMC, or empirical code
the isolated runtime copy changes scientific branch choices
YAML is edited
runtime output is described as BGS correctness or branch truth
residual failure is treated as evidence against the economic idea before row classification
```

## Required Artifacts For Future Gate

```text
runbook.md
runtime_environment_discovery.md
isolated_runtime_copy_diff.md
resid_attempt_01_log.md
resid_attempt_01_result.md
residual_family_classification.md
same_artifact_repair_log.md, if needed
local_review.md
senior_pi_readout.md
close_record.md
```

## Authorization Packet Verdict

```text
FIRST_RESIDUAL_ONLY_RUNTIME_ENTRY_GATE_READY_FOR_SEPARATE_AUTHORIZATION_WITH_LIMITS
```

No runtime has been executed in the present package.

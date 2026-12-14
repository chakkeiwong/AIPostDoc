# MS07 Model Reconstruction Contract

Date: 2026-06-01
Micro-step ID: `MS07_MODEL_RECONSTRUCTION_FROM_ACCEPTED_SUBSTRATE`

Product-level objective served: AI-PostDoc BGS benchmark lane, local micro-step execution after accepted Step 0 foundation substrate.

Benchmark lane: `BGS foundation corpus / GK2013 two-asset LSAP benchmark with SW/BGS extension map`

Artifact under construction: `08_foundation_model/model_reconstruction.md`

Layer classification:

```text
audit_substrate
```

Foundation substrate block role:

```text
proceed_after_FOUNDATION_SUBSTRATE_ACCEPTED
```

Progress-bearing status:

```text
downstream_progress_after_substrate_local_micro_step_only
```

Certification scope:

```text
downstream_artifact_after_substrate_local_MS07_only
```

Blocked downstream targets until this step and later gates pass:

```text
literature_review_prose
foundation_prose
thesis_synthesis
Snapshot_authorization
benchmark_completion_claim
product_capability_claim
executable_validation
posterior_likelihood_MCMC_HMC_authorization
```

Required next frontier:

```text
MS07_model_reconstruction_review_then_close_or_repair
```

Controller-learning role:

```text
not_applicable
```

## Inputs

| input artifact | status | role |
| --- | --- | --- |
| `foundation_substrate_block_gate.md` | `FULL_FOUNDATION_SUBSTRATE_ACCEPTED_FOR_NEXT_MICRO_STEP_ONLY` | authorizes MS07 only |
| `09_reviews/final_ms01_ms06_substrate_status.md` | accepted local substrate summary | names `MS07_MODEL_RECONSTRUCTION_FROM_ACCEPTED_SUBSTRATE` |
| `selected_primary_foundation.md` | `MS03_ACCEPTED_LOCAL_PREREQUISITE_ONLY` | selects GK2013 as exactly one primary foundation |
| `source_equation_inventory.md` | base 68 rows accepted locally | source-equation substrate |
| `ms04_source_equation_inventory_delta_2026_05_31.md` | 38 accepted GK2013 delta rows | reader-understanding substrate extension |
| `source_grounded_notation_contract.md` | base notation accepted locally | notation substrate |
| `ms05_source_grounded_notation_contract_delta_2026_05_31.md` | 8 accepted delta notation rows | notation disambiguation for GK2013 delta |
| `derivation_obligation_ledger.md` | base derivation obligations accepted locally | derivation substrate |
| `ms06_derivation_obligation_ledger_delta_2026_05_31.md` | 38 accepted delta obligations | mechanism derivation substrate |
| `08_foundation_model/ms04_ms06_explanatory_delta_derivation_notes.md` | accepted as substrate only | plain mechanism scaffold |
| `08_foundation_model/foundation_to_code_alignment.md` and `executable_code_registry.md` | static alignment/no-run accepted locally | code/no-run boundary |

## Output Contract

Output artifact: `08_foundation_model/model_reconstruction.md`

Intended reader/user: a future AI-PostDoc agent or reviewer deciding whether the accepted substrate has been transformed into a coherent benchmark mechanism before reader-facing foundation exposition.

What this step must produce:

- a coherent reconstruction of the GK2013 constrained-bank QE benchmark;
- explicit source-equation, derivation-obligation, notation, and alignment evidence for each mechanism block;
- a boundary map separating GK2013 primary foundation, SW macro-backbone extension, BGS target extension, and OBC/EnKF/pydsge/no-run method boundaries;
- a retellability check that explains how banker value, incentive constraints, bank SDF/Omega, spread FOCs, leverage, net worth, LSAP balance sheet, household arbitrage, and macro closure fit together.

What this step does not certify:

```text
reader_facing_foundation_ready
literature_review_ready
foundation_chapters_ready
thesis_progress
Snapshot_08_authorized
executable_validation_passed
posterior_likelihood_MCMC_HMC_authorized
benchmark_completion_claim
product_capability_acceptance
```

## Fake-Progress Modes

| mode | why it would be fake progress | blocked? |
| --- | --- | --- |
| file exists but purpose not satisfied | a file named `model_reconstruction.md` could still be just a checklist | yes, review must inspect mechanism coherence |
| review acceptance under wrong target | a narrow or generic review could certify the wrong thing | yes, target is `bgs_benchmark_micro_step_review` with local MS07 scope only |
| audit metadata substituted for reconstruction | row IDs alone do not explain the model | yes, artifact must reconstruct the economic mechanism in blocks |
| local BGS repair substituted for reusable AI-PostDoc capability | MS07 is BGS benchmark evidence only | yes, product-capability claims denied |
| Step 0 acceptance overclaimed as full foundation readiness | accepted substrate is an input, not this step's output | yes, downstream prose remains blocked |
| foundation or thesis prose started before MS07 acceptance | prose would skip reconstruction review | yes, no TeX chapters or Snapshot edits |
| SW/BGS/method rows replace GK2013 primary foundation | BGS is target extension and methods are not the economic benchmark | yes, GK2013 controls the reconstruction spine |
| static code alignment treated as executable validation | no pydsge/Dynare/posterior run is authorized | yes, no-run certificate remains binding |

## Diagnostic

Diagnostic review target: `bgs_benchmark_micro_step_review`

Pass criteria:

- first line of review result is `ACCEPT`;
- accepts only `MS07_MODEL_RECONSTRUCTION_ACCEPTED_LOCAL_MICRO_STEP_ONLY`;
- artifact reconstructs the GK2013 mechanism coherently rather than only listing substrate rows;
- artifact uses accepted 106-unit substrate and does not ignore the explanatory delta;
- artifact keeps SW as extension backbone, BGS as target extension, and OBC/EnKF/pydsge/no-run rows as boundaries;
- artifact denies thesis, Snapshot, executable, benchmark-completion, and product-capability claims.

Fail criteria:

- artifact is mainly tables/IDs/audit substrate without mechanism reconstruction;
- artifact writes reader-facing foundation prose or thesis prose;
- artifact claims Snapshot, thesis progress, executable validation, or reusable product capability;
- artifact lets SW/BGS/method rows displace GK2013 primary mechanism;
- artifact cannot retell constrained-bank QE in common-sense terms.

Regression fixtures required: none for this local MS07 artifact; existing failed Snapshot/foundation fixtures remain relevant to later foundation prose gates, not to this reconstruction-only micro-step.

MCP/tool usage expected: local file inspection and Claude Code review only; no pydsge, Dynare, posterior, MCMC, HMC, likelihood, install, clone, commit, push, or external download.

## Result

Verdict:

```text
PENDING_REVIEW
```

Repeated behavioral failure count: 0

Repair action: create `model_reconstruction.md`, run Claude review, patch valid rejections within max 5 rounds.

Proceed to next step?

```text
no_pending_review
```

# Claude Review Prompt: BGS Controlled Candidate World Registry

Date: 2026-06-07

You are a read-only reviewer. Do not edit files. Review the new controlled candidate-world registry
for the BGS historical-predecessor reconstruction workflow.

## Context

Accepted substrate:

```text
SW2007/Pfeifer .mod study copy accepted as macro-backbone substrate.
GK2013/GK2011 bank/QE graft accepted as local predecessor substrate.
SW-GK interface contract accepted as local pre-candidate substrate.
BGS Appendix C/YAML remains target-extension witness only.
```

The active order remains:

```text
historical predecessor forensics
-> closest executable/source baseline
-> predecessor derivations
-> controlled BGS deltas
-> candidate worlds only where predecessor+BGS mapping breaks
-> runtime/debugging only after candidate model exists and separate run plan passes
```

## Files To Review

Candidate-world package:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_controlled_candidate_worlds/
  README.md
  candidate_world_registry.md
  candidate_world_A_source_faithful_static_contract.md
  candidate_world_B_code_faithful_static_contract.md
  static_residual_diagnostic_plan.md
  candidate_world_verdict.md
```

Parent status:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/README.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/predecessor_derivation_workplan.md
```

Prior accepted reviews:

```text
docs/plans/reviews/bgs_sw2007_mod_study_copy_2026_06_07/review_round_01_accept.md
docs/plans/reviews/bgs_gk_bank_qe_graft_2026_06_07/review_round_01_accept.md
docs/plans/reviews/bgs_sw_gk_interface_contract_2026_06_07/review_round_01_accept.md
```

## Review Questions

1. Does the registry open only controlled branch contracts, not an executable model?
2. Are `BGS-CW-A` and `BGS-CW-B` justified by the accepted hazards `BREAK-EQ8-001`,
   `BREAK-L64-001`, and `BREAK-L68-001`?
3. Does the package preserve canonical authority IDs, support witnesses, smallest diagnostics, and
   non-claim boundaries?
4. Does the static residual plan remain a plan only and avoid pydsge/Dynare/runtime/thesis/PDF
   claims?
5. Are there stale blockers, false claims, invalid IDs, or plan contradictions that should block
   acceptance?

## Required Verdict Format

Start with exactly one top-level verdict line:

```text
VERDICT: ACCEPT
```

or

```text
VERDICT: REJECT
```

Then include:

```text
blocking_issues:
- ...

non_blocking_issues:
- ...

non_claim_audit:
- ...

next_step_assessment:
- ...
```

Acceptance scope is narrow:

```text
CONTROLLED_CANDIDATE_WORLD_REGISTRY_ACCEPTED_AS_BRANCH_REGISTRY_ONLY
```

Acceptance must not certify:

```text
NO_SINGLETON_BGS_MODEL
NO_CORRECTED_BGS_MODEL
NO_EXECUTABLE_BGS_MOD
NO_DYNARE_RUNTIME_VALIDATION
NO_PYDSGE_RUNTIME_VALIDATION
NO_EMPIRICAL_REPLICATION
NO_THESIS_PROGRESS_OR_NEW_PDF
```

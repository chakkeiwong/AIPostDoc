# Claude Review Prompt: BGS GK Bank/QE Graft Package

Date: 2026-06-07

You are a read-only reviewer. Do not edit files. Review the new GK bank/QE graft package for the
BGS historical-predecessor reconstruction workflow.

## Context

The active research order is:

```text
historical/predecessor forensic work
-> closest executable/source baseline
-> predecessor derivations
-> controlled BGS deltas
-> candidate worlds only where predecessor+BGS mapping breaks
-> runtime/debugging only after candidate model exists
```

The user explicitly objected to pydsge/runtime debugging before a candidate BGS model exists. The
current task is therefore not a runtime validation, not a candidate-model generation step, and not a
thesis/PDF task.

The accepted current baseline stack is:

```text
SW2007/Pfeifer .mod = executable macro-backbone witness
GK2011 = moral-hazard bank-mechanism ancestor
GK2013 = closest two-asset QE/bank benchmark
BGS Appendix C/YAML = target extension witness only
```

## Files To Review

Package root:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/
```

GK graft directory:

```text
gk_bank_qe_graft_derivation/
  README.md
  gk_to_bgs_bank_qe_equation_sequence.md
  gk_bgs_bank_delta_map.md
  bank_balance_sheet_incentive_shadow_value_graft.md
  sw_gk_interface_open_questions.md
  gk_bank_qe_graft_verdict.md
```

Parent context files:

```text
README.md
closest_known_mod_ranking.md
bgs_delta_contract_from_baseline.md
predecessor_derivation_workplan.md
pydsge_runtime_deferment_certificate.md
```

Prior accepted review:

```text
docs/plans/reviews/bgs_sw2007_mod_study_copy_2026_06_07/review_round_01_accept.md
```

Optional source/code witnesses to spot-check if needed:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/ms04_source_equation_inventory_delta_2026_05_31.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/source_equation_inventory.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/selected_primary_foundation.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/bgs_extension_derivation_package/
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/bgs_rnk_exo.yaml
```

## Review Questions

1. Does the package correctly preserve GK2013 as the bank/QE benchmark and GK2011 as mechanism
   ancestry, while keeping SW2007 as the separate macro-backbone witness?
2. Does it separate inherited GK bank/QE mechanism from BGS deltas such as liquidity, line-68
   new-banker mismatch, QE observables, SW macro graft, and OBC/ZLB runtime layer?
3. Are the source-row IDs, BGS target anchors, and YAML static witnesses plausible enough for a
   local graft substrate pass?
4. Does it identify the right next step as an SW-GK interface contract, rather than candidate
   generation, pydsge/Dynare runtime, or thesis/PDF work?
5. Are there stale blockers, false claims, invalid IDs, missing non-claims, or plan contradictions
   that should block acceptance?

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
GK_BANK_QE_GRAFT_ACCEPTED_AS_LOCAL_PREDECESSOR_SUBSTRATE_ONLY
```

Acceptance must not certify:

```text
NO_SINGLETON_BGS_MODEL
NO_EXECUTABLE_BGS_MOD
NO_DYNARE_RUNTIME_VALIDATION
NO_PYDSGE_RUNTIME_VALIDATION
NO_EMPIRICAL_REPLICATION
NO_THESIS_PROGRESS_OR_NEW_PDF
```

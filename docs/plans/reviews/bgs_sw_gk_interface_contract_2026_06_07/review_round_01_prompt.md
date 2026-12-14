# Claude Review Prompt: BGS SW-GK Interface Contract

Date: 2026-06-07

You are a read-only reviewer. Do not edit files. Review the new SW-GK interface contract package
for the BGS historical-predecessor reconstruction workflow.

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

The current task is not candidate generation, not pydsge/Dynare runtime validation, and not a
thesis/PDF task.

Accepted predecessor substrate:

```text
SW2007/Pfeifer .mod study copy accepted as macro-backbone substrate.
GK2013/GK2011 bank/QE graft accepted as local predecessor substrate.
BGS Appendix C/YAML remains target-extension witness only.
```

## Files To Review

Interface package:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/sw_gk_interface_contract/
  README.md
  q_and_capital_asset_price_contract.md
  rate_taxonomy_and_timing_contract.md
  capital_stock_holdings_services_contract.md
  resource_output_gap_observable_contract.md
  candidate_breaks_eq8_and_line68_contract.md
  interface_contract_verdict.md
```

Parent status files:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/README.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/predecessor_derivation_workplan.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_delta_contract_from_baseline.md
```

Prior accepted reviews:

```text
docs/plans/reviews/bgs_sw2007_mod_study_copy_2026_06_07/review_round_01_accept.md
docs/plans/reviews/bgs_gk_bank_qe_graft_2026_06_07/review_round_01_accept.md
```

Optional witnesses to spot-check if needed:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/sw2007_pfeifer_dsge_mod/Smets_Wouters_2007_45.mod
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/bgs_rnk_exo.yaml
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/bgs_extension_derivation_package/
```

## Review Questions

1. Does the package correctly convert SW/GK open questions into concrete interface contracts for q,
   rates/timing, capital quantities, resource/output-gap/observables, and active candidate breaks?
2. Does it preserve the ID authority rule: canonical `SEQ-GK2013-*`, `SEQ-GK2011-*`, `SEQ-BGS-*`,
   and `SWMOD-SEQ-*` IDs are authoritative, while `SEQ-GK2013-D*`, extension slices, and YAML are
   support/static witnesses?
3. Does it carry the three active break hazards: SW equation (8), BGS/YAML line 64 banker-SDF
   timing, and BGS/YAML line 68 total-versus-bank holdings?
4. Does it avoid authorizing a BGS candidate model, pydsge/Dynare runtime validation, empirical
   replication, thesis progress, or PDF generation?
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
SW_GK_INTERFACE_CONTRACT_ACCEPTED_AS_LOCAL_PRE_CANDIDATE_SUBSTRATE_ONLY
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

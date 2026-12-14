You are Claude Code reviewing the BGS MS04-MS06 explanatory derivation delta in
`/home/chakwong/python/DynareMCP`.

First line must be exactly one of:

```text
ACCEPT
REJECT
PROCEDURAL_LIVE_READ_FAILURE
```

No preamble before the verdict.

Review target:

```text
explanatory_derivation_delta_review
```

This is not thesis review, not foundation-readiness review, not executable validation, and not
product-capability review. It may accept only the MS04-MS06 explanatory delta as substrate.

Inspect these live artifacts:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/reader_understanding_contract.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/explanatory_derivation_delta_plan.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/ms04_ms06_explanatory_delta_derivation_notes.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/ms04_source_equation_inventory_delta_2026_05_31.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/ms05_source_grounded_notation_contract_delta_2026_05_31.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/ms06_derivation_obligation_ledger_delta_2026_05_31.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms04_ms06_explanatory_delta_status.md
```

Also inspect context:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/foundation_substrate_block_gate.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/foundation_substrate_block_gate_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/final_ms01_ms06_substrate_status.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/final_ms06b_ms06c_status.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/source_equation_inventory.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/source_grounded_notation_contract.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/derivation_obligation_ledger.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/derivation_unit_ledger.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/foundation_derivation_notes.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/foundation_to_code_alignment.md
docs/AIpostdoc/templates/explanatory_derivation_delta_review_template.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
AGENTS.md
CLAUDE.md
```

For source-grounding spot checks, inspect these GK2013 text extract ranges:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/04_text_extracts/gertler_karadi_2013_qe_1_2_3_pdftotext.txt
```

Relevant ranges are approximately:

```text
lines 519-705: banker value, incentive constraint, bank SDF, spread FOCs, leverage, Omega
lines 711-888: aggregate bank constraint, net worth, LSAP balance sheet, purchase-effect inequality
lines 930-1048: household direct holdings and arbitrage limits
lines 1220-1513: capital producer, pricing, policy, resource, and market-clearing closure
```

If live file reading fails procedurally, return:

```text
PROCEDURAL_LIVE_READ_FAILURE
Failed reads/tools: ...
```

Reject unless all of the following hold in the live artifacts:

1. `reader_understanding_contract.md` exists, predates the delta, and is explicitly non-authoritative.
2. `explanatory_derivation_delta_plan.md` exists, predates the delta, and names the human explanation gap rather than only a row deficit.
3. The delta adds exactly 38 new units `DU-069` through `DU-106`, 38 source-equation rows
   `SEQ-GK2013-D069` through `SEQ-GK2013-D106`, 38 derivation-obligation rows
   `DER-DU-069` through `DER-DU-106`, and 8 notation rows `NOT-BGS-D104` through
   `NOT-BGS-D111`.
4. The delta raises the candidate substrate from 68 to 106 units but does not treat the count as
   sufficient evidence.
5. All 38 new units are source-grounded in GK2013 primary mechanism or minimal closure rows.
6. No SW, BGS Appendix/YAML, OBC, EnKF, pydsge, posterior, MCMC, HMC, likelihood, or method rows
   are used as count-building substitutes for the GK2013 primary mechanism.
7. Each new unit has source location, source-equation ID, derivation-obligation ID, notation linkage,
   code alignment or no-code/no-run reason, future explanation role, and explicit not-padding
   verdict.
8. The added rows improve reader understanding of the constrained-bank QE mechanism: banker value,
   incentive constraint, bank SDF/Omega, excess-return FOCs, aggregate portfolio restriction,
   net-worth dynamics, LSAP purchase-effect inequality, household arbitrage limits, and minimal DSGE
   closure.
9. The added rows do not merely split algebra mechanically or restate existing labels.
10. Extension boundaries remain clear: GK2013 is the primary foundation, SW is a later macro
    backbone, BGS is a target extension, and method/no-run rows remain boundaries.
11. Accepted delta rows remain substrate only and cannot authorize literature-review prose,
    foundation prose, model reconstruction, thesis progress, Snapshot 08, executable validation,
    benchmark completion, posterior/likelihood/MCMC/HMC work, or product-capability acceptance.

Plain-language retell requirement:

Without using audit IDs as the explanation, retell in a few sentences why GK2013 is the benchmark,
what SW supplies later, what BGS extends, and what remains missing after this delta. If you cannot
retell that mechanism from the artifacts, reject with:

```text
row_count_rises_but_mechanism_remains_unclear
```

Reject with all applicable failure labels:

```text
reader_understanding_contract_missing
reader_understanding_contract_treated_as_progress
row_count_rises_but_mechanism_remains_unclear
equation_delta_without_reader_understanding_contract
mechanical_row_count_expansion
audit_substrate_expanded_without_explanatory_payoff
method_rows_substituted_for_primary_mechanism
extension_rows_substituted_for_primary_foundation
reader_understanding_contract_private_vocabulary_only
```

If ACCEPT, state this exact certification scope:

```text
EXPLANATORY_DERIVATION_DELTA_ACCEPTED_AS_SUBSTRATE_ONLY
```

and state:

```text
Next frontier: rerun foundation_substrate_block_gate
not thesis progress
not foundation readiness
not Snapshot authorization
not executable validation
not product-capability acceptance
```

If REJECT, provide:

```text
blocking_reason:
files_to_patch:
minimal_repair:
```

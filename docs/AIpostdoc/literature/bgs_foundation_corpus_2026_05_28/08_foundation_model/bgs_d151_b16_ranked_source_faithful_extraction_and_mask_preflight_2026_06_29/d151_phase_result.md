# D151 Phase Result: Ranked Source-Faithful Extraction And Mask Preflight

Verdict: `D151_RANKED_SOURCE_FAITHFUL_EXTRACTION_OR_MASK_PREFLIGHT_BLOCKED_WITH_EXACT_NEXT_NODES`

D151 did not pass the bounded ranked source-faithful extraction and mask gate for every requested draw. The failed rows define the next debugging node.

Evidence:
- Ranked extraction summary: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d151_b16_ranked_source_faithful_extraction_and_mask_preflight_2026_06_29/run/d151_ranked_extraction_summary.tsv`.
- Ranked mask preflight: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d151_b16_ranked_source_faithful_extraction_and_mask_preflight_2026_06_29/run/d151_ranked_mask_preflight.tsv`.
- Shock exceedances: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d151_b16_ranked_source_faithful_extraction_and_mask_preflight_2026_06_29/run/d151_ranked_exceedances.tsv`.

Nonclaims:
- no final shock-extraction policy
- no independent counterfactual replication
- no posterior validity claim
- no committee readiness
- no paper-error claim
- no economic effect-size interpretation

Next nodes:
- localize failed ranked extraction or mask row from D151 tables
- do not run full counterfactual comparison until all requested ranked rows pass
- if failures are optimizer budget only, test a larger bounded maxfev ladder

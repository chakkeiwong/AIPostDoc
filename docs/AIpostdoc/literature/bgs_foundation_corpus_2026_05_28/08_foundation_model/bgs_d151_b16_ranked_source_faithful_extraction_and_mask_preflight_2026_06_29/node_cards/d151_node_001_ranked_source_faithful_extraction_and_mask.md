# D151 Node 001: Ranked Source-Faithful Extraction And Mask

Verdict: `D151_RANKED_SOURCE_FAITHFUL_EXTRACTION_OR_MASK_PREFLIGHT_BLOCKED_WITH_EXACT_NEXT_NODES`

D151 did not pass the bounded ranked source-faithful extraction and mask gate for every requested draw. The failed rows define the next debugging node.

Next nodes:
- localize failed ranked extraction or mask row from D151 tables
- do not run full counterfactual comparison until all requested ranked rows pass
- if failures are optimizer budget only, test a larger bounded maxfev ladder

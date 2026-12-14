# Claude Review Prompt: BGS D9/D10 OccBin Debug Classification

Read only. Do not edit files.

Review these artifacts:

```text
docs/plans/bgs_cand_l64a_l68a_eq8a_d9_occbin_shock_sequence_injection_repair_plan_2026_06_18.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d9_occbin_shock_sequence_injection_repair_2026_06_18/d9_shock_sequence_repair_result.md
docs/plans/bgs_cand_l64a_l68a_eq8a_d10_occbin_shock_size_regime_sanity_ladder_plan_2026_06_18.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d10_occbin_shock_size_regime_sanity_ladder_2026_06_18/d10_shock_size_regime_sanity_result.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d10_occbin_shock_size_regime_sanity_ladder_2026_06_18/run/ladder_results.tsv
docs/plans/ai_postdoc_master_program_2026-05-25.md
```

Question:

Does the D9/D10 classification follow from the recorded evidence?

Give a concise verdict:

```text
ACCEPT_WITH_LIMITS
BLOCK_FIXABLE
BLOCK_MATERIAL
```

Check specifically:

1. Is it correct to say D9 repaired D8 shock injection by using a two-period surprise-shock block?
2. Is it correct to say D9 demonstrates binding under a diagnostic `e_r=-2.0` shock?
3. Is it correct to say D10 brackets the tested diagnostic threshold between `-1.25` and `-1.50`?
4. Are the non-claims strong enough, especially no final BGS model, no branch truth, no policy IRF,
   no QE transmission, and no pydsge validation?
5. What is the next most justified debug step if continuing?

Do not propose source `.mod` or YAML edits. Do not claim BGS correctness.

# Claude Review Prompt: BGS Line-64 External Source / Erratum Retrieval

You are Claude Code acting as a read-only skeptical reviewer for Codex.

Do not edit files.

## Review Target

Plan:

```text
docs/plans/bgs_line64_external_source_erratum_retrieval_plan_2026_06_10.md
```

Package:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_line64_external_source_erratum_retrieval_2026_06_10/
```

Related baseline:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_line64_source_code_witness_package_2026_06_10/
```

## Required Review Question

Does the external retrieval package correctly preserve the evidence boundary for BGS C.75 / line
64?

Specifically, check whether it:

1. Correctly records that the author page points the BGS replication link to `projectlib/qe_bgs`.
2. Correctly records that official public `qe_bgs/code/bgs_rnk_exo.yaml:64` has the negative
   `-rd(-1)*OM` term and is byte-identical to the local YAML.
3. Does not overclaim official code as mathematical truth, source proof, or corrected-model proof.
4. Does not treat absence of a bounded public erratum/correction hit as proof that no source or
   erratum exists.
5. Preserves all three live branches:
   - `L64-A_CODE_EULER_NEGATIVE_RD_LAG`
   - `L64-B_PRINTED_C75_POSITIVE_RD_LAG`
   - `L64-C_C75_IDENTITY_TIMING_HAZARD`
6. Correctly constrains option 3 to a branch-preserving high-bar model-file/runtime gate.
7. Preserves non-claims: no `.mod`, YAML edit, pydsge/Dynare runtime, empirical replication,
   singleton/corrected model, thesis/product/funding/BGS-correctness claim.

## Verdict Format

Return one top-level verdict:

```text
ACCEPT_LINE64_EXTERNAL_RETRIEVAL
```

or

```text
REJECT_LINE64_EXTERNAL_RETRIEVAL
```

If rejecting, list the smallest required repairs.

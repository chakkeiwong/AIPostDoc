# BGS Branch-Preserving No-Run Candidate Authoring Review Prompt

You are Claude performing a bounded read-only review for Codex. Do not edit files. Review only the
following plan and packet:

```text
docs/plans/bgs_branch_preserving_no_run_candidate_authoring_plan_2026_06_11.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_branch_preserving_no_run_candidate_authoring_2026_06_11/
```

Return a concise verdict with exactly one top-level verdict token:

```text
ACCEPT_WITH_LIMITS
```

or

```text
BLOCK
```

Check whether the packet:

1. Consumes the 0.859V source-led baseline construction as current baseline.
2. Preserves `BREAK-EQ8-001`, `BREAK-L64-001`, and `BREAK-L68-001`.
3. Requires row-level `source_authority_id`, `interface_id`, `break_id` when applicable,
   `target_witness_id`, `branch_status`, `diagnostic_later`, and `non_claim`.
4. Does not certify `L64-A` as source truth and retains `L64-B` and `L64-C`.
5. Keeps `L68-B` and `EQ8-B` as comparators.
6. Keeps CBL, OBC/ZLB, and QE/observable layers as guards or measurement flags.
7. Does not authorize `.mod`, YAML, pydsge, Dynare, runtime, empirical, thesis, product,
   implementation, or funding claims.

If `BLOCK`, name the smallest same-packet repair.

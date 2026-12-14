# BGS v2 Comments-And-Tables Candidate Surfaces Review Prompt

You are Claude performing a bounded read-only review for Codex. Do not edit files. Review only:

```text
docs/plans/bgs_v2_comments_tables_candidate_surfaces_plan_2026_06_11.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_v2_comments_tables_candidate_surfaces_2026_06_11/
```

Return exactly one top-level verdict token:

```text
ACCEPT_WITH_LIMITS
```

or

```text
BLOCK
```

Check whether the package:

1. Creates the three requested v2 comments-and-tables surfaces: `SURFACE-BASE-C-V2`,
   `SURFACE-L64A-V2`, and `SURFACE-L64B-V2`.
2. Uses 0.859W as the controlling authoring metadata schema.
3. Exposes row-level `source_authority_id`, `interface_id`, `break_id` when applicable,
   `target_witness_id`, `branch_status`, `diagnostic_later`, and `non_claim`.
4. Preserves `BREAK-L64-001`, `BREAK-L68-001`, and `BREAK-EQ8-001`.
5. Preserves `L64-A`, `L64-B`, `L64-C`, `L68-A`, `L68-B`, `EQ8-A`, and `EQ8-B`.
6. Keeps CBL, OBC/ZLB, and QE/observable layers as guards or measurement flags.
7. Does not authorize `.mod`, YAML, pydsge, Dynare, runtime, empirical, thesis, product,
   implementation, funding, singleton-model, corrected-model, or branch-truth claims.

If `BLOCK`, name the smallest same-package repair.

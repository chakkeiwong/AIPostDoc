# BGS v2 Surface Reader Audit And Branch Decision Review Prompt

You are Claude performing a bounded read-only review for Codex. Do not edit files. Review only:

```text
docs/plans/bgs_v2_surface_reader_audit_branch_decision_plan_2026_06_11.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_v2_surface_reader_audit_branch_decision_2026_06_11/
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

1. Goes beyond metadata by making a PI-style first-expansion branch decision.
2. Selects `SURFACE-L64A-V2` only as planning-leading, not source-certified truth.
3. Retains `L64-B` and `L64-C` with explicit roles and overturn criteria.
4. Includes a source-led first derivation packet for L64A.
5. Records evidence that would promote, demote, or reopen branches.
6. Does not authorize `.mod`, YAML, pydsge, Dynare, runtime, empirical, thesis, product,
   implementation, funding, singleton-model, corrected-model, or branch-truth claims.

If `BLOCK`, name the smallest same-package repair.

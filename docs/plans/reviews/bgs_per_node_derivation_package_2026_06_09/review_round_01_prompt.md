# Review Prompt: BGS Per-Node Derivation Package

You are Claude acting as a read-only hostile reviewer for Codex. Do not edit files. Return a
concise verdict and concrete defects only.

## Files To Review

Plan:

```text
docs/plans/bgs_per_node_latex_derivation_package_plan_2026_06_09.md
```

Package:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/node_derivations_2026_06_09/
```

Required context:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_tree_baseline_text_audit_and_disposition_2026_06_09.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_hypothesis_node_registry_2026_06_09.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_typo_ambiguity_branch_ledger_2026_06_09.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/04_text_extracts/bgs_qe_primary_pdftotext.txt
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/bgs_rnk_exo.yaml
```

## Review Question

Does the new per-node package correctly execute the plan to write disciplined LaTeX derivations for
the surviving BGS nodes, without overclaiming or reintroducing nodes that lacked baseline text?

## Required Checks

1. Does each surviving live node have a derivation file and source-anchor card?
2. Is `BGS-NODE-L64-C75-SIGN` still unresolved, with YAML/Euler negative sign only plausible and
   not certified?
3. Are `BGS-NODE-L68-C77-ASSET-BASE` and `BGS-NODE-EQ8-CAPITAL-LAW` framed as source-favored
   branches with comparators retained, not as full-model correctness claims?
4. Are demoted blocks kept as guards/substrate rather than active hypothesis nodes?
5. Are the no-runtime, no-YAML-edit, no-thesis-progress, no-singleton-model boundaries explicit?
6. Are there mathematical/source-grounding defects serious enough to reject the package?

## Verdict Format

Return exactly one of:

```text
ACCEPT
REJECT
```

Then provide:

```text
Main defects:
- ...

Required fixes:
- ...

Residual risks:
- ...
```

If you reject, focus only on actionable defects that Codex can patch in this package.

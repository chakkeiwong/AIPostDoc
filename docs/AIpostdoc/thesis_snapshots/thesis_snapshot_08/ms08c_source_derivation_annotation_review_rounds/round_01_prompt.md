Review target: source_derivation_annotation_review

You are Claude Code reviewing a narrow governance-plus-Chapter-1 patch in:

```text
/home/chakwong/python/DynareMCP
```

Your first non-whitespace token must be exactly one of:

```text
ACCEPT
REJECT
```

No preamble before that verdict.

Context:

The PI clarified that a self-contained Chapter 1 should not mean deriving GK2013 from scratch.
Most derivations are already in the paper. The correct standard is to copy GK2013's mathematical
sequence and annotate the paper's own derivation path, filling only compressed or omitted algebraic
steps.

Question:

Do the patched controller files and Chapter 1 now enforce and execute this standard?

Inspect these live files:

```text
AGENTS.md
CLAUDE.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_automatic_thesis_generation_execution_plan_2026-05-26.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/thesis_snapshot_08.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/thesis_snapshot_08_rendered_text.txt
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/04_text_extracts/gertler_karadi_2013_qe_1_2_3_pdftotext.txt
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/canonical_study_copy/annotated_source_equations.md
```

Reject if any of these are true:

- The controller still allows "self-contained derivation" to mean independent scratch derivation
  when the primary source already gives the derivation path.
- The controller does not explicitly require source-derivation annotation: preserve source order,
  notation, and solution logic; copy mathematical sequence with attribution; unpack compressed
  source transitions; label local algebra as source-compressed or source-omitted fill-in.
- Chapter 1 drifts into a synthetic derivation replacing GK2013's own derivation path.
- Chapter 1 fails to add meaningful source-derivation annotations beyond the previous
  visible-study-copy layer.
- Chapter 1 copies GK2013 prose verbatim beyond short normal scholarly quotation.
- Chapter 1 introduces raw audit/governance metadata into reader-facing prose.
- The review would certify thesis progress, mathematical correctness of all equations,
  executable validation, or BGS empirical correctness from this patch.

Accept only if:

- the governance patch closes the scratch-derivation loophole;
- Chapter 1 remains GK2013-order-first and now adds useful reader-facing source-derivation
  annotations at compressed transitions;
- the patch does not overclaim what this local pass proves.

Your review must include:

1. Verdict boundary: what the verdict certifies and does not certify.
2. Governance evidence: cite the live files/sections where the new rule is installed.
3. Chapter evidence: cite concrete Chapter 1 examples of source-derivation annotations.
4. Residual risks: what remains for later Chapter 1 work.

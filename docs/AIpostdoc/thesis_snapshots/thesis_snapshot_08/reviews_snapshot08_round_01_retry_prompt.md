Target classes: thesis_trajectory_review, audit_grounding_review, scholarly_exposition_review,
reader_facing_exposition_gate, ai_postdoc_regression_fixture_review

Complete the review in this response. Your first non-whitespace token must be exactly one of:
ACCEPT
REJECT

Review artifact: Snapshot 08 BGS benchmark package, round 01 retry after patching the reader-facing
blocked-derivation boundary defect.

Round 01 rejected only because the live `thesis_snapshot_08.tex` needed more explicit local
boundary language where readers could otherwise infer BGS closure. The patch added a Chapter 2
boundary subsection and Chapter 3 limitation paragraphs that state:

- the displayed BGS equations are benchmark-facing reconstruction anchors, not completed BGS
  closure;
- DER-016 and DER-019 habit/growth normalization remain unresolved;
- DER-024 banking primitive closure remains unresolved.

This review asks whether the patch clears the narrow round 01 defect and whether Snapshot 08 now
satisfies the bounded BGS benchmark review contract. It does not certify BGS correctness, local
execution, executable alignment, likelihood readiness, posterior validity, final thesis progress,
reusable AI-PostDoc product capability, unseen-paper benchmark execution, or final BGS benchmark
success.

Reject if any of the following is true:

- `thesis_snapshot_08.tex` still leaves blocked habit/growth or banking obligations invisible in
  the reader-facing body;
- `thesis_snapshot_08.tex` presents the displayed BGS equations as completed BGS closure rather
  than reconstruction anchors;
- raw audit metadata blocks or raw NC rows are visible in main prose;
- any displayed equation lacks a LaTeX label;
- displayed equations lack sidecar source/equation/notation/derivation/code or certificate
  linkage;
- Snapshot 08 claims BGS correctness, local Dynare/OccBin/pydsge execution, executable alignment,
  likelihood/posterior readiness, product capability, unseen-paper success, or final benchmark
  success;
- Snapshot 08 skips regression-fixture rejection inheritance;
- Snapshot 08 lacks build evidence or final dominance/readiness/boundary verdicts;
- the next safe frontier is anything other than MS12 final benchmark status after acceptance.

## Patch Transcript

New reader-facing boundary in `thesis_snapshot_08.tex`:

```text
The displayed BGS equations in this chapter are benchmark-facing reconstruction anchors. They show
where the BGS policy and QE witnesses attach to the lower-bound spine. They are not a claim that the
full BGS model has been closed.

Three obligations remain especially important. The habit and growth normalization obligations
DER-016 and DER-019 are unresolved. The banking primitive closure obligation DER-024 is unresolved.
Because those obligations remain open, the equations below cannot be read as completed BGS
equilibrium closure; they are scoped mappings that help identify the next derivations.
```

New habit/growth blocker language:

```text
In the benchmark ledger this is the unresolved DER-016 and DER-019 frontier. Those references are
included here as reader-facing limitation markers, not as raw audit tables. Until that frontier is
closed, Snapshot 08 may not present a BGS habit Euler equation as a solved implication of the
utility block.
```

New banking blocker language:

```text
In the benchmark ledger this is the unresolved DER-024 frontier. The banking witnesses identify the
target object, but they do not by themselves close the primitive derivation. Snapshot 08 therefore
treats banking as an open scientific obligation rather than a completed equilibrium block.
```

## Embedded Local Inspection Transcript

Local metadata pollution scan:

```text
Command: rg -n "Equation metadata|foundation_equation_id|source_id=|source_equation_id|notation_id|notation_ids|derivation_obligation_id|code_alignment_id|NC0[1-9]|NC10" docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/thesis_snapshot_08.tex
Result: no matches
```

Local boundary scan:

```text
DER-016 and DER-019 found in the Chapter 2 boundary section and Chapter 3 habit/growth section.
DER-024 found in the Chapter 2 boundary section and Chapter 3 banking section.
The phrase "reconstruction anchors" appears in the Chapter 2 boundary section.
```

Local equation/label scan:

```text
displayed equation environments: 9
labels: 9
```

Build evidence:

```text
latexmk -pdf -interaction=nonstopmode thesis_snapshot_08.tex
Output written on thesis_snapshot_08.pdf (11 pages)
build log preserved as build_log.txt
```

Core files to inspect:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/thesis_snapshot_08.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/source_latex_code_alignment_audit.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/reader_facing_exposition_audit.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/audit_grounding_review.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/scholarly_exposition_review.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/final_dominance_verdict.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/snapshot08_readiness_audit.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/build_log.txt
docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_derivation_ledger.md
docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_regression_fixture_rejection.md
docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/reviews/ms11_snapshot08_authorization_gate_round_02_close.md
```

Expected next safe frontier if accepted:

```text
MS12_final_benchmark_status
```

Target class: scholarly_exposition_review

Complete the review in this response. Your first non-whitespace token must be exactly one of:
ACCEPT
REJECT

Review micro-step: MS08 human-readable foundation exposition, scholarly exposition review.

This review asks whether the artifact teaches the baseline model to a human reader. It does not
certify audit grounding, final foundation package readiness, BGS correctness, local execution,
Snapshot 08 authorization, benchmark success, product capability, or unseen-paper benchmark
execution.

Inspect:
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/ms08_human_readable_foundation_exposition_contract.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_human_readable_foundation_exposition.tex`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_human_readable_foundation_exposition.pdf`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_model_reconstruction.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_derivation_ledger.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_benchmark_micro_step_status.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/automatic_execution_state.md`

Reject if:
- the artifact does not introduce the baseline model before BGS project variants;
- a reader cannot understand the notional rate, lower bound, and regime-switch idea;
- displayed equations are unexplained lists rather than readable mechanisms;
- notation is used without natural prose introduction;
- citations/source references are absent from the surrounding exposition;
- raw audit metadata appears as main prose;
- BGS/SW/QE/banking blockers are hidden;
- pending or blocked derivation rows are presented as solved;
- the artifact claims local execution, BGS correctness, Snapshot 08 authorization, benchmark
  success, product capability, or unseen-paper benchmark acceptance.

If accepting, state what the scholarly exposition review certifies and what it does not certify,
and name the next safe review gate.

If direct file reads fail, use the embedded live inspection transcript below.

## Embedded Live Inspection Transcript

### Build Evidence

```text
latexmk -pdf bgs_human_readable_foundation_exposition.tex
Result: success after two pdflatex passes.
Output: bgs_human_readable_foundation_exposition.pdf, 3 pages.
```

### Artifact Shape

```text
Title: A Reader-Facing Foundation For The BGS Benchmark.
Sections:
- Why This Foundation Starts With The Baseline
- Intertemporal Demand
- Inflation And Price Setting
- The Notional Policy Rule
- The Lower Bound And Two Regimes
- Real-Side Accounting
- Where The BGS Extensions Fit
- Reader Contract For The Next Step
Bibliography: Guerrieri-Iacoviello, Sims-Wu, Smets-Wouters.
```

### Reader-Facing Content Summary

```text
The exposition starts from the Guerrieri-Iacoviello OccBin NK-ZLB/OBC baseline.
It teaches:
- household Euler / intertemporal demand;
- price Phillips curve / nominal rigidity;
- notional Taylor rule;
- lower-bound gross/log distinction;
- slack and binding regimes;
- real-side accounting and production closure;
- how Sims-Wu, Smets-Wouters, and BGS enter as extensions or project mappings.
```

### Displayed Equations

```text
eq:baseline-euler
eq:baseline-euler-code-form
eq:baseline-phillips
eq:baseline-notional-rule
eq:baseline-slack-rate
eq:baseline-gross-bound
eq:baseline-binding-code-rate
```

Each displayed equation is accompanied by prose explaining the source role or mechanism. The
artifact uses normal equation labels and source prose, not raw audit ID blocks.

### Explicit Blockers / Non-Claims

```text
The artifact says it is not a corrected BGS model and not a local execution report.
It says code witnesses are cited sources or local specifications, not runs performed here.
It states habit/growth normalization remains unclosed.
It states the banking primitive derivation remains open.
It states cited code witnesses have not been run in this benchmark step.
It says Snapshot 08 remains blocked until the authorization gate says authorized.
```

### Metadata Pollution Pre-Scan

```text
Search for raw audit patterns returned no hits:
Equation metadata
foundation_equation_id
source_id=
source_equation_id
notation_id / notation_ids
derivation_obligation_id
code_alignment_id
NC01 / NC10
BGS-SEQ
DER-
NOT-
BGS-CB
BGS-CODE
```

### Expected Next Gate If Accepted

```text
reader_facing_exposition_gate
```

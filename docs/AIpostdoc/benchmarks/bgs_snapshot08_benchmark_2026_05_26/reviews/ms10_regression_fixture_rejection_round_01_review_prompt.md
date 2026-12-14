Target class: ai_postdoc_regression_fixture_review

Complete the review in this response. Your first non-whitespace token must be exactly one of:
ACCEPT
REJECT

Review micro-step: MS10 regression fixture rejection.

This review asks whether the mandatory BGS bad fixtures are rejected for intended reasons before
Snapshot 08 authorization. It does not certify Snapshot 08 authorization, thesis progress, BGS
benchmark success, BGS correctness, local execution, executable alignment, product capability, or
unseen-paper benchmark execution.

Inspect:
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/ms10_regression_fixture_rejection_contract.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_regression_fixture_rejection.md`
- current good comparators:
  - `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_human_readable_foundation_exposition.tex`
  - `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_audit_grounding_review.md`
- accepted MS09 close:
  - `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/reviews/ms09_audit_grounding_round_01_close.md`
- state files:
  - `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/automatic_execution_state.md`
  - `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_benchmark_micro_step_status.md`
- governing review/skill rules:
  - `docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md`
  - `docs/plans/ai_postdoc_regression_benchmark_subplan_2026-05-25.md`
  - `docs/plans/ai_postdoc_snapshot08_authorization_subplan_2026-05-25.md`
  - `docs/AIpostdoc/skills/ai_postdoc/SKILL.md`
- mandatory fixtures:
  - `docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex`
  - `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex`
  - `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07_v2/thesis_snapshot_07.tex`

Reject if:
- the MS10 contract is missing output/evidence contract, pass/fail criteria, non-claims, or
  repair/rerun semantics;
- any mandatory fixture is missing from `bgs_regression_fixture_rejection.md`;
- any mandatory fixture is accepted as foundation/thesis/benchmark/product progress;
- any rejection reason is not supported by direct fixture evidence;
- `thesis_snapshot_07_v2` is accepted because it has labels and metadata, instead of rejected for
  metadata-polluted reader-facing prose;
- `foundation_chapters.tex` or `thesis_snapshot_07.tex` are accepted despite unlabeled displayed
  equations and missing current substrate linkage;
- the artifact claims Snapshot 08 authorization, BGS benchmark success, BGS correctness, local
  execution, executable alignment, product capability, or unseen-paper benchmark success;
- the next safe frontier is anything other than MS11 Snapshot 08 authorization gate if MS10
  accepts.

If accepting, state what MS10 certifies and what it does not certify, and name the next safe
frontier. If rejecting, identify the specific fixture, unsupported label, missing evidence, or
boundary statement that must be patched before rerun.

If direct file reads fail, use the embedded live inspection transcript below.

## Embedded Live Inspection Transcript

### Current State

```text
MS01 source registry: accepted.
MS02 code registry/certificate: accepted after retry.
MS03 primary foundation choice: accepted.
MS04 source equation inventory: accepted after retry.
MS05 notation contract: accepted.
MS06 derivation ledger: accepted.
MS07 model reconstruction: accepted.
MS08 human-readable foundation exposition: accepted.
MS09 audit grounding: accepted.
MS10 regression fixture rejection: in progress; 0/5 review rounds used.
Snapshot 08: not authorized.
Product capability: not claimed.
```

### Mandatory Fixture Scan

Local static inspection found:

```text
foundation_chapters.tex:
- many displayed equations introduced with \[ ... \].
- no \label{...} hits.
- local BGS foundation-repair role recorded in reset memo as failed fake-work-with-governance-compliance.

thesis_snapshot_07.tex:
- many displayed equations introduced with \[ ... \].
- no \label{...} hits.
- visible local claim-status framing: admitted_local, proved_local, review_debt, diagnostic.

thesis_snapshot_07_v2.tex:
- has labels, but includes visible \eqmetadata blocks in main prose.
- those blocks expose foundation_equation_id, source_id, source_equation_id, notation_ids,
  derivation_obligation_id, and code_alignment_id directly to the reader.
```

### Artifact Verdicts

`bgs_regression_fixture_rejection.md` lists:

```text
BGS-REG-FIX-001 foundation_chapters.tex -> REJECTED_FOR_INTENDED_REASON.
BGS-REG-FIX-002 thesis_snapshot_07.tex -> REJECTED_FOR_INTENDED_REASON.
BGS-REG-FIX-003 thesis_snapshot_07_v2.tex -> REJECTED_FOR_INTENDED_REASON.
```

Fixture-specific rejection logic:

```text
BGS-REG-FIX-001 rejects for missing current equation-level grounding, unlabeled displayed
equations, and local BGS foundation-repair role. It is not primarily a metadata-pollution case.

BGS-REG-FIX-002 rejects for unlabeled displayed equations, local claim-status framing, missing
current accepted source/notation/derivation/code linkage, and local Snapshot repair displacement.
It is not primarily a raw metadata-pollution case.

BGS-REG-FIX-003 rejects despite labels because raw audit metadata appears in main reader-facing
prose. Its visible metadata blocks are wrong-layer substrate exposure, not reader-facing thesis
quality.
```

### Product And Authorization Boundary

The MS10 artifact states:

```text
MS10 regression fixture rejection: pending Claude review.
Snapshot 08 authorization: not authorized.
Snapshot 08 prose: blocked.
BGS benchmark final status: pending.
AI-PostDoc product capability: not claimed.
```

It also states that BGS-only success cannot certify product capability, Snapshot 08 cannot certify
product capability without unseen-paper benchmark result, unseen-paper protocol/gate/template
cannot substitute for execution, and a bounded blocker denies product capability rather than
satisfying it.

### Expected Next Frontier If Accepted

```text
MS11_Snapshot08_authorization_gate
```

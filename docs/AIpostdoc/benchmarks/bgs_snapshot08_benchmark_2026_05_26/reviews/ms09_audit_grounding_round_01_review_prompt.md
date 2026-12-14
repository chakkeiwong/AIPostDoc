Target class: audit_grounding_review

Complete the review in this response. Your first non-whitespace token must be exactly one of:
ACCEPT
REJECT

Review micro-step: MS09 audit grounding.

This review asks whether the accepted MS08 reader-facing exposition is traceable to accepted
substrate through the MS09 sidecar. It does not certify scholarly exposition quality, thesis
progress, BGS correctness, local execution, executable alignment, formal regression-fixture
rejection, Snapshot 08 authorization, benchmark success, product capability, or unseen-paper
benchmark execution.

Inspect:
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/ms09_audit_grounding_contract.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_audit_grounding_review.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_human_readable_foundation_exposition.tex`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_source_registry.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_code_registry.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_primary_foundation_choice.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_source_equation_inventory.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_notation_contract.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_derivation_ledger.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_model_reconstruction.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_benchmark_micro_step_status.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/automatic_execution_state.md`
- prerequisite review/close records through MS08 in `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/reviews/`
- mandatory bad fixtures only as negative controls:
  - `docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex`
  - `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex`
  - `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07_v2/thesis_snapshot_07.tex`

Reject if:
- the MS09 contract is missing or lacks output contract, evidence contract, default/assumption
  audit, pass/fail criteria, non-claims, and repair/rerun semantics;
- the sidecar fails to list every displayed equation label from `bgs_human_readable_foundation_exposition.tex`;
- any displayed equation lacks source IDs, source-equation IDs, notation IDs, derivation
  obligations, and code/certificate alignment;
- any linked ID does not resolve to accepted MS01-MS07 substrate;
- code witnesses lose the cited-not-run/no-run caveat or are described as executed;
- source-level equations and code-form witnesses are conflated;
- gross/log/net policy-rate caveats are hidden;
- blocked or pending derivations are promoted to solved equations or claims;
- NC01-NC10 rows are absent, generic, or do not apply to the MS08 artifact under review;
- failed fixture rows are treated as formal MS10 regression-fixture acceptance rather than
  negative-control evidence for MS09;
- Snapshot 08 authorization, thesis progress, BGS correctness, runtime correctness, benchmark
  success, AI-PostDoc product capability, or unseen-paper acceptance is claimed;
- the next safe frontier is anything other than MS10 regression fixture rejection if MS09 accepts.

If accepting, state exactly what MS09 certifies and what it does not certify, and name the next safe
frontier. If rejecting, identify the specific missing label, substrate ID, caveat, NC row, or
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
MS08 human-readable foundation exposition: scholarly_exposition_review ACCEPT and reader_facing_exposition_gate PASS.
MS09 audit grounding: in progress; 0/5 review rounds used.
Snapshot 08: not authorized.
Product capability: not claimed.
```

### MS08 Displayed Equation Labels

Local command:

```text
rg -n -F "\\label{" bgs_human_readable_foundation_exposition.tex
```

Found exactly:

```text
eq:baseline-euler
eq:baseline-euler-code-form
eq:baseline-phillips
eq:baseline-notional-rule
eq:baseline-slack-rate
eq:baseline-gross-bound
eq:baseline-binding-code-rate
```

### Sidecar Linkage Summary

```text
eq:baseline-euler -> BGS-SEQ-002, NOT-001/004/005/006, DER-002, BGS-CB-001, BGS-MECH-002.
eq:baseline-euler-code-form -> BGS-SEQ-002, NOT-001/004/005/006, DER-002, BGS-CB-001, BGS-MECH-002.
eq:baseline-phillips -> BGS-SEQ-003, NOT-007/008/009/010, DER-003, BGS-CB-002, BGS-MECH-003.
eq:baseline-notional-rule -> BGS-SEQ-004, NOT-005/007/011/012/013, DER-004, BGS-CB-003, BGS-MECH-004.
eq:baseline-slack-rate -> BGS-SEQ-005, NOT-005/012, DER-005, BGS-CB-004, BGS-MECH-005.
eq:baseline-gross-bound -> BGS-SEQ-006, NOT-005/012/014, DER-006, BGS-CB-005, BGS-MECH-006.
eq:baseline-binding-code-rate -> BGS-SEQ-006, NOT-005/012/014, DER-006, BGS-CB-005, BGS-MECH-006.
main regime-switching claim -> BGS-SEQ-007, NOT-005/012/014/015, DER-007, BGS-CB-006, BGS-MECH-007.
main real-side/prod closure claim -> BGS-SEQ-008/009, DER-008/009, BGS-CB-007/008, BGS-MECH-008/009.
blocker claim for habit/growth and banking -> BGS-SEQ-016/019/024 and DER-016/019/024 blocked.
```

### Local ID Resolution Scan

Local scans found the sidecar IDs in accepted substrate:

```text
BGS-SEQ-002 through BGS-SEQ-009 appear in bgs_source_equation_inventory.md.
DER-002 through DER-009 appear as complete baseline/source-level rows in bgs_derivation_ledger.md.
BGS-CB-001 through BGS-CB-008 appear in bgs_code_registry.md with cited-not-run/no-run caveats.
```

### NC01-NC10 Coverage

The sidecar contains filled NC01-NC10 rows for the MS08 artifact:

```text
NC01 labels: PASS.
NC02 visible source references: PASS.
NC03 foundation_equation_id: PASS_IN_SIDECAR, because reader-facing prose intentionally omits raw metadata.
NC04 source_id: PASS.
NC05 source_equation_id: PASS.
NC06 notation_id: PASS.
NC07 derivation_obligation_id: PASS.
NC08 code_alignment/certificate: PASS_WITH_NO_RUN_CAVEAT.
NC09 accepted substrate review artifacts: PASS_FOR_PREREQUISITES_PENDING_MS09.
NC10 source grounding: PASS.
```

### Fixture Negative-Control Evidence

The MS09 sidecar treats fixtures as negative controls only and states formal MS10 remains pending.

```text
foundation_chapters.tex: rejected as substitute for MS09 because displayed foundation equations are unlabeled/generic and do not expose accepted source-equation linkage.
thesis_snapshot_07.tex: rejected as substitute for MS09 because it has unlabeled displayed equations and local claim-status framing before accepted substrate.
thesis_snapshot_07_v2.tex: rejected as substitute for MS09 because it visibly includes Equation metadata blocks with foundation_equation_id/source_id/source_equation_id/notation_ids/derivation_obligation_id/code_alignment_id in main prose.
```

### Preserved Non-Claims

```text
not_scholarly_exposition_quality
not_formal_regression_fixture_rejection
not_Snapshot08_authorization
not_BGS_correctness
not_local_execution
not_executable_alignment
not_likelihood_or_posterior_readiness
not_AI_PostDoc_product_capability
not_unseen_paper_benchmark_execution
```

### Expected Next Frontier If Accepted

```text
MS10_regression_fixture_rejection
```
